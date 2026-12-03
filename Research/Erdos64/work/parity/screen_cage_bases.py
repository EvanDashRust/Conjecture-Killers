"""Test published cubic bases with a fixed upper bound on physical order."""
import argparse,re
from pathlib import Path
from mixed_cage import solve


def graphs(p):
    n=int(p.stem.split('_')[0])
    for block in re.split(r'Graph\s+\d+\s*:',p.read_text(errors='replace'))[1:]:
        records=re.findall(r'^\s*(\d+)\s*:\s*(\d+)\s+(\d+)\s+(\d+)\s*$',block,re.M)[:n]
        assert len(records)==n
        g=[[int(y)-1 for y in r[1:]] for r in records];assert all(i in g[j] for i,r in enumerate(g) for j in r)
        yield g


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('file',type=Path);ap.add_argument('bound',type=int)
    ap.add_argument('--seconds',type=int,default=5);ap.add_argument('--first',type=int,default=0);ap.add_argument('--limit',type=int,default=1000)
    a=ap.parse_args()
    for i,q in enumerate(graphs(a.file)):
        if not a.first<=i<a.first+a.limit:continue
        print(a.file.stem,i,flush=True)
        solve(q,a.file.with_name('mix_'+a.file.stem+'_'+str(i)+'.json'),min(len(q),(a.bound-7*len(q))//8),1000*a.seconds)
