<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/opl-skills-logo-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/opl-skills-logo.webp" />
    <img src="assets/branding/opl-skills-logo.webp" alt="OPL Skills logo" width="132" decoding="async" />
  </picture>
</p>

<p align="center"><strong>English</strong> | <a href="./README.zh-CN.md">中文</a></p>

<h1 align="center">OPL Skills</h1>

Independently useful public Codex workflows maintained by `gaofeng21cn`. The
canonical repository is `gaofeng21cn/opl-skills`.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/opl-skills-overview-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/opl-skills-overview.webp" />
    <img src="assets/branding/opl-skills-overview.webp" alt="OPL Skills catalog overview" width="100%" decoding="async" loading="lazy" />
  </picture>
</p>

## Repository Role

OPL-owned software-development Skills live in the OPL Flow Plugin and share one
installation and update lifecycle. This repository keeps only reusable
non-development workflows that remain useful without OPL Flow.

The [Skill catalog](contracts/skill-catalog.json) owns the current identities,
source paths, and categories. Individual `SKILL.md` files own their workflow
instructions and load supporting references only for that subject.

Personal Skills belong in the owner's private OPL Instance. OpenAI and
third-party Skills are installed and updated through their native owner channel;
this repository does not copy them.

## Catalog

[`contracts/skill-catalog.json`](contracts/skill-catalog.json) maps each current
Skill ID to its source path and browsing category. Categories never install
Skills. There are no presets or wildcard installation rules.

## Package & Install

### OPL Package (`opl.package.v2`)

This repository ships a root [`opl-package.json`](opl-package.json)
(`schema_version: "opl.package.v2"`, `id: "opl-skills"`) exposing all cataloged
Skills as `opt_in` extensions (`ghcr.io/gaofeng21cn/one-person-lab-packages/opl-skills`).
Repository validation enforces 1-to-1 parity between `opl-package.json`,
`contracts/skill-catalog.json`, and `skills/*/SKILL.md`.

### Standalone Codex Installer

Install only the requested Skill IDs with the bundled Codex installer:

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo gaofeng21cn/opl-skills \
  --path skills/<skill-name>
```

The private OPL Instance may record an explicit desired inventory for multiple
machines. Each node still installs from this owner; Fleet reports presence and
does not copy Skill bytes between machines.

### Mac disk diagnosis and cleanup

[`mac-disk-steward`](skills/mac-disk-steward/SKILL.md) investigates new disk
usage, evaluates developer and test residue, and chooses between removal,
NAS storage, cloud-file eviction, and local retention. Its helpers capture
read-only space baselines and verify copied file trees or tar archives; they
do not delete source data. Baseline capture requires macOS; the Python helpers
use only the standard library (Python 3.9 or newer).

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo gaofeng21cn/opl-skills \
  --path skills/mac-disk-steward
```

Invoke `$mac-disk-steward` to investigate disk growth or clean up an explicitly
authorized scope. Optional NAS paths and local retention choices belong in the
user's `~/.config/mac-disk-steward/profile.json`; no personal profile is included.

## Development

```bash
python scripts/validate_skills.py
python -m unittest tests/test_validate_skill_catalog.py
pytest skills/apple-mail/tests/test_mail_meta.py -q
python -m unittest discover -s skills/mac-disk-steward/tests
```

Each Skill must remain independently installable. Public source must not contain
credentials, machine inventories, private remotes, or absolute personal paths.

Update a workflow's instructions together with its helper or source contract.
Keep one owner for each procedure; link to another Skill instead of copying its
implementation or routing policy. Replace superseded advice in place and keep
completed history in Git. Retiring a workflow removes its catalog entry,
payload, obsolete checks, and inbound references together after caller cutover;
do not preserve compatibility instructions in active Skills.
