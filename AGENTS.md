# Repository Instructions

- This public repository owns reusable Codex skill source. Keep credentials, hostnames, machine inventories, private remotes, and absolute local paths out of tracked files.
- Change a skill here first and validate it. Keep fleet installation routes in
  the private sovereign Instance repository (`contracts/skill-reference.json`);
  never create a fleet-owned byte projection.
- Preserve deterministic source mappings and fail closed on dirty, ahead, diverged, or incomplete skill packages.
- Run `python scripts/validate_skills.py` and the affected skill tests before committing.

