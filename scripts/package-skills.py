"""Build deterministic, single-folder skill archives for Claude."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def package(source: Path, output: Path) -> None:
    files = sorted(source.rglob("*.md"))
    if source / "SKILL.md" not in files:
        raise ValueError(f"Missing SKILL.md in {source}")
    target = output / f"{source.name}.zip"
    with ZipFile(target, "w", compression=ZIP_DEFLATED) as archive:
        for path in files:
            member = ZipInfo(path.relative_to(source.parent).as_posix())
            member.external_attr = 0o100644 << 16
            archive.writestr(member, path.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(target) as archive:
        for path in files:
            if archive.read(path.relative_to(source.parent).as_posix()) != path.read_bytes():
                raise ValueError(f"Invalid archive member for {path}")
    print(target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    root = Path(__file__).resolve().parents[1]
    for skill in ["skills/prior-art", "agent/skills/nventor-agent"]:
        package(root / skill, output)
