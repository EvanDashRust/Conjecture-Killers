"""Archive research inputs and evidence with a content manifest and replay check."""
import hashlib
import io
import os
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[2]
outputs = root / "outputs"
archive = outputs / "Erdos64_Research_Checkpoint.zip"
working_archive = root / "work" / "checkpoint_meta" / "research_checkpoint.partial"
excluded_dirs = {
    ".git", ".lake", "__pycache__", "node_modules", ".venv",
    "deps", "lp_deps", "rotation_deps", "ucrt64", "mathlib4", "checkpoint_meta",
    ".oma", ".ssh",
}
excluded_suffixes = {
    ".olean", ".ilean", ".pyc", ".dll", ".exe", ".obj", ".lib", ".deb", ".zst",
    ".pem", ".pfx", ".key", ".env",
}
package_junk = {".BUILDINFO", ".MTREE", ".PKGINFO"}
root_docs = {"RESEARCH_HANDOFF.md", "REPRODUCE.md", "VERIFICATION.md"}
token_patterns = (
    rb"-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----",
    rb"\bgh[pousr]_[A-Za-z0-9]{30,}\b",
    rb"\bgithub_pat_[A-Za-z0-9_]{30,}\b",
    rb"\bAIza[A-Za-z0-9_-]{35}\b",
    rb"\bAKIA[0-9A-Z]{16}\b",
    rb"\b(?:sk-(?:proj-)?|xox[baprs]-)[A-Za-z0-9_-]{28,}\b",
)
secrets = re.compile(b"|".join(token_patterns))
scan_extensions = {
    ".py", ".lean", ".md", ".txt", ".json", ".jsonl", ".log", ".c",
    ".cpp", ".js", ".sh", ".html", ".toml", ".yaml", ".yml", ".tex",
}
excluded = []
files = {}
def inventory(base):
    for source_dir, folders, names in os.walk(base):
        source_dir = Path(source_dir)
        for name in sorted(folders):
            if name in excluded_dirs:
                if name != "checkpoint_meta":
                    excluded.append((source_dir.joinpath(name).relative_to(root).as_posix()+"/", "dependency, VCS or cache directory"))
        folders[:] = sorted(name for name in folders if name not in excluded_dirs)
        for name in sorted(names):
            path = source_dir / name
            key = path.relative_to(root).as_posix()
            if path == archive:
                continue
            if path.is_symlink() or path.suffix.lower() in excluded_suffixes or name in package_junk:
                excluded.append((key, "generated binary, downloaded tool package or private file type"))
            else:
                files[key] = path
    return
inventory(root / "work")
inventory(outputs)
for name in root_docs:
    files[name] = outputs / name
    files.pop(f"outputs/{name}")
meta = root / "work" / "checkpoint_meta"
for item in meta.rglob("*"):
    if item.is_file() and item != working_archive:
        files["metadata/"+item.relative_to(meta).as_posix()] = item

def check_secrets(data, key, depth=0):
    ext = Path(key).suffix.lower()
    if ext in scan_extensions:
        blob = data.replace(b"\x00", b"") if data[:2] in (b"\xff\xfe", b"\xfe\xff") else data
        if secrets.search(blob):
            raise ValueError(f"Review possible credential-like text in {key}")
    if ext == ".zip" and depth < 2:
        with ZipFile(io.BytesIO(data)) as inner:
            broken = inner.testzip()
            if broken:
                raise ValueError(f"Damaged preexisting package {key}/{broken}")
            for row in inner.infolist():
                filename = Path(row.filename)
                if filename.suffix.lower() in scan_extensions | {".zip"}:
                    check_secrets(inner.read(row), f"{key}/{row.filename}", depth+1)
                elif filename.suffix.lower() in {".pem", ".key", ".pfx", ".env"}:
                    raise ValueError(f"Review private file type in existing package {key}/{row.filename}")

exclude_report = "path\treason\n" + "".join(f"{key}\t{why}\n" for key, why in sorted(excluded))
expected = {}
with ZipFile(working_archive, "w", ZIP_DEFLATED, compresslevel=6, allowZip64=True) as pack:
    for key, source in sorted(files.items()):
        data = source.read_bytes()
        check_secrets(data, key)
        pack.writestr(key, data)
        expected[key] = (len(data), hashlib.sha256(data).hexdigest())
    payload = exclude_report.encode()
    pack.writestr("metadata/EXCLUDED_FILES.tsv", payload)
    expected["metadata/EXCLUDED_FILES.tsv"] = (len(payload), hashlib.sha256(payload).hexdigest())
    manifest = "sha256\tbytes\tpath\n" + "".join(
        f"{digest}\t{size}\t{key}\n" for key, (size, digest) in sorted(expected.items())
    )
    pack.writestr("FILE_MANIFEST.tsv", manifest.encode())

essential = {
    "RESEARCH_HANDOFF.md", "REPRODUCE.md", "VERIFICATION.md", "FILE_MANIFEST.tsv",
    "metadata/REPOSITORY_STATE.txt", "metadata/mathlib-pin/lake-manifest.json",
    "outputs/BipartiteDescent.lean", "outputs/Bipartite81.zip", "outputs/ClassTwoLocalLean.zip",
    "outputs/FiniteCycleBounds.zip", "outputs/PolygonLifts.lean", "outputs/HeptagonCycles.lean",
    "work/constructions/MixedB7Nilpotent.txt", "work/constructions/NilpotentBarbell.lean",
    "work/parity/FeedbackVertexSets.txt", "work/parity/OneApexTransfer.txt",
    "work/parity/exoo_g78_correct.g6", "work/parity/g450_fixed.g6",
    "work/parity/nilpotent_A7_dyadic.json", "work/parity/nilpotent_B7_dyadic.json",
    "work/parity/nilpotent_H15_dyadic.json", "work/reviewer/balanced_root_census.c",
    "work/reviewer/balanced_root_25_e6.log", "work/reviewer/trim_parity.py",
    "work/structural/2026-11-29_three_bipartizing_edges.md",
    "work/structural/2026-11-29_overlap_junctions.md",
}
with ZipFile(working_archive) as pack:
    listing = pack.namelist()
    if len(listing) != len(set(listing)) or set(listing) != {*expected, "FILE_MANIFEST.tsv"}:
        raise ValueError("Archive inventory differs from expected inventory")
    if not essential.issubset(listing):
        raise ValueError(f"Missing essential files: {sorted(essential.difference(listing))}")
    if pack.read("FILE_MANIFEST.tsv").decode() != manifest:
        raise ValueError("Manifest differs after readback")
    for key, (size, digest) in expected.items():
        raw = pack.read(key)
        if len(raw) != size or hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(f"Failed archive readback: {key}")
working_archive.replace(archive)
with archive.open("rb") as stream:
    digest = hashlib.file_digest(stream, "sha256").hexdigest()
print(f"Verified {len(expected)+1} files, {len(essential)} essential entries, and every member hash.")
print(f"{archive.name}: {archive.stat().st_size:,} bytes")
print(f"SHA-256 {digest}")
