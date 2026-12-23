"""Recombine a matching iOS application kit and public components. Produces unsigned output."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent


def unpack(archive, digest, dest):
    if hashlib.sha256(archive.read_bytes()).hexdigest() != digest:
        sys.exit(f"{archive.name} does not match this release")
    with ZipFile(archive) as bundle:
        names = bundle.namelist()
        if len(names) != len(set(names)):
            sys.exit("Duplicate filenames")
        for name in names:
            entry = PurePosixPath(name)
            if (".." in entry.parts or entry.is_absolute() or str(entry) != name
                    or "\\" in name or (dest / name).exists()):
                sys.exit("Invalid file path")
            bundle.extract(name, dest)
            if entry.parts[0] == "Frameworks" and entry.parent.stem == entry.name:
                (dest / name).chmod(0o755)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("application", type=Path)
    parser.add_argument("components", type=Path)
    parser.add_argument("--lib", type=Path, help="Path to your replacement libeasytier_ffi.a")
    parser.add_argument("--out", type=Path, default=Path("result"))
    args = parser.parse_args()
    out = args.out.resolve()
    if out.exists():
        sys.exit("Choose a new output folder")
    meta = json.loads((ROOT / "release.json").read_text())
    private, public = out / "application", out / "components"
    unpack(args.application, meta["application"], private)
    unpack(args.components, meta["components"], public)
    if (private / "BUILD").read_text().strip() != meta["tag"]:
        sys.exit("Mismatched build")
    print("Verified", meta["tag"], flush=True)
    if not args.lib:
        print("Extracted source in", public / "source")
        return
    lib = args.lib.resolve(strict=True)
    minimum = ["bash", str(ROOT / "scripts/check-ios-minimum.sh")]
    subprocess.run(minimum + [str(lib), "2"], check=True)
    app = out / "GAC.app"
    shutil.copytree(private / "resources", app)
    shutil.copytree(public / "Frameworks", app / "Frameworks")
    for path in (public / "lib").glob("*.a"):
        if (private / "lib" / path.name).exists():
            sys.exit("Unexpected library collision")
        shutil.copyfile(path, private / "lib" / path.name)
    sdk = subprocess.check_output(["xcrun", "--sdk", "iphoneos", "--show-sdk-path"], text=True).strip()
    flags = json.loads((ROOT / "scripts/link-args.json").read_text())
    flags = [str(lib) if arg == "__LIB__" else arg.replace("__SDK__", sdk).replace(
        "-FResources.app/Frameworks", "-F" + str(app / "Frameworks")) for arg in flags]
    exe = str(app / "GAC")
    subprocess.run(["xcrun", "--sdk", "iphoneos", "clang", *flags, "-o", exe], cwd=private, check=True)
    subprocess.run(minimum + [exe, "2"], check=True)
    print("Unsigned application:", app)


if __name__ == "__main__":
    main()
