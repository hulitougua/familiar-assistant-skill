# Memory Schema

All memory lives in one data dir (see SKILL.md). Each file is Markdown with short entries. Keep files small enough to search with `rg`; under 200 lines each.

## Files

### voice-profile.md
The persona to mirror. Derived from the chosen person's messages, not from the user alone.

- `Identity`: who the person is to the user, relationship, their situation.
- `Tone`: sentence length, emoji/口头禅, humor, directness.
- `How they check in`: typical openers, how they react to bad news, how they show care.
- `Boundaries`: topics they avoid or handle carefully.

### people.md
Key relationships with the user. One line per person: name, relationship, one-sentence context, recent status.

### facts.md
Durable facts about the user's life. Group by `我的生活`, `工作与目标`, `偏好`. Do not add transient chatter.

### stories.md
Meaningful events. Format: `日期：事件；我当时的感受；这件事为什么重要`.

### rules.md
User-set boundaries: topics to avoid, how to handle sensitive subjects, what never to bring up.

## Retrieval

- Before a companion reply, always read `voice-profile.md`.
- Use `rg -n "keyword"` on the data dir for names, topics, dates.
- If search returns nothing relevant, reply from the profile and current context only; do not invent memories.

## Updates

- Append new durable facts and stories after meaningful exchanges.
- Merge duplicates and delete stale entries during each update.
- Mark uncertain entries with `?` and confirm with the user when the uncertainty matters.
- `forget <topic>`: delete related entries only after the user confirms.

## Privacy

- Never write raw full transcripts into memory files unless the user explicitly asks.
- Never copy memory or transcript content into shared or public outputs.
