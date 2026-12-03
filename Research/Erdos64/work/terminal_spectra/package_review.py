"""Create and reread the incremental review archive without touching its predecessors."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json
import shutil

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
OUT=ROOT/'outputs'
TARGET=OUT/'Erdos64_Terminal_Spectra_Review.zip'


def main():
    paths=[p for p in HERE.iterdir() if p.is_file() and
           p.suffix in {'.md','.json','.py','.c','.lean','.log'}]
    deps=['work/mathlib4/lean-toolchain','work/constructions/NilpotentBarbell.lean',
          'work/parity/NilpotentNetworks.txt','work/physical_dichotomy/completion_results.json',
          'work/physical_dichotomy/blocks.py','work/physical_dichotomy/review/verify_completion.py',
          'work/physical_followon/bridge_caps.py','work/physical_followon/ThreePoleOrientationAudit.md',
          'work/structural/2026-11-28_independent_expansion.md',
          'work/structural/2026-11-29_three_bipartizing_edges.md',
          'work/parity/BipartitePolynomialDescent.txt','work/reviewer/independent_expansion_audit.md']
    paths.extend(ROOT/p for p in deps)
    paths.extend(ROOT/'work'/'reviewer'/f'cub{n:02d}.g6' for n in range(4,17,2))
    blobs={p.relative_to(ROOT).as_posix():p.read_bytes() for p in paths}
    for name in ('RESEARCH_HANDOFF.md','REPLAY.md'):
        blobs[name]=(HERE/name).read_bytes()
    manifest={k:dict(bytes=len(b),sha256=sha256(b).hexdigest()) for k,b in sorted(blobs.items())}
    blobs['MANIFEST.json']=(json.dumps(manifest,indent=1)+'\n').encode()
    tmp=TARGET.with_suffix('.partial')
    with ZipFile(tmp,'w',compression=ZIP_DEFLATED,compresslevel=9) as z:
        for name,buf in sorted(blobs.items()):
            z.writestr(name,buf)
    with ZipFile(tmp) as z:
        assert z.testzip() is None and set(z.namelist())==set(blobs)
        assert all(sha256(z.read(k)).hexdigest()==v['sha256'] and len(z.read(k))==v['bytes']
                   for k,v in manifest.items())
    tmp.replace(TARGET)
    shutil.copyfile(HERE/'RESEARCH_HANDOFF.md',OUT/'Erdos64_Terminal_Spectra_Handoff.md')
    shutil.copyfile(HERE/'PuncturedNilpotentAudit.md',OUT/'Erdos64_Punctured_Heawood.md')
    shutil.copyfile(HERE/'SixPortPathAudit.md',OUT/'Erdos64_Six_Port_Descent.md')
    shutil.copyfile(HERE/'ThetaFactorAudit.md',OUT/'Erdos64_Theta_Factor.md')
    shutil.copyfile(HERE/'UniversalCubicExtension.md',OUT/'Erdos64_Rooted_Cubic_Extension.md')
    shutil.copyfile(HERE/'rooted_cubic_6730.json',OUT/'Erdos64_Rooted_6730.json')
    shutil.copyfile(HERE/'GeneralChainCompletion.md',OUT/'Erdos64_All_Optima_Completion.md')
    shutil.copyfile(HERE/'ForcedRootChainAudit.md',OUT/'Erdos64_Forced_Root.md')
    shutil.copyfile(HERE/'AbsoluteChainIsolation.md',OUT/'Erdos64_Physical_Cycle_Isolation.md')
    print(TARGET.name,TARGET.stat().st_size,sha256(TARGET.read_bytes()).hexdigest(),
          len(blobs),'entries, CRC and all hashes passed')


if __name__=='__main__':
    main()
