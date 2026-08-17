# 熟悉的助理 (Familiar Assistant)

A Codex skill that turns chat transcripts into a private AI companion with long-term memory.

It distills imported WeChat/微信 or other chat history into a voice profile and life memory, then chats with you using that memory in the tone of a person you choose, such as a close friend.

## Install

Clone or copy the `familiar-assistant/` folder into your Codex skills directory:

```bash
git clone <this-repo> familiar-assistant-skill
cp -r familiar-assistant-skill/familiar-assistant ~/.codex/skills/
```

On Windows:

```powershell
Copy-Item -Recurse familiar-assistant-skill\familiar-assistant $HOME\.codex\skills\
```

## Usage

Start a Codex chat and say something like:

- “帮我导入这段微信聊天，然后陪我聊聊”
- “用我朋友的语气陪我说会话”

The skill will ask who to mirror, build the memory, and remember you across future conversations. Memory defaults to `~/.codex/companion-memory`, falling back to `~/Documents/Codex/companion-memory` (override with the `COMPANION_MEMORY_DIR` environment variable).

## Privacy

This skill is designed for private, local use.

- Chat transcripts and distilled memory stay on your machine.
- Never commit or publish the memory directory.
- The persona is a private mirror of a real person's style; do not use it to deceive anyone.
- The `assets/sample-voice-profile.md` is fictional; replace it with your own profile.

## License

MIT
