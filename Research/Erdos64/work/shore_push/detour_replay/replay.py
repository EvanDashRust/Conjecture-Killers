"""Replay the published project in a disposable directory with Elan and Git on PATH."""

import argparse
import hashlib
import io
from pathlib import Path
import re
import subprocess
import urllib.request
from zipfile import ZipFile


PACKAGE_SHA = "f420d0b1179ea5431b379d1bef93e8cf2627f0d48571b4d2db7283d7c7025d27"
PACKAGE_URL = f"https://files.isitsolved.com/files/{PACKAGE_SHA}/erdos64-two-terminal-detours.zip"
FORMAL_REV = "9097e2f90e66d2f6244209cb1c07f7120d17ec53"
FORMAL_URL = (
    "https://raw.githubusercontent.com/google-deepmind/formal-conjectures/"
    f"{FORMAL_REV}/FormalConjectures/ErdosProblems/64.lean"
)
FORMAL_SHA = "b2be1313a3485d8b807f5f0fa5917465290022a82d40bec4915d15b9cb118018"
STANDARD = {"propext", "Classical.choice", "Quot.sound"}


def download(url, expected_sha):
    with urllib.request.urlopen(url, timeout=120) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != expected_sha:
        raise ValueError(f"Digest mismatch for {url}")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="a new directory or a previous replay")
    args = parser.parse_args()
    project = args.project.resolve()
    project.mkdir(parents=True, exist_ok=True)
    adapter = Path(__file__).with_name("CompareTarget.lean").resolve()
    official = download(FORMAL_URL, FORMAL_SHA).decode("utf-8")
    upstream_type = official.split("theorem erdos_64 :", 1)[1].split(" := by", 1)[0].strip()
    adapter_type = adapter.read_text(encoding="utf-8").split("def DeskTarget : Prop :=", 1)[1]
    if adapter_type.split("theorem target_eq", 1)[0].strip() != upstream_type:
        raise ValueError("Adapter type differs from the pinned upstream theorem type")
    print(f"Upstream type matches exactly. Formal Conjectures file SHA-256 {FORMAL_SHA}", flush=True)
    mathlib_imports = set()
    with ZipFile(io.BytesIO(download(PACKAGE_URL, PACKAGE_SHA))) as archive:
        for name in archive.namelist():
            if name.endswith("/") or ("/" in name):
                continue
            if Path(name).suffix not in {".lean", ".json", ".toml"} and name != "lean-toolchain":
                continue
            data = archive.read(name)
            path = project / name
            if path.exists() and path.read_bytes() != data:
                raise ValueError(f"Existing source or manifest differs: {path}")
            if not path.exists():
                path.write_bytes(data)
            if name.endswith(".lean"):
                mathlib_imports.update(re.findall(r"^import (Mathlib\.\S+)", data.decode(), re.M))
    print(f"Verified project ZIP SHA-256 {PACKAGE_SHA}", flush=True)
    for command in (
        ["lean", "--version"],
        ["lake", "exe", "cache", "get", *sorted(mathlib_imports)],
        ["lake", "build", "Detour", "CutConsequences", "RingObstruction", "TwoCopy"],
    ):
        subprocess.run(command, cwd=project, check=True)
    for source in (project / "audit-declarations.lean", adapter):
        result = subprocess.run(
            ["lake", "env", "lean", str(source)], cwd=project, capture_output=True, check=True
        )
        output = result.stdout.decode("utf-8").replace("\r\n", "\n")
        print(output, end="", flush=True)
        audited = re.findall(r"'([^']+)' depends on axioms: \[([^\]]+)\]", output, re.S)
        expected = 3 if source == adapter else 15
        if len(audited) != expected or any(
            {a.strip() for a in axioms.split(",")} != STANDARD for _, axioms in audited
        ):
            raise ValueError(f"Unexpected transitive axiom report for {source.name}")


if __name__ == "__main__":
    main()
