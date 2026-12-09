#!/usr/bin/env python3
"""Validate the OPL Skills source catalog and opl.package.v2 manifest parity."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "contracts/skill-catalog.json"
PACKAGE_PATH = ROOT / "opl-package.json"
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")


def load(path: Path = CATALOG_PATH) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("JSON payload must be an object")
    return payload


def load_package(path: Path = PACKAGE_PATH) -> dict[str, Any]:
    return load(path)


def validate_package_manifest(
    manifest: dict[str, Any],
    catalog_skills: dict[str, Any],
    root: Path = ROOT,
) -> list[str]:
    errors: list[str] = []
    if manifest.get("schema_version") != "opl.package.v2":
        errors.append("opl-package.json: schema_version must be opl.package.v2")
    if "content_lock" in manifest:
        errors.append("opl-package.json: legacy content_lock is forbidden in opl.package.v2")

    identity = manifest.get("identity")
    if not isinstance(identity, dict):
        errors.append("opl-package.json: identity must be an object")
    else:
        if identity.get("id") != "opl-skills":
            errors.append("opl-package.json: identity.id must be 'opl-skills'")
        version = identity.get("version")
        if not isinstance(version, str) or not SEMVER_RE.match(version):
            errors.append("opl-package.json: identity.version must be valid semver")
        if identity.get("license") != "Apache-2.0":
            errors.append("opl-package.json: identity.license must be 'Apache-2.0'")
        icon = identity.get("icon")
        if not isinstance(icon, str) or not icon or not (root / icon).is_file():
            errors.append("opl-package.json: identity.icon must reference an existing file")

    provides = manifest.get("provides")
    provided_skills = provides.get("skills") if isinstance(provides, dict) else None
    if not isinstance(provided_skills, list) or not provided_skills:
        errors.append("opl-package.json: provides.skills must be a non-empty list")
        return errors

    seen_ids: set[str] = set()
    for item in provided_skills:
        if not isinstance(item, dict):
            errors.append("opl-package.json: each provides.skills entry must be an object")
            continue
        skill_id = item.get("id")
        if not isinstance(skill_id, str) or not skill_id:
            errors.append("opl-package.json: provides.skills entry missing id")
            continue
        if skill_id in seen_ids:
            errors.append(f"opl-package.json: duplicate skill id '{skill_id}'")
        seen_ids.add(skill_id)
        if item.get("path") != f"./skills/{skill_id}":
            errors.append(f"opl-package.json: {skill_id} path must be './skills/{skill_id}'")
        if item.get("exposure") != "opt_in":
            errors.append(f"opl-package.json: {skill_id} exposure must be 'opt_in'")

    catalog_ids = set(catalog_skills)
    if seen_ids != catalog_ids:
        errors.append(
            "opl-package.json differs from skill-catalog.json: "
            f"missing={sorted(catalog_ids - seen_ids)} extra={sorted(seen_ids - catalog_ids)}"
        )
    return errors


def validate(
    payload: dict[str, Any],
    root: Path = ROOT,
    package_manifest: dict[str, Any] | None = None,
) -> list[str]:
    errors: list[str] = []
    if payload.get("schema") != "opl_skill_catalog.v2":
        errors.append("unsupported schema")
    if payload.get("classification_policy") != "metadata_only_never_implies_installation":
        errors.append("classification must not imply installation")

    skills = payload.get("skills")
    if not isinstance(skills, dict) or not skills:
        return [*errors, "skills must be a non-empty object"]

    source_ids = {path.parent.name for path in (root / "skills").glob("*/SKILL.md")}
    catalog_ids = set(skills)
    if source_ids != catalog_ids:
        errors.append(
            "catalog differs from source: "
            f"missing={sorted(source_ids - catalog_ids)} extra={sorted(catalog_ids - source_ids)}"
        )
    for skill_id, entry in sorted(skills.items()):
        if not isinstance(entry, dict):
            errors.append(f"{skill_id}: entry must be an object")
            continue
        if entry.get("source_path") != f"skills/{skill_id}":
            errors.append(f"{skill_id}: source_path must bind the Skill ID")
        categories = entry.get("categories")
        if not isinstance(categories, list) or not categories:
            errors.append(f"{skill_id}: categories must be non-empty")

    manifest_path = root / "opl-package.json"
    if package_manifest is not None:
        errors.extend(validate_package_manifest(package_manifest, skills, root=root))
    elif not manifest_path.is_file():
        errors.append("missing opl-package.json")
    else:
        errors.extend(validate_package_manifest(load(manifest_path), skills, root=root))
    return errors


def main() -> int:
    errors = validate(load())
    print(json.dumps({"ok": not errors, "errors": errors}, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
