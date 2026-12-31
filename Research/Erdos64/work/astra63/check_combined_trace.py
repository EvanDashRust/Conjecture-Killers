"""Finite controls for the common station trace proof.

Only python-sat is required. Each Unsat proof is replayed by reverse unit
propagation in a second solver. Deletions are ignored (weakening the proof
obligation for later clauses by retaining proved lemmas).
"""
from pysat.solvers import Solver
from pysat.formula import IDPool

def powers_before(a, bound):
    while a < bound:
        yield a
        a *= 2

def solve_and_check(db, quality='glucose4'):
    with Solver(quality, bootstrap_with=db, with_proof=True) as g:
        assert g.solve() is False
        proof=g.get_proof()
    with Solver('minisat22',bootstrap_with=db) as m:
        n=0
        for raw in proof:
            if raw.startswith('d '):
                continue
            c=list(map(int,raw.split()))
            assert c.pop()==0
            ok,_=m.propagate(assumptions=[-j for j in c])
            if ok: raise AssertionError((len(db),n,c))
            n+=1
            if not c or not m.add_clause(c,no_return=False):
                return n
        ok,_=m.propagate()
        if ok: raise AssertionError(('no contradiction',len(db),n))
        return n

def segment(R,n,B,H=None,s=0):
    """H omitted means no periodicity, use unrolled shadows with |x|<=B."""
    I=range(s+1,s+n+1)
    p0=[1]+list(powers_before(4,R))
    low=list(powers_before(1,R//2))
    pool=IDPool()
    clauses=[]
    def add(*args):clauses.append(list(args))
    def V(x):return pool.id(('V',x if H is None else x%H))
    def G(i,a):return pool.id(('G',i,a))
    def L(i,q):return pool.id(('L',i,q))
    if H:
        large=set()
        z=R%H
        while z not in large:
            large.add(z)
            z=(z*2)%H
        allowed=sorted(set(q%H for q in p0).union(large))
        def pair(i,c):
            v=pool.id(('pair',i,c%H))
            add(-v,V(c-i))
            add(-v,V(c+i))
            return v
    conflicts={i:[] for i in I}
    for i in I:
        add(G(i,0),G(i,1),*(L(i,q) for q in low))
        for q in low:
            add(-L(i,q),V(q-i))
            add(-L(i,q),V(q+i))
        if H:
            for t in range(H):
                add(-G(i,t%2),*(pair(i,t+p) for p in allowed))
        else:
            def witness(k,a,b):
                v=pool.id(k)
                add(-v,V(a))
                add(-v,V(b))
                return v
            add(-G(i,0),*(witness(('seed',i,p),p-i,p+i)
                         for p in p0 if p<R//2))
            for x in range(-B,B+1):
                for sign in [-1,1]:
                    c=[-G(i,(x-i)%2)]
                    if x:
                        c.append(-V(x))
                    for p in p0:
                        if not x and p>=R//2:
                            continue
                        c.append(witness(('ref',i,x,sign,p),p-x,p-x+sign*2*i))
                    add(*c)
        for j in range(i+1,s+n+1):
            d=j-i
            paired=None
            for q in low:
                for p in low:
                    k=p+q+d
                    if k&(k-1):
                        continue
                    if not (d&(d-1)) or min(p,q)==1:
                        add(-L(i,p),-L(j,q))
                    else:
                        if paired is None:
                            paired=pool.id(('paired',i,j))
                            for u in (i,j):
                                for old in conflicts[u]:
                                    add(-old,-paired)
                                conflicts[u].append(paired)
                        add(-L(i,p),-L(j,q),paired)
    if H:
        for x in range(H):
            for p in large:
                add(-V(x),-V(p-x))
    else:
        X=[i for name,i,*tail in pool.obj2id if name=='V']
        S=set(X)
        for x in X:
            for p in powers_before(R,2*max(X)+1):
                if p-x in S:
                    add(-V(x),-V(p-x))
    return clauses

def case(R,n,B,H=None):
    lengths=activations=0
    cases=1 if H is None else H//4+1
    for s in range(cases):
        db=segment(R,n,B,H,s)
        lengths+=len(db)
        activations+=solve_and_check(db)
    print(f'R={R} n={n} B={B} H={H} starts={cases} clauses={lengths} checked={activations} all UNSAT',flush=True)

if __name__=='__main__':
    case(16,14,5)
    case(16,23,None,48)
    case(32,32,32)
    case(32,47,None,96)
