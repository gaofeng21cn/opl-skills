---
name: mail-triage
description: Use when triaging today's new emails via the local macOS Apple Mail L0 adapter (when MailX Cloud MCP `mailx_*` is unavailable or local Mail.app state is explicitly requested), filtering academic review invitations, or explaining manuscript status updates under `opl-persona` mail policy governance.
---

# Mail Triage (L0 Local Companion Aligned with `opl-persona`)

## Overview

This skill provides same-day inbox screening, academic review-invitation filtering,
and manuscript status explanation on top of the local `apple-mail` L0 adapter,
while sharing the same mail governance contract and 7-way classification taxonomy
defined by `opl-persona` (`communications.mail.v1#triage.propose` / `opl-mailx-mail-triage-evidence.v1`).

## Route Selection (L2 MailX vs. L0 Apple Mail)

Choose **one** mailbox-fact route before inspecting messages:

- **Prefer L2 MailX Cloud MCP (`mailx_*` + `opl-persona`)** when available for:
  - complete multi-account inbox coverage, multi-day windows, or explicit IMAP sync freshness;
  - auditable batch proposals (`communications.mail.v1#triage.propose`), draft creation, or filing;
  - stable manuscript author/recipient header routing across historical threads.
- **Use this skill with `apple-mail` (L0 Local Adapter)** when:
  - MailX Cloud MCP (`mailx_*`) is unavailable or offline;
  - the user explicitly asks to inspect Apple Mail / `Mail.app` on this Mac;
  - the request depends on UI-local `Mail.app` mailbox or read/unread state for a quick same-day screen.

Honor a route the user names explicitly. Never scan the same request through both
routes or mix handles across routes:

- `apple-mail` uses the exact `(id, account, mailboxPath)` tuple.
- MailX Cloud (`mailx_*`) uses its own `(account, folder, message_id / conversation_id)` identifiers.
- If an L0 screen reveals that full-mailbox or server-synced coverage is required, state the handoff and restart fact gathering in MailX Cloud instead of combining results.

## Persona Mail Policy Resolution

Before making personal triage or routing judgments, resolve policy inputs in order:

1. **OPL Persona Knowledge Registry** (when running inside an OPL profile, e.g. `$OPL_PROFILE_DIR` or `~/Library/Application Support/OPL/opl/profiles/<profile>`): read `<profile>/data/persona/knowledge-inputs.json` and load the registered `mail_policy` entry (plus optional `identity`, `team`, and `projects` entries).
2. **Standalone Fallback**: when no active OPL profile or `mail_policy` source is registered, apply this skill's built-in academic/collaborator rules and [`references/journal-evaluation.md`](references/journal-evaluation.md).

Reading policy inputs never grants permission to send, delete, archive, move, or mark mail without explicit user approval.

## Triage Taxonomy (`opl-persona` 7-Way Classification)

Assign every triaged message thread one primary `classification` and one `priority`:

- **`classification`**:
  - `remind`: time-sensitive deadline, editorial/proof action, or commitment requiring a reminder
  - `needs_user_reply`: direct collaborator, editorial, institutional, or personal message awaiting user judgment
  - `draft_candidate`: routine reply where a draft response can be prepared for review
  - `archive_candidate`: low-signal notification or completed update safe to archive after review
  - `trash_candidate`: verifiable spam, predatory solicitation, or disposable promotional noise
  - `fyi`: noteworthy status update (such as manuscript under-review progression) requiring awareness without immediate action
  - `needs_more_context`: ambiguous message requiring thread recovery before classification
- **`priority`**: `highest`, `high`, `normal`, or `low`.

## Workflow

1. Confirm the L0 `apple-mail` route applies and locate `apple_apps.py` relative to the sibling `apple-mail` skill (`../apple-mail/scripts/apple_apps.py` from this `SKILL.md` directory).
2. Load `mail_policy` (and optional `identity` / `team` / `projects`) from `<profile>/data/persona/knowledge-inputs.json` when available.
3. Start with lightweight header metadata rather than full bodies:

```bash
APPLE_MAIL_CLI="<path-to-apple-mail-skill>/scripts/apple_apps.py"
python3 "$APPLE_MAIL_CLI" mail triage-meta --limit 8 --include-read --on-date "YYYY-MM-DD"
```

4. Keep messages prioritized by `mail_policy`. Without a custom policy overlay, keep at least:
   - reputable journal review invitations
   - manuscript status updates, proofs, and revision decisions
   - manuscript conversations or co-author threads
   - editorial responsibilities
   - direct academic, clinical, collaborator, or institutional requests
5. For each kept candidate, read the body using the exact `(id, account, mailboxPath)` tuple:

```bash
python3 "$APPLE_MAIL_CLI" mail read --id <id> --account "<account>" --mailbox-path "<mailbox>"
```

6. If a message lands in `needs_more_context`, run thread-aware search using a structured clue (manuscript ID, title fragment, sender, grant/project code):

```bash
python3 "$APPLE_MAIL_CLI" mail search --account "<account>" --query "<manuscript id or title fragment>" --limit 10 --include-read
```

7. Read 1–2 related messages from the thread only when needed to resolve what changed and who is waiting.
8. If complete-inbox coverage, fresh IMAP sync, or draft/batch execution is needed, hand off cleanly to MailX Cloud (`mailx_*`).

## Review Invitations

- Extract the journal and publisher from subject, sender, and body.
- Keep invitations from established, reputable journals matching the user's field or `mail_policy`.
- When journal reputation is uncertain, verify official journal/publisher indexing via search tools and consult [`references/journal-evaluation.md`](references/journal-evaluation.md).
- Classify unfamiliar, predatory, or unverified mass invitations as `trash_candidate` or `archive_candidate` (`low` priority) with a one-line dismissal note.

## Status Updates and Manuscript Threads

Do not reduce manuscript updates to title-only notifications. Explain:

- which manuscript or project the thread concerns
- what specifically changed (e.g., under review, decision ready, revision requested, proof available)
- what it implies in the current thread context
- the assigned `classification`, `priority`, and whether user action is needed

## Output Format

Present concise Chinese triage results respecting any active `mail_policy` report format. For each actionable or noteworthy email (`remind`, `needs_user_reply`, `draft_candidate`, `fyi`), include:

- `classification` & `priority`
- manuscript, journal, or sender subject
- what happened and why it matters
- recommended next action

Summarize `archive_candidate` / `trash_candidate` items in a compact dismissal line without mutating the mailbox unless explicitly instructed.
