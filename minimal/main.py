"""Main module for the minimal Claude API client."""

import argparse
import os
import sys
from pathlib import Path
import anthropic


def build_context(files: list[str]) -> str:
    """Build context string from file contents."""
    if not files:
        return ""

    parts = []
    for file_path in files:
        try:
            content = Path(file_path).read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            content = f"[Error reading file: {e}]"
        parts.append(f"<file path=\"{file_path}\">\n{content}\n</file>")

    return "\n\n".join(parts)


def chat(message: str, system_prompt: str | None = None, context: str = "") -> str:
    """Send a message to Claude and return the response."""
    client = anthropic.Anthropic()

    if context:
        full_message = f"{context}\n\n{message}"
    else:
        full_message = message

    kwargs = {
        "model": "claude-opus-4-5-20251101",
        "max_tokens": 16*1024,
        "messages": [
            {"role": "user", "content": full_message}
        ]
    }

    if system_prompt:
        kwargs["system"] = system_prompt

    response = client.messages.create(**kwargs)

    return response.content[0].text


def main():
    """Run a single prompt against Claude."""
    parser = argparse.ArgumentParser(description="Minimal Claude API client")
    parser.add_argument("prompt", help="The prompt to send to Claude")
    parser.add_argument("files", nargs="*", help="Files to include as context")
    parser.add_argument("-s", "--system", default="system_prompt.txt", help="Path to system prompt file")
    args = parser.parse_args()

    verbose = os.environ.get("MINIMAL_VERBOSE", "0") == "1"

    system_prompt = None
    system_path = Path(args.system)
    if system_path.exists():
        system_prompt = Path(args.system).read_text()

    context = build_context(args.files)

    response = chat(args.prompt, system_prompt, context)
    print(response)
    if verbose:
        print("\n----\n", file=sys.stderr)
        print(response, file=sys.stderr)


if __name__ == "__main__":
    main()
