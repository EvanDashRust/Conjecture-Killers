"""Create and verify the December 2 workspace ZIP. Run from any directory."""

import argparse
import collections
import csv
import hashlib
import io
import json
import os
import re
import subprocess
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
NAME = "Erdos64_Research_Handoff_2026-12-02_2240UTC.zip"
OUTPUT = ROOT / "outputs" / NAME
STAGE = ROOT.parent / (NAME + ".building")
MANIFEST = "FILE_MANIFEST.tsv"
META = "handoff-2026-12-02/"
COMPRESSED = {".zip",".001",".002",".gz",".xz",".7z",".whl",".png",".jpg",".pack"}
CHUNK = 2**20


def selected():
    companion=ROOT/"work/reviewer/ducoffe_companion"
    tracked_bytecode=set(subprocess.check_output(
        ["git","-C",str(companion),"ls-files","--","src/__pycache__/*"],text=True).splitlines())
    tracked_bytecode={"work/reviewer/ducoffe_companion/"+path for path in tracked_bytecode}
    for folder, dirs, names in os.walk(ROOT):
        folder = Path(folder)
        dirs.sort()
        for name in dirs.copy():
            child = folder / name
            parts = child.relative_to(ROOT).parts
            if child.relative_to(ROOT).as_posix()=="work/reviewer/ducoffe_companion/src/__pycache__":
                continue
            if (name in {"__pycache__", ".pytest_cache", ".mypy_cache"}
                or parts[-2:] in {(".lake","build"),(".lake","config"),
                                   (".git","hooks"),(".git","logs")}):
                dirs.remove(name)
        if not dirs and not names:
            yield folder,folder.relative_to(ROOT).as_posix()+"/"
        for name in sorted(names):
            file = folder / name
            rel = file.relative_to(ROOT).as_posix()
            if file == OUTPUT or rel in {MANIFEST}:
                continue
            if rel == "outputs/Erdos64_Research_Handoff_2026-12-02.zip":
                continue
            if (name.endswith((".pyc",".pyo")) and rel not in tracked_bytecode) or name in {".DS_Store","Thumbs.db"}:
                continue
            if name in {".env","auth.json","credentials.json","id_rsa","id_ed25519"}:
                raise ValueError(f"Private file requires review: {rel}")
            if name.endswith((".pfx",".p12")):
                raise ValueError(f"Private certificate requires review: {rel}")
            if file.is_symlink():
                raise ValueError(f"Symlink requires review: {rel}")
            yield file,rel


