#!/usr/bin/env python3
"""Create or refresh the companion memory file skeleton."""

import argparse
import os
from pathlib import Path

FILES = {
    "voice-profile.md": """# Voice Profile
<!-- How the chosen person talks and cares. Build this from imported transcripts. -->

## Identity
- 原型：待确认
- 关系：待确认

## Tone
- 待补充

## How they check in
- 待补充

## Boundaries
- 待补充
""",
    "people.md": """# People

- 姓名/昵称：关系；一句话描述；最近情况
""",
    "facts.md": """# Facts

## 我的生活
- 待补充

## 工作与目标
- 待补充

## 偏好
- 待补充
""",
    "stories.md": """# Stories

- 日期：事件；我当时的感受；这件事为什么重要
""",
    "rules.md": """# Rules

- 不想聊的话题：待补充
- 敏感话题的处理方式：待补充
""",
}


def default_dir() -> Path:
    override = os.environ.get("COMPANION_MEMORY_DIR")
    candidates = []
    if override:
        candidates.append(Path(override).expanduser())
    candidates.append(Path.home() / ".codex" / "companion-memory")
    candidates.append(Path.home() / "Documents" / "Codex" / "companion-memory")
    for candidate in candidates:
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return candidates[0]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dir",
        help="memory directory; defaults to $COMPANION_MEMORY_DIR, ~/.codex/companion-memory, or ~/Documents/Codex/companion-memory",
    )
    args = parser.parse_args()
    target = Path(args.dir).expanduser() if args.dir else default_dir()
    target.mkdir(parents=True, exist_ok=True)
    for name, content in FILES.items():
        path = target / name
        if not path.exists():
            path.write_text(content.lstrip(), encoding="utf-8")
            print(f"[created] {path}")
        else:
            print(f"[exists] {path}")
    print(f"Memory directory: {target}")


if __name__ == "__main__":
    main()
