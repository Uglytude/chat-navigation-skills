# Reading chat sources

## Codex desktop

Discover the app's `list_threads` and `read_thread` tools. Read active and archived pages separately when required. Follow both history-page and within-turn item cursors; an apparently empty or truncated turn is not proof of no human question. Prefer compact reads and filter locally instead of dumping unrelated conversation history.

If native history is incomplete and the user authorizes local history, logs commonly live under `~/.codex/sessions`. Formats vary: some contain `event_msg` user-message records, others contain `response_item` messages with role `user` and text content. These can represent the same prompt, so avoid double counting. User-role payloads can also contain injected project instructions or environment context. Inspect the record's provenance and wrappers before treating it as a human message.

Keep the native thread ID as the chat identity. An accepted Codex desktop chat URI is `codex://threads/<thread-id>`; substitute only an ID returned by the app. Record whether the actual reopening behavior has been exercised on the user's surface.

## Claude Code desktop and terminal

The desktop's native session tools do not necessarily see terminal, cloud, or extension sessions. Their default listing can omit archived sessions and the current chat; inspect the current version's capabilities, pagination and scope.

Local transcript records commonly live under `~/.claude/projects`, and `history.jsonl` may be incomplete for desktop use. Check actual transcript coverage instead of concluding “no chats” from a sparse history file. Discover the configured storage location rather than scanning an entire home directory.

On macOS, desktop session metadata may live under `~/Library/Application Support/Claude/claude-code-sessions`. Relevant fields observed during preparation include `sessionId`, `cliSessionId`, `priorCliSessionIds`, and `title`. Read only the necessary identity fields, not unrelated account or connector configuration. Treat this as a version-dependent local format, not a stable public API. Never write these files.

A desktop tab can retain its identity while its underlying CLI session ID changes. Aggregate those transcripts under the desktop tab. Forks may contain copies of ancestor messages with the same UUID; preserve the relationship and avoid counting the copied question as new. Same title or same text is insufficient evidence to merge two chats.

Human records can be mixed with scheduled prompts, tool results, compaction summaries, other-session messages, background-agent results, interruption notices, and local-command output. Store the inclusion/exclusion reason for ambiguous cases. A message only describing an image's dimensions is not itself a human question; image-dependent requests can still be meaningful when paired with their human prompt.

Do not construct a desktop chat URL from a CLI UUID or bridge-session ID without a verified mapping. CLI resume-by-ID support does not establish desktop reopen-by-ID support.

Official references: [sessions](https://code.claude.com/docs/en/sessions), [desktop sessions](https://code.claude.com/docs/en/desktop#work-across-sessions).
