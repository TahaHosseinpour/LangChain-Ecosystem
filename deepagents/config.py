"""Configuration: load environment variables and build the LLM."""

import os
import sys
from pathlib import Path

# Ensure UTF-8 output in the Windows terminal
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdin.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

# Directory the agent is allowed to operate in (current folder by default)
WORKDIR = Path(os.getenv("AGENT_WORKDIR", ".")).resolve()


def build_model() -> ChatOpenAI:
    """Create the OpenAI-compatible chat model from environment settings."""
    return ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o"),
        api_key=os.getenv("OPENAI_API_KEY"),
        base_url=os.getenv("OPENAI_BASE_URL") or None,  # optional custom base URL
        temperature=0,
        timeout=60,        # fail fast instead of hanging forever
        max_retries=1,     # don't silently retry for a long time
    )
