"""Install locally into a throwaway project; no global installation."""

import os
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
source = root / "skills/invent/SKILL.md"
if (
    sorted(root.rglob("SKILL.md")) != [source]
    or list(source.parent.iterdir()) != [source]
    or source.is_symlink()
):
    raise SystemExit("Expected only skills/invent/SKILL.md")
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(
        [
            "npx",
            "-y",
            "skills@1.13.0",
            "add",
            str(root),
            "--skill",
            "invent",
            "-a",
            "codex",
            "-y",
        ],
        check=True,
        cwd=tmp,
        env=dict(os.environ, DISABLE_TELEMETRY="1", DO_NOT_TRACK="1"),
    )
    dest = Path(tmp) / ".agents/skills/invent"
    if (
        dest.resolve() != dest
        or list(dest.iterdir()) != [dest / "SKILL.md"]
        or (dest / "SKILL.md").is_symlink()
    ):
        raise SystemExit("Unexpected installed payload")
    if (dest / "SKILL.md").read_bytes() != source.read_bytes():
        raise SystemExit("Installed skill changed")
    print("OK: installed only invent/SKILL.md, byte-identical")
