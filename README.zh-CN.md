<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/opl-skills-logo-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/opl-skills-logo.webp" />
    <img src="assets/branding/opl-skills-logo.webp" alt="OPL Skills 标志" width="132" decoding="async" />
  </picture>
</p>

<p align="center"><a href="./README.md">English</a> | <strong>中文</strong></p>

<h1 align="center">OPL Skills（已归档）</h1>

> **仓库归档说明（2026 年 12 月）：** `gaofeng21cn/opl-skills` 已完成早期通用综合技能仓的过渡历史使命，现已正式转为只读归档状态。原仓库收录的全部 7 项技能均已零能力损失并入各自权责清晰的领域主仓库与标准 `opl.package.v2` 软件包：
>
> | 原技能 ID | 现归属主仓库与标准包 | 新安装 / 源码路径 |
> | --- | --- | --- |
> | `mac-disk-steward` | [`gaofeng21cn/opl-fleet-bridge`](https://github.com/gaofeng21cn/opl-fleet-bridge) | `skills/mac-disk-steward` |
> | `apple-mail` 与 `mail-triage`（已合一） | [`gaofeng21cn/opl-persona`](https://github.com/gaofeng21cn/opl-persona)（`opl-persona`） | `skills/apple-mail`（`opl packages install opl-persona`） |
> | `academic-defense-prep` | [`gaofeng21cn/med-scholar-skills`](https://github.com/gaofeng21cn/med-scholar-skills)（`mas-scholar-skills`） | `skills/academic-defense-prep`（`opl packages install mas-scholar-skills`） |
> | `xiaohongshu-repo-scout` | [`gaofeng21cn/rednote-steward`](https://github.com/gaofeng21cn/rednote-steward)（`rednote-steward`） | `skills/xiaohongshu-repo-scout`（`opl packages install rednote-steward`） |
> | `evidence-bound-closeout` | [`gaofeng21cn/opl-flow`](https://github.com/gaofeng21cn/opl-flow)（`opl-flow` `software-development`） | `skills/software-development/references/delivery/evidence-bound-closeout.md` 及 `scripts/fresh_artifact_closeout.py` |
> | `external-learning-landing` | [`gaofeng21cn/opl-flow`](https://github.com/gaofeng21cn/opl-flow)（`opl-flow` `software-development`） | `skills/software-development/references/architecture/external-learning-landing.md` |

## 历史定位存档

本仓库早期承载无需依赖 `opl-flow` 的通用公开技能工作流；随着 OPL Package v2 领域化分发体系成熟，所有技能均已按宿主职责回收到对应领域包统一维护与校验。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/opl-skills-overview-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/opl-skills-overview.webp" />
    <img src="assets/branding/opl-skills-overview.webp" alt="OPL Skills 独立公开技能目录总览" width="100%" decoding="async" loading="lazy" />
  </picture>
</p>

## 历史契约校验

```bash
python scripts/validate_skills.py
python -m unittest tests/test_validate_skill_catalog.py
```
