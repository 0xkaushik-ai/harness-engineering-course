"""Offline tests for the Lab 1 reference harness. No API key or network needed:
the model is replaced by a scripted fake client."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "docs" / "labs" / "code"))
import mini_harness as h  # noqa: E402


@pytest.fixture(autouse=True)
def sandbox(tmp_path, monkeypatch):
    monkeypatch.setattr(h, "ROOT", tmp_path.resolve())
    return tmp_path


# ───────────── fake model ─────────────
def text(t):
    return NS(type="text", text=t)


def tool(id_, name, **inp):
    return NS(type="tool_use", id=id_, name=name, input=inp)


class FakeClient:
    """Returns scripted responses and records every request it receives."""

    def __init__(self, responses):
        self.responses = list(responses)
        self.requests = []
        self.messages = self

    def create(self, **kwargs):
        # snapshot the message list: the harness mutates it after the call
        self.requests.append([dict(m) for m in kwargs["messages"]])
        return self.responses.pop(0)


def reply(*content, stop="tool_use"):
    return NS(content=list(content), stop_reason=stop)


# ───────────── tools ─────────────
def test_write_then_read_numbers_lines(sandbox):
    h.write_file("a/b.txt", "one\ntwo")
    assert (sandbox / "a/b.txt").read_text() == "one\ntwo"
    out = h.read_file("a/b.txt")
    assert "    1  one" in out and "    2  two" in out


def test_edit_requires_unique_match(sandbox):
    (sandbox / "f.py").write_text("x = 1\nx = 1\ny = 2\n")
    with pytest.raises(ValueError, match="matches 2 times"):
        h.edit_file("f.py", "x = 1", "x = 3")
    with pytest.raises(ValueError, match="not found"):
        h.edit_file("f.py", "z = 9", "z = 0")
    h.edit_file("f.py", "y = 2", "y = 5")
    assert "y = 5" in (sandbox / "f.py").read_text()


@pytest.mark.parametrize("path", ["../outside.txt", "/etc/passwd", "a/../../x"])
def test_paths_cannot_escape_root(path):
    with pytest.raises(PermissionError):
        h._safe_path(path)


def test_list_files_skips_git(sandbox):
    (sandbox / ".git").mkdir()
    (sandbox / ".git" / "HEAD").write_text("ref")
    (sandbox / "src").mkdir()
    (sandbox / "src" / "app.py").write_text("")
    assert h.list_files() == "src/app.py"


def test_bash_runs_in_root_and_reports_exit_code(sandbox):
    out = h.bash("pwd && exit 3")
    assert out.startswith("exit=3") and str(sandbox) in out


def test_bash_blocks_dangerous_commands():
    with pytest.raises(PermissionError):
        h.bash("rm -rf / --no-preserve-root")


def test_truncation_says_so():
    out = h._truncate("x" * (h.MAX_OUTPUT_CHARS + 50))
    assert out.endswith("[truncated 50 chars]")


def test_specs_match_implementations():
    assert {s["name"] for s in h.TOOL_SPECS} == set(h.TOOLS)


# ───────────── agent loop ─────────────
def test_loop_runs_tools_and_returns_final_text(sandbox):
    client = FakeClient([
        reply(text("Creating file."), tool("t1", "write_file", path="hi.py", content="print('hi')")),
        reply(tool("t2", "bash", command="python3 hi.py")),
        reply(text("Done: created hi.py"), stop="end_turn"),
    ])
    assert h.run_agent("make hi.py", client=client) == "Done: created hi.py"
    assert (sandbox / "hi.py").exists()

    # every tool_use got a tool_result with the matching id, in a user message
    last = client.requests[-1]
    results = last[-1]
    assert results["role"] == "user"
    assert results["content"][0]["tool_use_id"] == "t2"
    assert "hi" in results["content"][0]["content"]


def test_parallel_tool_calls_answered_in_one_message(sandbox):
    (sandbox / "a.txt").write_text("A")
    (sandbox / "b.txt").write_text("B")
    client = FakeClient([
        reply(tool("x", "read_file", path="a.txt"), tool("y", "read_file", path="b.txt")),
        reply(text("ok"), stop="end_turn"),
    ])
    h.run_agent("read both", client=client)
    ids = [r["tool_use_id"] for r in client.requests[-1][-1]["content"]]
    assert ids == ["x", "y"]


def test_tool_errors_go_back_to_model_not_up_the_stack():
    client = FakeClient([
        reply(tool("e1", "read_file", path="/etc/passwd")),
        reply(text("I can't read files outside the project."), stop="end_turn"),
    ])
    assert "can't" in h.run_agent("read /etc/passwd", client=client)
    result = client.requests[-1][-1]["content"][0]
    assert result["is_error"] is True and "PermissionError" in result["content"]


def test_step_limit_stops_runaway_loop(monkeypatch):
    monkeypatch.setattr(h, "MAX_STEPS", 3)
    client = FakeClient([reply(tool(f"t{i}", "list_files")) for i in range(3)])
    assert h.run_agent("loop forever", client=client) == "Stopped after 3 steps."
    assert len(client.requests) == 3


def test_import_needs_no_api_key(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    import importlib
    importlib.reload(h)  # would raise if the client were built at import time
