#!/usr/bin/env python3
"""
mini_harness.py: a minimal, working agent harness (Lab 1).

    pip install anthropic
    export ANTHROPIC_API_KEY=...
    python mini_harness.py "Create hello.py that prints the date, then run it"

About 150 lines: agent loop + 5 tools + step guard + basic safety.
You will extend this file in Labs 2 and 3.
"""
import os
import platform
import subprocess
import sys
from datetime import date
from pathlib import Path

import anthropic

MODEL = os.environ.get("HARNESS_MODEL", "claude-sonnet-5-5")
MAX_STEPS = 30
MAX_OUTPUT_CHARS = 20_000
ROOT = Path.cwd().resolve()

_client = None


def get_client():
    """Create the API client lazily so importing this module needs no API key."""
    global _client
    if _client is None:
        _client = anthropic.Anthropic()
    return _client


# ───────────────────────────── tools: implementation ─────────────────────────────
def _safe_path(p: str) -> Path:
    """Keep the agent inside the project root."""
    full = (ROOT / p).resolve()
    if not full.is_relative_to(ROOT):
        raise PermissionError(f"Path escapes project root: {p}")
    return full


def _truncate(text: str) -> str:
    if len(text) <= MAX_OUTPUT_CHARS:
        return text
    cut = len(text) - MAX_OUTPUT_CHARS
    return text[:MAX_OUTPUT_CHARS] + f"\n...[truncated {cut} chars]"


def read_file(path: str) -> str:
    lines = _safe_path(path).read_text(encoding="utf-8").splitlines()
    return _truncate("\n".join(f"{i + 1:>5}  {line}" for i, line in enumerate(lines)))


def write_file(path: str, content: str) -> str:
    target = _safe_path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return f"Wrote {len(content)} chars to {path}"


def edit_file(path: str, old: str, new: str) -> str:
    target = _safe_path(path)
    text = target.read_text(encoding="utf-8")
    count = text.count(old)
    if count == 0:
        raise ValueError("`old` not found. Re-read the file and copy the text exactly.")
    if count > 1:
        raise ValueError(f"`old` matches {count} times. Include more surrounding lines.")
    target.write_text(text.replace(old, new), encoding="utf-8")
    return f"Edited {path}"


def list_files(path: str = ".") -> str:
    base = _safe_path(path)
    files = [str(p.relative_to(ROOT)) for p in base.rglob("*")
             if p.is_file() and ".git" not in p.parts]
    return _truncate("\n".join(sorted(files)) or "(empty)")


BLOCKED = ("rm -rf /", "mkfs", ":(){", "shutdown", "reboot")


def bash(command: str) -> str:
    if any(b in command for b in BLOCKED):
        raise PermissionError("Command blocked by harness policy.")
    proc = subprocess.run(command, shell=True, cwd=ROOT, capture_output=True,
                          text=True, timeout=120)
    return _truncate(f"exit={proc.returncode}\n{proc.stdout}{proc.stderr}")


TOOLS = {f.__name__: f for f in (read_file, write_file, edit_file, list_files, bash)}

# ───────────────────────────── tools: declarations ─────────────────────────────
def _schema(props: dict, required: list) -> dict:
    return {"type": "object", "properties": props, "required": required}

S = {"type": "string"}
TOOL_SPECS = [
    {"name": "read_file", "description": "Read a text file; returns numbered lines. Read before editing.",
     "input_schema": _schema({"path": S}, ["path"])},
    {"name": "write_file", "description": "Create or overwrite a file with full content. Prefer edit_file for existing files.",
     "input_schema": _schema({"path": S, "content": S}, ["path", "content"])},
    {"name": "edit_file", "description": "Replace an exact, unique snippet `old` with `new` in a file.",
     "input_schema": _schema({"path": S, "old": S, "new": S}, ["path", "old", "new"])},
    {"name": "list_files", "description": "Recursively list files under a directory (default: project root).",
     "input_schema": _schema({"path": S}, [])},
    {"name": "bash", "description": "Run a shell command in the project root (120s timeout). Returns exit code + output.",
     "input_schema": _schema({"command": S}, ["command"])},
]

SYSTEM = f"""You are a careful coding agent working in a local project.
Work style: explore before changing; read a file before editing it; verify your work by running it.
Keep your final answer short: what you did and which files changed.
<env>
cwd: {ROOT}
os: {platform.system()}
date: {date.today().isoformat()}
</env>"""


# ───────────────────────────── the agent loop ─────────────────────────────
def run_tool(block) -> dict:
    print(f"  🔧 {block.name}({str(block.input)[:100]})")
    try:
        out = TOOLS[block.name](**block.input)
        return {"type": "tool_result", "tool_use_id": block.id, "content": out}
    except Exception as e:  # errors go back to the model, not up the stack
        return {"type": "tool_result", "tool_use_id": block.id,
                "content": f"Error: {type(e).__name__}: {e}", "is_error": True}


def run_agent(task: str, client=None) -> str:
    client = client or get_client()
    messages = [{"role": "user", "content": task}]
    for step in range(1, MAX_STEPS + 1):
        resp = client.messages.create(model=MODEL, max_tokens=4096, system=SYSTEM,
                                      tools=TOOL_SPECS, messages=messages)
        messages.append({"role": "assistant", "content": resp.content})
        for b in resp.content:
            if b.type == "text" and b.text.strip():
                print(f"💬 {b.text}")

        if resp.stop_reason != "tool_use":
            return "".join(b.text for b in resp.content if b.type == "text")

        results = [run_tool(b) for b in resp.content if b.type == "tool_use"]
        messages.append({"role": "user", "content": results})
    return f"Stopped after {MAX_STEPS} steps."


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('usage: python mini_harness.py "<task>"')
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("Set ANTHROPIC_API_KEY first: export ANTHROPIC_API_KEY=sk-ant-...")
    print("\n✅", run_agent(" ".join(sys.argv[1:])))
