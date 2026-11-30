---
name: chat-date-title
description: Add or refresh a local-date YYMMDD_ prefix on the current Codex or Claude Code chat title while preserving its topic and manual edits. Use when the user requests dated chat titles or an existing preference authorizes them.
---

# Date the current chat title

Make a chat easier to find with `YYMMDD_original topic`. The prefix means the day this chat is used, not its creation date. Historical questions keep their own timestamps.

## Read before changing

1. Resolve the current chat's stable ID and read its actual title. Use the user/client timezone and date; do not silently substitute the shell host's date. If neither timezone nor location is known, clarify it.
2. Preserve the topic exactly, including manual edits. Replace only a leading six-digit, valid `YYMMDD` calendar date plus underscore. An impossible date such as `202612_` is part of the topic, so prepend the new date without removing it. If already correct, do nothing.
3. A genuinely untitled new chat can use a short topic from the first human request. An unavailable title is not an untitled chat: report the missing capability instead of guessing a replacement.
4. Change only this chat, then read the title back. Other chats need a separate explicit request.

For deterministic calculation, run the bundled helper; it does not rename anything:

```bash
python3 scripts/date_title.py '270101_Example topic' --timezone UTC --date 2027-01-02
```

Resolve the script relative to this skill's installation directory. `--date` accepts the client date or a test date; without it the helper obtains today's date in the required timezone. Output is JSON with `title` and `changed`.

## Use the available platform capability

**Codex desktop:** discover the app's `read_thread` and `set_thread_title` tools. Read current-chat metadata, compute the title, call the rename tool only when needed, and read back. Tool names can carry a provider prefix. Do not use a different chat from a recent-history list as a substitute for the current one.

**Claude Code desktop:** inspect the native tools available in that desktop chat. Use a supported current-session rename operation only when both target ID and existing title are known; verify the displayed title through the app. Official documentation describes session management, but a CLI subprocess does not inherit desktop-only tools. If this surface lacks a verified rename operation, say so. Do not edit desktop metadata, SQLite files, or JSONL transcripts to simulate a rename.

**Claude Code terminal:** `/rename <title>` is a user-entered interactive command; merely printing it is not execution. If no callable native rename capability exists, provide the calculated command as the manual fallback and mark the result as awaiting execution. The startup option `--name` applies when the user is already starting a new session, not as a reason to create one.

## Automation and evidence

Installing a skill makes the procedure available; it does not guarantee execution on every prompt or chat open. Automatic invocation needs a separately authorized rule or hook for that host. Preserve existing rules and settings. Do not install hooks or edit global instruction files as an implied part of using this skill.

Report separately: calculated title, tool success, read-back title, and any user-visible validation. A unit test of title calculation does not verify desktop integration. Cross-day behavior, repeat invocation, manual-title preservation, and persistence after reopening need their own evidence before claiming them.

For platform limitations and official references, see [platforms.md](references/platforms.md).
