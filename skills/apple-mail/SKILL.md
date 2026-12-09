---
name: apple-mail
description: Use only as the macOS offline/UI-local L0 Mail.app adapter when MailX Cloud MCP (`mailx_*`) is unavailable or local Mail.app UI state is explicitly requested, including listing accounts/mailboxes, inspecting or searching messages, and reading, marking, archiving, moving, or deleting mail. Do not use for other Apple native apps, webmail, or multi-account server-synced workflows when MailX is active.
---

# Apple Mail (macOS L0 Local Adapter)

## Overview

Under the TASTE v3 L0/L2 boundary:

- **L2 Canonical Mail Owner**: **MailX Cloud MCP** (`mailx_*` via `mailx.medopl.com`) owns multi-account server-synced search, auditable triage (`communications.mail.v1#triage.propose`), draft composition, and outbound delivery.
- **L0 Offline & UI-Local Adapter**: This skill is the zero-dependency macOS `Mail.app` entry point. It drives local `Mail.app` directly via JXA/AppleScript (with optional `--backend himalaya` CLI fallback) when `mailx_*` is unavailable/offline or when the user explicitly targets local `Mail.app` UI state (`accounts`, `mailboxes`, `recent`, `triage-meta`, `search`, `read`, `mark`, `move`, `archive`, `delete`).

## When to Use

- MailX Cloud MCP (`mailx_*`) is unavailable or the machine is operating offline (L0 fallback)
- User explicitly asks to inspect or mutate Apple Mail / `Mail.app` on this Mac
- Task depends on UI-local `Mail.app` mailbox or message state rather than server-side IMAP/MailX state

Do not use this skill for webmail sites opened in a browser, and prefer `mailx_*` whenever server-synced multi-account search or draft workflows are available.

## Command Surface

The helper lives next to this skill at `scripts/apple_apps.py` (resolve relative to this `SKILL.md` directory).
Optional `--backend {auto,mail-app,himalaya}` selects direct `Mail.app` execution vs
`himalaya` CLI delegation (default: `auto`).

Read-only commands:

```bash
python3 scripts/apple_apps.py mail accounts
python3 scripts/apple_apps.py mail mailboxes --account "iCloud"
python3 scripts/apple_apps.py mail recent --account "SYSU" --limit 1 --include-read
python3 scripts/apple_apps.py mail triage-meta --account "SYSU" --mailbox-path "INBOX" --limit 5 --include-read --on-date "2026-03-18"
python3 scripts/apple_apps.py mail search --account "SYSU" --query "invoice" --limit 20
python3 scripts/apple_apps.py mail search --account "SYSU" --query "Beta view" --limit 10 --include-read --include-body
python3 scripts/apple_apps.py mail read --id 141819 --account "SYSU" --mailbox-path "INBOX"
```

Mutation commands (`Mail.app` JXA local adapter only):

```bash
python3 scripts/apple_apps.py mail mark --id 141819 --account "SYSU" --mailbox-path "INBOX" --read true
python3 scripts/apple_apps.py mail move --id 141819 --account "SYSU" --mailbox-path "INBOX" --to-mailbox "Archive"
python3 scripts/apple_apps.py mail archive --id 141819 --account "SYSU" --mailbox-path "INBOX"
python3 scripts/apple_apps.py mail delete --id 141819 --account "SYSU" --mailbox-path "INBOX"
```

## Workflow

1. Confirm that the local L0 `Mail.app` route applies (either `mailx_*` is unavailable or `Mail.app` was explicitly requested).
2. For daily inbox triage, start with `triage-meta`.
3. For point lookups and thread recovery, use `search` (or hand off to MailX Cloud `mailx_mail_search` for full-mailbox indexed search).
4. For single-message inspection, use `recent`.
5. Capture the returned `id`, `account`, and `mailboxPath` tuple and keep handles strictly isolated to this L0 route.
6. Pass those exact values into `read`, `mark`, `move`, `archive`, or `delete`.
7. For creating, reviewing, or sending drafts, hand off to MailX Cloud (`mailx_draft_create` / `mailx_draft_reply`).

## Current Limits

- Header unfolding, RFC 2047 decoding, and date/Received parsing use Python's standard library `email.parser.HeaderParser` and `email.utils.parsedate_to_datetime`.
- `triage-meta` reads lightweight metadata from headers without loading message bodies.
- `search` prefers lightweight thread-aware matching when `--include-body` is not set; `--include-body` performs two-stage recall and batched body reads. For full-mailbox indexed search across accounts, use MailX Cloud (`mailx_*`).
- `read`, `mark`, `move`, `archive`, and `delete` are verified for top-level mailbox paths such as `INBOX` and `Archive`.
- After `move` or `archive`, `Mail.app` may assign a new internal numeric `id`; refresh it with another `recent` or `read` before the next mutation.

## Safety Rules

- Default to read-only exploration first.
- Never mix `Mail.app` numeric message IDs with MailX Cloud message/thread IDs.
- Before destructive actions (`move`, `archive`, `delete`), identify the exact target messages from `recent` or `search`.
- Prefer `mailboxPath` over `mailbox` when a folder name could be ambiguous.