def hashfile(file):
    with open(file,"rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def git_config(file):
    # Keep upstream locations and checkout settings, without host identity or authentication.
    repo=file.parent.parent
    config=subprocess.check_output(["git","-C",str(repo),"config","--local","--list"],text=True)
    safe = [("[core]", "")]
    for line in config.splitlines():
        key, _, value = line.partition("=")
        if key in {"core.repositoryformatversion","core.filemode","core.bare","core.logallrefupdates",
                   "core.symlinks","core.ignorecase","core.autocrlf"} and re.fullmatch(r"[a-z0-9]+",value):
            safe.append((f"\t{key.split('.')[1]} = {value}",""))
    remote=subprocess.check_output(["git","-C",str(repo),"remote","get-url","origin"],text=True).strip()
    match = re.fullmatch(r"https://github\.com/([\w.\-]+/[\w.\-]+)/?",remote,re.I)
    if not match:
        raise ValueError(f"Public upstream not recognized for {repo}")
    safe += [('[remote "origin"]',""),(f"\turl = https://github.com/{match[1]}",""),
             ("\tfetch = +refs/heads/*:refs/remotes/origin/*","")]
    for line in config.splitlines():
        key, _, value = line.partition("=")
        branch = re.fullmatch(r"branch\.([\w./-]+)\.(remote|merge)",key)
        if branch and re.fullmatch(r"(?:origin|refs/heads/[\w./-]+)",value):
            safe += [(f'[branch "{branch[1]}"]',""),(f"\t{branch[2]} = {value}","")]
    return ("\n".join(row[0] for row in safe)+"\n").encode()


def create():
    if STAGE.exists() or OUTPUT.exists():
        raise FileExistsError("Choose a fresh output; will not overwrite a checkpoint")
    rows=[]
    with ZipFile(STAGE,"x",compression=ZIP_DEFLATED,compresslevel=3,allowZip64=True) as out:
        for file,rel in selected():
            if rel.endswith("/"):
                out.write(file,rel)
                rows.append((rel,0,hashlib.sha256(b"").hexdigest()))
                continue
            info=ZipInfo.from_file(file,rel,strict_timestamps=False)
            info.compress_type=ZIP_STORED if file.suffix.lower() in COMPRESSED else ZIP_DEFLATED
            info.compress_level=3
            data=hashlib.sha256()
            length=0
            source=io.BytesIO(git_config(file)) if rel.endswith("/.git/config") else file.open("rb")
            with source, out.open(info,"w",force_zip64=info.file_size>=2**31-1) as dest:
                for block in iter(lambda:source.read(CHUNK),b""):
                    length+=len(block)
                    data.update(block)
                    dest.write(block)
            rows.append((rel,length,data.hexdigest()))
        buf=io.StringIO(newline="")
        tsv=csv.writer(buf,delimiter="\t",lineterminator="\n")
        tsv.writerow(["path","bytes","sha256"])
        tsv.writerows(sorted(rows))
        out.writestr(MANIFEST,buf.getvalue().encode("utf-8"))
    verify(STAGE)
    STAGE.rename(OUTPUT)
    print(json.dumps(dict(file=str(OUTPUT),bytes=OUTPUT.stat().st_size,sha256=hashfile(OUTPUT),
                          manifest_files=sum(not row[0].endswith("/") for row in rows),
                          empty_directories=sum(row[0].endswith("/") for row in rows)),indent=2))


def verify(file):
    with ZipFile(file) as archive:
        rows=list(csv.DictReader(io.StringIO(archive.read(MANIFEST).decode()),delimiter="\t"))
        names=archive.namelist()
        expected={r["path"] for r in rows}
        assert len(expected)==len(rows) and len(set(names))==len(names)
        assert expected|{MANIFEST}==set(names)
        essentials={"RESEARCH_HANDOFF.md",META+"CONTINUE.md",META+"PROOF_AND_EXPERIMENT_INDEX.md",
                    META+"REPOSITORIES.json",META+"VERIFICATION.md","outputs/RESEARCH_HANDOFF.md",
                    "work/shore_push/PolygonBlockWinding.lean","work/shore_push/ReflectedRingPackets.md",
                    "work/shore_push/UnequalHubRuns.md","work/shore_push/GirthFactorAndForest.md",
                    "work/shore_push/ForestPortMetric.md","work/shore_push/IsolatedPortConcentration.md",
                    "outputs/Erdos64_Research_Checkpoint.zip","outputs/Erdos64_Terminal_Spectra_Review.zip",
                    "work/brief.txt","work/join.txt","work/mathlib4/lake-manifest.json"}
        assert essentials<=expected,essentials-expected
        for row in rows:
            info=archive.getinfo(row["path"])
            assert info.file_size==int(row["bytes"]),info.filename
            with archive.open(info) as src:
                digest=hashlib.file_digest(src,"sha256").hexdigest()
            assert digest==row["sha256"],info.filename
            if row["path"]=="outputs/Erdos64_Research_Checkpoint.zip":
                assert digest=="b242719cea12e8f667873063e6427631e6efdf6c5927ce2292c245a302bec4a7"
    print(f"Verified every payload SHA-256 and ZIP CRC: {len(rows)} entries plus manifest.",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--verify",type=Path)
    args=parser.parse_args()
    verify(args.verify) if args.verify else create()
