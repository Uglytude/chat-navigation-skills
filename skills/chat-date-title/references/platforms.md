# Platform support and boundaries

Verified on 2026-11-30 for this package's preparation:

| Capability | Evidence | Boundary |
| --- | --- | --- |
| Codex desktop current-chat rename | Native rename returned the requested date-prefixed title; metadata read-back and human confirmation succeeded | This verifies a real current-chat rename, not every future host/version |
| Title calculation | Automated checks cover date replacement, repeat calls, manual topic preservation, empty/unknown titles, invalid input and timezone date boundaries | Calculation does not mutate an app |
| Claude desktop rename | Officially documented; this package has no completed desktop integration test | Do not describe it as tested or automatically enabled |
| Claude terminal naming | Official `/rename` and `--name` interfaces | A printed slash command is a manual fallback |

Official sources:

- [Claude desktop session management](https://code.claude.com/docs/en/desktop#work-across-sessions).
- [Claude session naming](https://code.claude.com/docs/en/sessions#name-your-sessions).
- [SessionStart hook](https://code.claude.com/docs/en/hooks#sessionstart).
- [UserPromptSubmit hook](https://code.claude.com/docs/en/hooks#userpromptsubmit).

Hook support is an optional integration path, not installed by this package. `session_title` is a custom title; an absent value can still mean a generated title exists. Do not replace such a title with an invented theme. `UserPromptSubmit` can also fire for scheduled work and background messages, so it is not evidence that a human just continued a chat. Confirm the local version and event behavior before preparing an automation.
