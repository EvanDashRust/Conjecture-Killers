"""Build and verify the additive physical-cycle review bundle from the live workspace."""
from hashlib import sha256
import json
from pathlib import Path
from shutil import copyfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[1]
OUT = ROOT / "outputs"
ALLOWED = {".py",".lean",".md",".json",".log",".c"}


def main():
    files = {}
    def include(p):
        assert p.is_file(), p
        files[p.relative_to(ROOT).as_posix()] = p.read_bytes()
    for path in STAGE.rglob("*"):
        if path.is_file() and (path.suffix in ALLOWED or path.name=="lean-toolchain"):
            include(path)
    inputs = ["work/descent_stage2/"+n for n in (
        "CHECKPOINT.md","PROOFS.md","crossing_kernel.py","weighted_series.py","verify_realization.py",
        "cross_audit/Review.md","weighted_g78.json","crossing_kernel.json")]
    inputs += ["work/constructions/"+n for n in (
        "VoltageBarbell.lean","NilpotentBarbell.lean","voltage_barbell.md")]
    inputs += ["work/reviewer/"+n for n in ("nilpotent_dumbbells.md","three_poles_7.g6","three_poles_15.g6")]
    inputs += [f"work/reviewer/cub{size:02d}.g6" for size in range(4,17,2)]
    for name in inputs:
        include(ROOT/name)
    files["README.md"]=(
        "# Erdős problem 64 · Physical-cycle research checkpoint\n\n"
        "Start with [the exact-exponent theorem](work/physical_dichotomy/ExactCutHorizon.md), "
        "[the research handoff](work/physical_dichotomy/HANDOFF.md) and "
        "[the reproduction guide](work/physical_dichotomy/REPLAY.md). "
        "The [two-path proof](work/physical_dichotomy/LinkageExchange.md) and "
        "[independent reviews](work/physical_dichotomy/review/) accompany the data. "
        "This supplement preserves the prior archive and records new work on physical cycles "
        "in a specified maximum cut. The original conjecture is unresolved.\n\n"
        "MANIFEST.json lists the exact SHA-256 and byte count of each other ZIP entry.\n"
    ).encode()
    manifest = {name:dict(bytes=len(data),sha256=sha256(data).hexdigest())
                for name,data in sorted(files.items())}
    files["MANIFEST.json"]=(json.dumps(manifest,indent=1,sort_keys=True)+"\n").encode()
    OUT.mkdir(exist_ok=True)
    arc=OUT/"Erdos64_Physical_Cycle_Review.zip"
    with ZipFile(arc,"w") as z:
        for name,data in sorted(files.items()):
            entry=ZipInfo(name,(2026,11,29,0,0,0))
            entry.external_attr=0o100644 << 16
            entry.create_system=3
            z.writestr(entry,data,compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(arc) as z:
        assert z.testzip() is None
        ans=json.loads(z.read("MANIFEST.json"))
        assert set(z.namelist())==set(ans)|{"MANIFEST.json"} and len(z.namelist())==len(ans)+1
        for name,rec in ans.items():
            blob=z.read(name)
            assert len(blob)==rec["bytes"] and sha256(blob).hexdigest()==rec["sha256"],name
    standalone=(STAGE/"HANDOFF.md").read_text(encoding="utf-8")
    for old,new in {"ExactCutHorizon.md":"Erdos64_Exact_Cut_Horizon.md",
                    "PhysicalObstructions.md":"Erdos64_Physical_Obstructions.md",
                    "BranchCompression.md":"Erdos64_Physical_Cycle_Review.zip",
                    "review/PatchExtension.md":"Erdos64_Physical_Cycle_Review.zip",
                    "review/IndexConnector.md":"Erdos64_Physical_Cycle_Review.zip",
                    "REPLAY.md":"Erdos64_Physical_Cycle_Review.zip"}.items():
        standalone=standalone.replace("]("+old+")","]("+new+")")
    (OUT/"Erdos64_Physical_Cycle_Handoff.md").write_text(standalone,encoding="utf-8")
    copyfile(STAGE/"LinkageExchange.md",OUT/"Erdos64_Linkage_Exchange.md")
    obstructions=(STAGE/"PhysicalObstructions.md").read_text(encoding="utf-8")
    (OUT/"Erdos64_Physical_Obstructions.md").write_text(
        obstructions.replace("](ExactCutHorizon.md)","](Erdos64_Exact_Cut_Horizon.md)"),encoding="utf-8")
    copyfile(STAGE/"ExactCutHorizon.md",OUT/"Erdos64_Exact_Cut_Horizon.md")
    copyfile(STAGE/"pinned_replay/FourStepRoutes.lean",OUT/"Erdos64_FourStepRoutes.lean")
    print(arc.name,arc.stat().st_size,"bytes;",len(manifest),"manifested files plus manifest;",
          sha256(arc.read_bytes()).hexdigest())


if __name__=="__main__":
    main()
