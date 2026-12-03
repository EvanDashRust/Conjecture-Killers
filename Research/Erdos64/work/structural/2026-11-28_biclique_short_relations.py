from pathlib import Path
from itertools import combinations
from collections import defaultdict
import runpy,json,sys,random
core=runpy.run_path(str(Path(__file__).with_name('2026-11-28_biclique_color_refine.py')))
orig=core['orig']; base=core['core']; Solver=core['Solver']

def find(i):
    sig=orig['signatures'](4)[i];rows,old=base['identities'](sig)
    # Add identities with ≤3 terms per sign. Arithmetic is in base four, so
    # a sum of three 0/1 vectors is represented without carries.
    gr=defaultdict(list);vs=[v for v,k,c in rows];ks=[k for v,k,c in rows]
    for j in range(len(rows)):
        gr[vs[j]].append(((j,),ks[j]))
        for t in range(j):
            gr[vs[j]+vs[t]].append(((t,j),ks[j]+ks[t]))
            for u in range(t):
                gr[vs[j]+vs[t]+vs[u]].append(((u,t,j),ks[j]+ks[t]+ks[u]))
    ob=dict(old)
    for entries in gr.values():
        for (a,k),(b,l) in combinations(entries,2):
            if abs(k-l) not in (2,4):continue
            h=tuple(sorted(set(a)^set(b)))
            if len(h)<5 or h in ob:continue
            ob[h]=(a,b)
    print(i,len(ob),'short identities',flush=True)
    cert=[{v:int(v in a)-int(v in b) for v in h} for h,(a,b) in ob.items()]
    prior=Path(__file__).with_name('biclique_colors')/f'{i:02}.json'
    if prior.exists():
        obj=json.loads(prior.read_text())
        inds={tuple(sorted(r*4+c for r,c in edges)):j for j,(_,_,edges) in enumerate(rows)}
        remap=[inds[tuple(sorted(a))] for a in obj['cycles']]
        cert.extend({remap[j]:w for j,w in h} for h in obj['identities'])
    # Input order affects the proof substantially. All identities remain valid.
    rng=random.Random(44+i); rng.shuffle(cert)
    # The solver core usually benefits from a redundant pool of short identities.
    dest=Path(__file__).with_name('biclique_short');dest.mkdir(exist_ok=True)
    ini=[];selectors=[]
    for j,c in enumerate(cert):
        k=len(rows)+j+1;w=[v+1 for v in c]
        ini += [[-k]+w,[-k]+[-v for v in w]];selectors.append(k)
    with Solver(name='cadical195',bootstrap_with=ini) as s:
        if s.solve(assumptions=selectors):
            print('short system satisfiable',i,flush=True);return
        core_ids=[v-len(rows)-1 for v in s.get_core()]
    ids=sorted(set(core_ids));keylist=sorted({j for x in ids for j in cert[x]})
    payload=dict(sig=sig,cycles=[[r*4+c for r,c in rows[j][2]] for j in keylist],
                 identities=[[[keylist.index(j),v] for j,v in cert[x].items()] for x in ids])
    (dest/f'{i:02}.json').write_text(json.dumps(payload,separators=(',',':')))
    print('UNSAT short',i,len(ids),flush=True)

if __name__=='__main__':
    for x in map(int,sys.argv[1:]):find(x)
