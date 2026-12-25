<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/opl-skills-logo-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/opl-skills-logo.webp" />
    <img src="assets/branding/opl-skills-logo.webp" alt="OPL Skills logo" width="132" decoding="async" />
  </picture>
</p>

<p align="center"><strong>English</strong> | <a href="./README.zh-CN.md">中文</a></p>

<h1 align="center">OPL Skills (Archived)</h1>

> **Repository Archived (December 2026):** `gaofeng21cn/opl-skills` has completed its role as a general catch-all skills repository and is now archived in read-only mode. Every workflow previously hosted here has been consolidated without capability loss into its canonical domain-owning OPL Package and repository:
>
> | Former Skill | New Canonical Repository & Package | Install / Source Path |
> | --- | --- | --- |
> | `mac-disk-steward` | [`gaofeng21cn/opl-fleet-bridge`](https://github.com/gaofeng21cn/opl-fleet-bridge) | `skills/mac-disk-steward` |
> | `apple-mail` & `mail-triage` (consolidated) | [`gaofeng21cn/opl-persona`](https://github.com/gaofeng21cn/opl-persona) (`opl-persona`) | `skills/apple-mail` (`opl packages install opl-persona`) |
> | `academic-defense-prep` | [`gaofeng21cn/med-scholar-skills`](https://github.com/gaofeng21cn/med-scholar-skills) (`mas-scholar-skills`) | `skills/academic-defense-prep` (`opl packages install mas-scholar-skills`) |
> | `xiaohongshu-repo-scout` | [`gaofeng21cn/rednote-steward`](https://github.com/gaofeng21cn/rednote-steward) (`rednote-steward`) | `skills/xiaohongshu-repo-scout` (`opl packages install rednote-steward`) |
> | `evidence-bound-closeout` | [`gaofeng21cn/opl-flow`](https://github.com/gaofeng21cn/opl-flow) (`opl-flow` `software-development`) | `skills/software-development/references/delivery/evidence-bound-closeout.md` & `scripts/fresh_artifact_closeout.py` |
> | `external-learning-landing` | [`gaofeng21cn/opl-flow`](https://github.com/gaofeng21cn/opl-flow) (`opl-flow` `software-development`) | `skills/software-development/references/architecture/external-learning-landing.md` |

## Historical Overview

Independently useful public Codex workflows formerly maintained by `gaofeng21cn` prior to domain-aligned OPL Package v2 consolidation.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/opl-skills-overview-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/opl-skills-overview.webp" />
    <img src="assets/branding/opl-skills-overview.webp" alt="OPL Skills catalog overview" width="100%" decoding="async" loading="lazy" />
  </picture>
</p>

## Historical Validation

```bash
python scripts/validate_skills.py
python -m unittest tests/test_validate_skill_catalog.py
```
