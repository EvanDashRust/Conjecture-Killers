"""Endpoint length profiles of a cactus leaf ring with one bare junction."""

from collections import deque
from functools import lru_cache
from orbit_junction_ac import profile


@lru_cache(None)
def labels(cap):
    # Full finite-state closure; node k records A_k, A_(k+1).
    todo=[(1, frozenset({2}), frozenset({3,4}))]
    seen=set(todo); all_sets={frozenset({1})}
    def ev(k,a):
        return frozenset(x for x in [*range(3,4*k,4),*(2*v for v in a)] if x<=cap)
    def od(k,b):
        return frozenset(x for x in [*range(5,4*k+2,4),*(2*v-2 for v in b)] if x<=cap)
    for k,a,b in todo:
        all_sets.add(a)
        e,o=ev(k,a),od(k,b)
        for nxt in [(min(2*k,cap),e,o),(min(2*k+1,cap),o,ev(k+1,b))]:
            if nxt not in seen:
                seen.add(nxt);todo.append(nxt)
    keep=sorted((a for a in all_sets if not any(b<a for b in all_sets)),key=lambda a:(len(a),sorted(a)))
    reprs=[next(i for i in range(4*cap) if {x for x in profile(i) if x<=cap} == a) for a in keep]
    return keep,reprs


@lru_cache(None)
def compat(cap,ds):
    P,_=labels(cap)
    targets={2**i-2*d for i in range(1,cap.bit_length()) for d in ds}
    return [sum(1<<i for i,b in enumerate(P) if all(x+y not in targets for x in a for y in b)) for a in P]


def solve(k,cap,avoid=(), want_all=False):
    P,reps=labels(cap);n=k-1
    D=[sum(1<<j for j,a in enumerate(P) if not any(x+2*d in avoid for x in a for d in (i,k-i))) for i in range(1,k)]
    N=[[(j,compat(cap,tuple(sorted({abs(i-j),k-abs(i-j)})))) for j in range(n) if j!=i] for i in range(n)]
    nvis=0;answers=[]
    def rec(D,Q):
        nonlocal nvis
        nvis+=1
        if not all(D):return False
        while Q:
            i=Q.popleft()
            for j,R in N[i]:
                z=D[j];good=0
                while z:
                    bit=z&-z;z-=bit
                    if R[bit.bit_length()-1]&D[i]:good|=bit
                if not good:return False
                if D[j]!=good:D[j]=good;Q.append(j)
        pool=[i for i in range(n) if D[i]&(D[i]-1)]
        if not pool:
            answers.append(tuple(reps[mask.bit_length()-1] for mask in D));return not want_all
        i=min(pool,key=lambda j:D[j].bit_count());z=D[i]
        while z:
            bit=z&-z;z-=bit;E=D.copy();E[i]=bit
            if rec(E,deque([i])):return True
        return False
    rec(D,deque(range(n)))
    return answers,nvis


def distances(word):
    k=len(word)+1
    return {x+2*d for i,t in enumerate(word,1) for x in profile(t) for d in (i,k-i)}


if __name__=='__main__':
    for k in range(3,21):
        if k&(k-1)==0:continue
        S,n=solve(k,32,want_all=(k<12))
        print(k,len(S),n,(S[:2]),flush=True)
        if S and k<12:
            print('common',sorted(set.intersection(*(distances(w) for w in S))),flush=True)
