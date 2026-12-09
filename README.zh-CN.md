<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/opl-skills-logo-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/opl-skills-logo.webp" />
    <img src="assets/branding/opl-skills-logo.webp" alt="OPL Skills 标志" width="132" decoding="async" />
  </picture>
</p>

<p align="center"><a href="./README.md">English</a> | <strong>中文</strong></p>

<h1 align="center">OPL Skills</h1>

由 `gaofeng21cn` 维护、可独立安装复用的公开 Codex 技能工作流集合（主仓库 `gaofeng21cn/opl-skills`）。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/opl-skills-overview-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/opl-skills-overview.webp" />
    <img src="assets/branding/opl-skills-overview.webp" alt="OPL Skills 独立公开技能目录总览" width="100%" decoding="async" loading="lazy" />
  </picture>
</p>

## 仓库定位与职责边界

OPL 体系内的软件研发类 Skills 归属 OPL Flow 插件并共享统一的研发安装与升级生命周期；本仓库仅收录**无需依赖 OPL Flow 即可独立发挥价值的通用非研发工作流**。

[`contracts/skill-catalog.json`](contracts/skill-catalog.json) 持有当前全部公开 Skill 的唯一标识、源码路径与分类元数据；各子目录下的 `SKILL.md` 负责自身工作流指令，并仅在需要时按主题加载参考资料。

个人私有 Skills 归属维护者私有的 OPL Instance 仓库；OpenAI 官方与第三方 Skills 通过各自原生渠道安装与更新，本仓库不做镜像复制。

## 技能目录

[`contracts/skill-catalog.json`](contracts/skill-catalog.json) 将每个精确 Skill ID 映射至源码目录与浏览分类。分类标签仅用于检索，不触发批量或通配安装，也不设隐式预设包。

## 包标准与按需安装

### OPL 标准包（`opl.package.v2`）

仓库根目录提供 [`opl-package.json`](opl-package.json)（`schema_version: "opl.package.v2"`，`id: "opl-skills"`），将目录内全部公开技能以 `opt_in` 按需启用方式纳入统一 OCI 包分发契约（`ghcr.io/gaofeng21cn/one-person-lab-packages/opl-skills`）。校验门禁强制锁定 `opl-package.json`、`contracts/skill-catalog.json` 与 `skills/*/SKILL.md` 的一对一对齐。

### 单技能独立安装

使用 Codex 内置安装器按精确 Skill ID 安装所需技能：

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo gaofeng21cn/opl-skills \
  --path skills/<skill-name>
```

私有 OPL Instance 可声明多机期望状态清单，但各节点仍直接从本源仓库拉取安装；Fleet 仅汇报存在性，不在机器间复制技能字节。

### 示例：Mac 磁盘空间诊断与清理（`mac-disk-steward`）

[`mac-disk-steward`](skills/mac-disk-steward/SKILL.md) 用于排查新增磁盘占用、评估开发与测试残留，并在直接清理、迁移至 NAS、云盘本地驱逐与保留本机之间做出可核验决策。配套脚本仅执行只读空间基线采集与归档校验（基于 Python 3.9+ 标准库），绝不静默删除源数据：

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo gaofeng21cn/opl-skills \
  --path skills/mac-disk-steward
```

需要配置个人 NAS 路径或本地保留策略时，保存在本机 `~/.config/mac-disk-steward/profile.json`，公开仓库不包含任何个人环境配置。

## 开发与校验

```bash
python scripts/validate_skills.py
python -m unittest tests/test_validate_skill_catalog.py
pytest skills/apple-mail/tests/test_mail_meta.py -q
python -m unittest discover -s skills/mac-disk-steward/tests
```

每个 Skill 须保持独立可安装，公开源码严禁包含凭据、机器清单、私有远端或个人绝对路径。
