"""Try to create a clean ordinary pole by three-edge splices retaining high vertices."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import cache
from splice_templates import CATALOG, BARE, canon, seqs, hits, atoms, cut_edge, puncture
from selective_triangles import menus
from tangled_patches import code_graph


def extra_atoms():
    for code in ('GCQbeW','GCQeJo'):
        g=code_graph(code)
        cap=len(g)
        ports=[i for i,row in enumerate(g) if len(row)==2]
        for i in ports:g[i].add(cap)
        g.append(set(ports))
        yield code,g


def verify(g,kind):
    sites=[v for v,ns in enumerate(g) if len(ns)==2]
    rings=[p for v in range(len(g)) for p in seqs(g,v)]
    ordered=[]
    while len(ordered)<len(g):
        def score(v):
            residual=[len(set(p)-{v}-set(ordered)) for p in rings if v in p]
            return (len(g[v])>3,*[residual.count(j) for j in range(len(g))])
        ordered.append(max(set(range(len(g)))-set(ordered),key=score))
    ends=[[] for _ in ordered]
    slots=[sorted(row)+([-1] if len(row)==2 else []) for row in g]
    def encode(p,ring):
        ans=[]
        for i,v in enumerate(p):
            last=p[i-1] if i>0 or ring else -1
            nxt=p[(i+1)%len(p)] if i+1<len(p) or ring else -1
            turn=3-slots[v].index(last)-slots[v].index(nxt) if len(slots[v])==3 else 0
            ans.append((v,turn))
        return ans
    for p in rings:ends[max(ordered.index(v) for v in p)].append(encode(p,True))
    ext=[[encode(p,False) for p in seqs(g,*pair)] for pair in combinations(sites,2)]
    keys=list(PALETTE)
    selected=[None]*len(g)
    out=Counter()
    def bounds(p,shift):
        return (sum(selected[v][1][t][0] for v,t in p)+len(p)+shift,
                sum(selected[v][1][t][-1] for v,t in p)+len(p)+shift)
    def run(i):
        if i==len(ordered):
            key=[]
            for routes in ext:
                vals=set()
                for r in routes:
                    a,b=bounds(r,-1)
                    vals.update(range(a,b+1))
                key.append(vals)
            n=sum(PALETTE[o] for o,_ in selected)
            out[n,canon(key)]+=1
            return
        v=ordered[i]
        for key in keys if len(g[v])<=3 else [BARE]:
            for label in LABEL[key]:
                selected[v]=(key,label)
                if not any(hits(*bounds(p,0)) for p in ends[i]):run(i+1)
    run(0)
    bad=[(n,key) for n,key in out if PALETTE.get(key)!=n]
    if bad:
        print('NEW',kind,bad,flush=True)
    return out


PALETTE=dict(CATALOG)
for _,model in extra_atoms():
    core=puncture(model,len(model)-1)
    PALETTE[canon(menus(core))]=len(core)
LABEL={key:tuple(set(permutations(key))) for key in PALETTE}


if __name__=='__main__':
    # Use the vertex/edge orbits from the cubic check for the symmetric
    # atoms, and every actual cubic mark for the two high-degree atoms.
    for name,g in (*tuple(atoms()),*tuple(extra_atoms())):
        if max(map(len,g))==3:
            roots=[0]
            edges=[(0,min(g[0]))]+([(0,4)] if name=='Wagner' else [])
        else:
            roots=[v for v in range(len(g)) if len(g[v])==3]
            edges=[(u,v) for u in roots for v in g[u] if v in roots and u<v]
        obs=Counter()
        for v in roots:
            for (n,key),m in verify(puncture(g,v),(name,'vertex',v)).items():
                assert PALETTE.get(key)==n,(name,v,n,key)
                obs[n]+=m
        for u,v in edges:
            assert not verify(cut_edge(g,u,v),(name,'edge',u,v))
        print(name,'vertex marks',len(roots),'clean assignments by order',dict(obs),
              'edge marks excluded',len(edges),flush=True)
