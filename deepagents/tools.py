"""Tools for the coding agent (operate on the real filesystem / shell)."""

import os
import subprocess
from pathlib import Path

from langchain_core.tools import tool

from config import WORKDIR


@tool
def read_file(path: str) -> str:
    """Read and return the full text content of a file at the given path."""
    try:
        return Path(path).read_text(encoding="utf-8")
    except Exception as exc:  # noqa: BLE001
        return f"ERROR reading {path}: {exc}"


@tool
def write_file(path: str, content: str) -> str:
    """Create or overwrite a file at the given path with the provided content."""
    try:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return f"OK: wrote {len(content)} chars to {path}"
    except Exception as exc:  # noqa: BLE001
        return f"ERROR writing {path}: {exc}"


@tool
def list_files(path: str = ".") -> str:
    """List the files and folders inside the given directory path."""
    try:
        entries = sorted(os.listdir(path))
        return "\n".join(entries) if entries else "(empty)"
    except Exception as exc:  # noqa: BLE001
        return f"ERROR listing {path}: {exc}"


@tool
def run_command(command: str) -> str:
    """Run a shell command in the working directory and return its output.

    Use this to run tests, install packages, or execute scripts.
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=str(WORKDIR),
            capture_output=True,
            text=True,
            timeout=120,
        )
        out = (result.stdout or "") + (result.stderr or "")
        return out.strip() or f"(no output, exit code {result.returncode})"
    except Exception as exc:  # noqa: BLE001
        return f"ERROR running command: {exc}"


# All tools exposed to the agent
TOOLS = [read_file, write_file, list_files, run_command]
