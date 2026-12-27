"""Build, validate, and package only the public Hanami website files."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

SITE = Path(__file__).resolve().parents[1]
ROOT_FILES = ["style.css", "docs.css", "effects.css", "effects.js", "theme.js", "script.js", "docs.js", "motion.js", "robots.txt", "sitemap.xml", ".nojekyll"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=SITE / "dist", help="New or existing launch-output directory; only its site subdirectory is replaced.")
    args = parser.parse_args()
    output = args.output.resolve()
    staging = output / "site"
    if output == SITE or output in SITE.parents or staging == SITE or staging.is_relative_to(SITE / "assets") or staging.is_relative_to(SITE / "learn"):
        parser.error("Choose a separate output directory, such as website/dist.")
    subprocess.run([sys.executable, str(SITE / "tools/build_site.py")], check=True)
    subprocess.run([sys.executable, str(SITE / "tools/check_site.py")], check=True)
    sources = [*SITE.glob("*.html"), *(SITE / name for name in ROOT_FILES)]
    for folder in ["assets", "learn"]:
        sources.extend(path for path in (SITE / folder).rglob("*") if path.is_file() or path.is_symlink())
    for source in sources:
        if source.is_symlink() or not source.is_file():
            raise SystemExit(f"Not a regular public file: {source.relative_to(SITE)}")
    output.mkdir(parents=True, exist_ok=True)
    # Refuse to replace an unrelated directory on the first run.
    marker = output / "launch-manifest.json"
    if staging.exists():
        if staging.is_symlink() or not marker.is_file():
            raise SystemExit(f"Refusing to replace an unrecognized directory: {staging}")
        shutil.rmtree(staging)
    staging.mkdir()
    for source in sorted(set(sources)):
        destination = staging / source.relative_to(SITE)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    subprocess.run([sys.executable, str(SITE / "tools/check_site.py"), "--site", str(staging)], check=True)
    files = sorted(p for p in staging.rglob("*") if p.is_file())
    manifest = {
        "public_url": "https://khaiyen-salaria.github.io/Hanami/",
        "files": [{"path": str(p.relative_to(staging)), "bytes": p.stat().st_size} for p in files],
        "total_bytes": sum(p.stat().st_size for p in files),
        "deployment": "Not published by this command. See website/docs/launch.md.",
    }
    marker.write_text(json.dumps(manifest, indent=2) + "\n")
    archive = shutil.make_archive(str(output / "hanami-website"), "zip", staging)
    print(f"Launch package: {archive}\nPublic files: {len(files)} ({manifest['total_bytes']:,} bytes)\nValidated production directory: {staging}")


if __name__ == "__main__":
    main()
