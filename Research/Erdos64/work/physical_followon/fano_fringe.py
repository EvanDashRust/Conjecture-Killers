"""Whether a partial crossing connector can extend out of a surviving Fano patch."""
from pathlib import Path
import json
from heawood_matching import physical, feasible
from signed_ports import audit
HERE=Path(__file__).resolve().parent
def run():
    p=json.loads((HERE/'heawood_patch.json').read_text())['[0, 1]']
    rows=json.loads((HERE/'signed_ports.json').read_text())
    out=[]
    for r in rows:
        if r['realization'] is None:continue
        c,h=r['color'],r['heavy']
        g,colors,_=physical(p,c,h)
        ports=[v for v in range(12) if len(g[v])<3]
        caps={}
        for v in ports:
            allowed=1
            for t in (2,3):
                sol=feasible(p,c,h,exact=audit,fringes=[(v,t-1)])
                if sol is None:break
                allowed=t
            caps[v]=allowed
        out.append(dict(color=c,heavy=h,caps=caps))
        print(c,h,caps,flush=True)
    (HERE/'fano_fringe.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':run()
