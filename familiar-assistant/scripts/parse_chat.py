#!/usr/bin/env python3
"""Normalize pasted chat transcripts into JSONL messages.

Supports two common shapes:
1. Timestamp blocks: "2024-01-01 12:30:45 Alice" followed by message lines.
2. Inline messages: "Alice: hello" or "Alice：你好".
"""

import argparse
import json
import re
import sys
from pathlib import Path

TS_LINE = re.compile(
    r"^\s*(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})"
    r"(?:\s+(\d{1,2}):(\d{2})(?::(\d{2}))?)?"
    r"(?:\s+([^:：]{1,40}))?\s*$"
)
INLINE = re.compile(r"^\s*([^:：]{1,40}?)\s*[:：]\s*(.+)$")


def parse_text(text: str) -> list[dict]:
    messages = []
    current = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        match = TS_LINE.match(line)
        if match:
            if current is not None and current["text"]:
                messages.append(current)
            year, month, day = match.group(1), match.group(2), match.group(3)
            hour = int(match.group(4) or "0")
            minute = int(match.group(5) or "0")
            second = int(match.group(6) or "0")
            timestamp = (
                f"{year}-{int(month):02d}-{int(day):02d} "
                f"{hour:02d}:{minute:02d}:{second:02d}"
            )
            speaker = (match.group(7) or "").strip() or None
            current = {"timestamp": timestamp, "speaker": speaker, "text": ""}
            continue
        match = INLINE.match(line)
        if match and (current is None or current["text"]):
            if current is not None and current["text"]:
                messages.append(current)
            current = {
                "timestamp": None,
                "speaker": match.group(1).strip(),
                "text": match.group(2).strip(),
            }
            continue
        if current is not None:
            current["text"] = (
                f"{current['text']} {line}".strip()
                if current["text"]
                else line
            )
        else:
            current = {"timestamp": None, "speaker": None, "text": line}
    if current is not None and current["text"]:
        messages.append(current)
    return messages


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdin.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="input text file; defaults to stdin")
    parser.add_argument("--output", "-o", help="output JSONL file; defaults to stdout")
    args = parser.parse_args()
    if args.input:
        text = Path(args.input).read_text(encoding="utf-8-sig")
    else:
        text = sys.stdin.read()
    messages = parse_text(text)
    lines = [json.dumps(m, ensure_ascii=False) for m in messages]
    output = "\n".join(lines) + ("\n" if lines else "")
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
    else:
        sys.stdout.write(output)


if __name__ == "__main__":
    main()
