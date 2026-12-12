"""Build agent-specific download packages from the checked-in skill."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "creative-poster-director"
AGENTS = {"codex": ("Codex", ".agents"), "claude-code": ("Claude Code", ".claude")}


def build(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    files = [SKILL / "SKILL.md", SKILL / "LICENSE", *sorted((SKILL / "references").glob("*.md"))]
    for agent, (label, folder) in AGENTS.items():
        name = f"{SKILL.name}-{agent}"
        launcher = (
            "@echo off\n"
            f"echo Installing Creative Poster Director for {label} via GitHub CLI...\n"
            f"gh skill install ckyong826/{SKILL.name} {SKILL.name} --agent {agent} --scope user\n"
            'set "result=%errorlevel%"\n'
            'if not "%result%"=="0" echo Check GitHub CLI, sign-in, repository access and existing installs.\n'
            "pause\n"
            "exit /b %result%\n"
        )
        (output / f"{name}.cmd").write_bytes(launcher.replace("\n", "\r\n").encode("ascii"))
        with ZipFile(output / f"{name}.zip", "w", compression=ZIP_DEFLATED) as package:
            for source in files:
                package.write(source, f"{name}/{source.relative_to(SKILL.parent).as_posix()}")
            for suffix in ("cmd", "command"):
                template = (ROOT / "installers" / f"install.{suffix}.in").read_text(encoding="utf-8")
                script = template.replace("@AGENT_DIR@", folder).replace("@AGENT_NAME@", label)
                if suffix == "cmd":
                    script = script.replace("\n", "\r\n")
                entry = ZipInfo(f"{name}/Install for {label}.{suffix}")
                entry.create_system = 3
                entry.external_attr = 0o100755 << 16
                package.writestr(entry, script, compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python installers/package.py OUTPUT_DIRECTORY")
    build(Path(sys.argv[1]))
