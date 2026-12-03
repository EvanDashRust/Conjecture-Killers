"""Check both parity orientations and a cycle-adapted *maximum* cut on the 96-vertex example."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import sys
from rectangle_barrier import base, expansion, trace_all
from verify_realization import solve

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'constructions'/'rotation_deps'))
from pysat.solvers import Solver


def directed_matrix(n,arcs):
    rows=[0]*n
    for u,v in arcs:rows[v]^=1<<u
    return rows


def invert(rows):
    m=len(rows);inv=solve(rows,[1<<i for i in range(m)])
    return [sum(((inv[i]>>j)&1)<<i for i in range(m)) for j in range(m)]


def adapt(n,arcs,C,clamps=()):
    pos={v:i for i,v in enumerate(C)};F=[]
    for v in range(n):
        outgoing=[j+1 if a==v else -j-1 for j,(a,b) in enumerate(arcs) if v in (a,b)]
        F.extend((outgoing,[-lit for lit in outgoing]))
        if v in pos:
            for lit in outgoing:
                u,w=arcs[abs(lit)-1];other=w if u==v else u
                is_cycle=other in pos and (pos[other]-pos[v])%len(C) in (1,len(C)-1)
                should_go_out=is_cycle==(pos[v]%2==0)
                F.append([lit if should_go_out else -lit])
    for a,b in clamps:
        for i,e in enumerate(arcs):
            if e==(a,b):F.append([i+1]);break
            if e==(b,a):F.append([-i-1]);break
        else:raise ValueError('missing forced arc')
    with Solver(name='cadical195',bootstrap_with=F) as s:
        if not s.solve():return None
        truth=set(s.get_model())
    return [e if j+1 in truth else e[::-1] for j,e in enumerate(arcs)]


def select(adj,color,ports,C,minor_bits):
    S=set()
    for i,v in enumerate(C):
        for x in ports[v]:
            if sum(color[w]==color[x] for w in ports[v])==2 or minor_bits>>i&1:S.add(x)
    sub={v:{w for w in adj[v]&S if color[w]!=color[v]} for v in S}
    for v in sorted(S):
        same=adj[v]&S
        for u in same:
            if u>v and color[u]==color[v]:
                assert len(sub[v])%2==len(sub[u])%2
                if len(sub[v])%2:sub[v].add(u);sub[u].add(v)
    active={v for v,s in sub.items() if s};assert all(len(sub[v])==2 for v in active)
    root=min(active);path=[root];old=None
    while True:
        v=path[-1];w=next(w for w in sorted(sub[v]) if w!=old)
        if w==root:break
        assert w not in path;path.append(w);old=v
    assert len(path)==len(active)==2*len(C)+minor_bits.bit_count()
    assert all(w in adj[v] for v,w in zip(path,path[1:]+path[:1]))
    return path


if __name__=='__main__':
    for level in (0,1):
        n,arcs=base(level)
        for matrix_arcs in (arcs,[e[::-1] for e in arcs]):
            inv=invert(directed_matrix(n,matrix_arcs));assert max(z.bit_count() for z in inv)<=3
            print('bad cut inverse, base size',n,'unit-support distribution',dict(Counter(z.bit_count() for z in inv)))
    n,arcs=base(0);k=0
    for mask in range(1<<len(arcs)):
        o=[e if mask>>i&1 else e[::-1] for i,e in enumerate(arcs)]
        if any(sum(a==v for a,b in o) not in (1,2) for v in range(n)):continue
        adj,c,cells,ports,index,allowed=expansion(n,o)
        trace_all(adj,c,cells);k+=1
    print('all',k,'labeled optimal orientations of expanded K4 have no even trace containing a nontriangle')
    n,arcs=base(1);C=[0,8,16,2,10,18]
    new=adapt(n,arcs,C);adj,c,cells,ports,index,allowed=expansion(n,new)
    witnesses={}
    for mask in range(1<<len(C)):
        cycle=select(adj,c,ports,C,mask);witnesses.setdefault(len(cycle),cycle)
    assert sorted(witnesses)==list(range(12,19))
    # Port names depend on arc orientation in expansion(); translate to fixed names.
    def canonical(v):return v if arcs[v//2]==new[v//2] else (v^1)
    canonical_witnesses={n:[canonical(v) for v in cyc] for n,cyc in witnesses.items()}
    original=expansion(n,arcs)[0]
    for cyc in canonical_witnesses.values():assert all(w in original[v] for v,w in zip(cyc,cyc[1:]+cyc[:1]))
    cert={'new_base_orientation':new,'base_cycle':C,'canonical_port_cycles':canonical_witnesses,
          'reoriented_exterior_edges':sum(a!=b for a,b in zip(arcs,new))}
    (HERE/'alternate_cut.json').write_text(json.dumps(cert,indent=1)+'\n')
    print('adapted maximum cut on same 96 vertices, entire physical interval',sorted(witnesses),'changed exterior arcs',cert['reoriented_exterior_edges'])
