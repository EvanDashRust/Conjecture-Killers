"""Check a review ZIP's manifest, then replay its physical checks from a clean extraction."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile
from zipfile import ZipFile

CHECKS=[
    "review/verify_completion.py","review/verify_strip_eliminations.py",
    "review/verify_closures.py","review/check_small_near_cubic.py",
    "review/check_atom_pole_inputs.py","review/check_mixed_atom.py",
    "review/verify_dihedral.py","review/verify_chains.py",
    "review/verify_jump_examples.py","review/verify_adversary.py",
    "review/verify_anchor_spectra.py","review/verify_pentagon_tables.py",
    "review/verify_pentagon_junctions.py","branch_syndromes.py","tied_moves.py",
    "odd_index_test.py","exceptions.py",
]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive",type=Path)
    p.add_argument("--scratch",type=Path,default=None)
    p.add_argument("--receipt",type=Path)
    args=p.parse_args()
    with tempfile.TemporaryDirectory(prefix="verified_erdos64_",dir=args.scratch) as tmp:
        out=Path(tmp)
        with ZipFile(args.archive) as z:
            assert z.testzip() is None
            manifest=json.loads(z.read("MANIFEST.json"))
            assert set(z.namelist())==set(manifest)|{"MANIFEST.json"}
            assert len(z.namelist())==len(manifest)+1
            for name,rec in manifest.items():
                path=PurePosixPath(name)
                assert not path.is_absolute() and ".." not in path.parts and ":" not in name
                data=z.read(name)
                assert len(data)==rec["bytes"] and sha256(data).hexdigest()==rec["sha256"]
            z.extractall(out)
        notes=[]
        for name in CHECKS:
            r=subprocess.run([sys.executable,"-X","utf8",str(out/"work/physical_dichotomy"/name)],
                             cwd=out,env={**os.environ,"PYTHONUTF8":"1"},
                             capture_output=True,encoding="utf-8",timeout=300)
            if r.returncode:
                raise RuntimeError(f"{name}\n{r.stdout}\n{r.stderr}")
            notes.append({"script":name,"exit":r.returncode,"summary":r.stdout.strip().splitlines()[-1:]})
            print(f"passed {name}",flush=True)
        receipt={"archive":args.archive.name,"bytes":args.archive.stat().st_size,
                 "sha256":sha256(args.archive.read_bytes()).hexdigest(),
                 "manifested_files":len(manifest),"zip_entries":len(manifest)+1,
                 "python":sys.version.split()[0],"replays":notes}
        if args.receipt:
            args.receipt.write_text(json.dumps(receipt,indent=1)+"\n",encoding="utf-8")
        print(receipt["sha256"],"verified",len(notes),"replays",flush=True)


if __name__=="__main__":
    assert __debug__
    main()
