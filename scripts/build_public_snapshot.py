#!/usr/bin/env python3
"""Rebuild the reviewed public snapshot without importing private research inputs."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile

from observatory import ROOT, build


def validate_output_path(destination):
    """Reject protected trees, including symlinks and nested destinations."""
    destination = Path(destination).resolve()
    root = ROOT.resolve()
    protected = tuple((root / name).resolve() for name in ("dist", "data", "web", ".git", "scripts", "schema", "tests", "design-system", "docs", "release-assets", ".github"))
    if destination == root or any(destination == path or path in destination.parents for path in protected):
        raise SystemExit("Choose a separate output directory; source and reviewed release trees are protected.")
    return destination


def verify(destination, dist=ROOT / "dist"):
    manifest = (dist / "manifest.json").read_bytes()
    if (destination / "manifest.json").read_bytes() != manifest:
        raise SystemExit("Rebuilt manifest differs from the checked-in public release.")
    expected = json.loads(manifest)
    for name, digest in expected["sha256"].items():
        if hashlib.sha256((destination / name).read_bytes()).hexdigest() != digest:
            raise SystemExit("Rebuilt public payload differs: " + name)
    deployed = {path.relative_to(dist).as_posix(): path for path in dist.rglob("*") if path.is_file()}
    for name, digest in expected["sha256"].items():
        if name in deployed and hashlib.sha256(deployed[name].read_bytes()).hexdigest() != digest:
            raise SystemExit("Deployed file differs from the manifest: " + name)
    extra = sorted(set(deployed) - set(expected["sha256"]) - {"manifest.json"})
    missing = sorted(set(expected["sha256"]) - set(deployed))
    if extra or missing:
        raise SystemExit("Deployed files differ from the manifest.\nExtra: " + (", ".join(extra) or "none") +
                         "\nMissing: " + (", ".join(missing) or "none"))
    print(json.dumps({"status": "passed", "payloads": len(expected["sha256"]), "deployed_files": len(deployed),
                      "dataset_version": expected["dataset_version"]}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "build/public-snapshot")
    parser.add_argument("--verify", action="store_true",
                        help="Build in a temporary directory, compare manifest bytes with dist/manifest.json, "
                             "then check every file in dist/ against that manifest.")
    args = parser.parse_args()
    data = json.loads((ROOT / "data/canonical.json").read_text())
    if args.verify:
        with tempfile.TemporaryDirectory(prefix="sciencetostartup-public-") as temporary:
            destination = Path(temporary).resolve(strict=True)
            build(data, destination)
            verify(destination)
    else:
        destination = validate_output_path(args.output)
        if destination.exists() and any(destination.iterdir()):
            raise SystemExit("Output directory must be empty.")
        build(data, destination)
        print(json.dumps({"status": "built", "output": str(destination)}))


if __name__ == "__main__":
    main()
