"""Search inverse-closed cubic Cayley graphs for absence of a dyadic cycle in every routed support."""
import itertools,random,runpy,sys
from pathlib import Path
from collections import Counter

here=Path(__file__).resolve().parent
lib=runpy.run_path(str(here/'2026-11-29_whole_routes.py'))
par=lib['lib']['par']

def mul(a,b):return tuple(a[x] for x in b)
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def graph(gens,cap):
    I=tuple(range(len(gens[0])));order=[I];idx={I:0};adj=[]
    for x in order:
        neighbors=[]
        for g in gens:
            y=mul(x,g)
            if y not in idx:idx[y]=len(order);order.append(y)
            neighbors.append(idx[y])
        if len(order)>cap:return None
        adj.append(sum(1<<v for v in neighbors))
    return adj

def bip(adj):
    c={0:0};q=[0]
    for u in q:
        for v in par['bits'](adj[u]):
            if v not in c:c[v]=1-c[u];q.append(v)
            elif c[v]==c[u]:return False
    return True

def test(adj):
    n=len(adj)
    if any((adj[0]&v).bit_count()>1 for v in adj[1:]):return 'C4'
    if bip(adj):return 'bip'
    mat=par['System'](adj,n)
    if len(mat.kernel)>6:return 'many kernel'
    # Vertex transitivity reduces all unit targets to the identity.
    for p in [None,0]:
        base=mat.particular(0 if p is None else 1)
        if base is None:continue
        for S in mat.coset(base):
            if not S:continue
            for omit in ([None] if p is None else list(par['bits'](adj[p]&S))):
                G={}
                for m,nb in enumerate(adj):
                    w=list(par['bits'](nb&S))
                    if m==p:w.remove(omit)
                    if len(w)==2:
                        for z in w:G.setdefault(z,set()).add(m);G.setdefault(m,set()).add(z)
                    else:assert not w
                cyc=next(lib['cycles'](G),None)
                if cyc:return len(cyc)
    return 'no whole route'

if __name__=='__main__':
    n=int(sys.argv[1]);cap=int(sys.argv[2]);count=int(sys.argv[3]);rng=random.Random(813)
    perms=list(itertools.permutations(range(n)));I=perms[0];invs=[p for p in perms[1:] if inv(p)==p]
    others=[p for p in perms if p<inv(p)];hist=Counter();seen=set()
    for _ in range(count):
        if rng.randrange(2):ts=tuple(sorted(rng.sample(invs,3)))
        else:
            a=rng.choice(others);ts=tuple(sorted((a,inv(a),rng.choice(invs))))
        if ts in seen:continue
        # Avoid equivalent triples under simultaneous relabelling of the permutation domain.
        for a in perms:
            ai=inv(a);seen.add(tuple(sorted(mul(a,mul(t,ai)) for t in ts)))
        A=graph(ts,cap)
        if A is None:continue
        result=test(A);hist[result]+=1
        if result=='no whole route':print('counterexample',len(A),ts,flush=True);break
    print(n,cap,hist,flush=True)
