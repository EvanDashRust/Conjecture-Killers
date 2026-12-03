"""Replay all 18 named cubic girth-nine cages at subdivision lengths 4 and 8."""
from itertools import combinations
from pathlib import Path
from subprocess import run
import argparse
import json
import sys
from parity_search import graph6

root=Path(__file__).resolve().parent

def to_graph6(adj):
    n=len(adj)
    assert n<63
    stream=[int(adj[i]>>j&1) for i in range(n) for j in range(i)]
    stream += [0]*(-len(stream)%6)
    return chr(63+n)+''.join(chr(63+sum(b<<(5-j) for j,b in enumerate(stream[i:i+6])))
                              for i in range(0,len(stream),6))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--cadical',required=True)
    args=p.parse_args()
    out=root/'cage_checks'
    out.mkdir(exist_ok=True)
    summary=[]
    for cage in sorted((root.parent/'reviewer').glob('cage*.dr')):
        rows=cage.read_text().strip().rstrip('.').splitlines()[1:]
        adj=[sum(1<<int(j) for j in row.rstrip(';').split(',')) for row in rows]
        g6=out/(cage.stem+'.g6')
        g6.write_text(to_graph6(adj)+'\n')
        assert graph6(g6.read_text())==adj
        for t in (4,8):
            stem=out/(cage.stem+'_l'+str(t))
            run([sys.executable,str(root/'uniform_core.py'),str(g6),str(t),'--prefix',str(stem),
                 '--seconds','10','--cadical',args.cadical],check=True,stdout=-1)
            r=json.loads(stem.with_suffix('.json').read_text())
            summary.append((cage.name,t,r['result'],len(r.get('branch',[]))))
    (out/'summary.json').write_text(json.dumps(summary,indent=2))
    print(summary)
