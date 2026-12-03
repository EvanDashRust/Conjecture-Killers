"""Finite *exhaustive over unbounded branch heights* weighted unicyclic test."""
from pathlib import Path
from sys import argv

src=Path(__file__).with_name('2026-11-28_orbit_ring.py')
scope={};exec(src.read_text(encoding='utf-8').split("if __name__")[0],scope)
profiles=scope['profiles']


def run(k,cap):
    assert cap>=8 and not cap&(cap-1)
    # Prefix threshold P=2^d+2 and period 2^(d+1), by the recursion for A_n.
    # Taking P=cap+2 and period 2cap covers every profile up to length cap.
    allp=profiles(4*cap-1)
    reps=sorted(set(frozenset(s for s in row if s<=cap) for row in allp),key=lambda p:(len(p),sorted(p)))
    n=len(reps)
    sums=[[sum(1<<s for s in {a+b for a in x for b in y if a+b<=cap}) for y in reps] for x in reps]
    goals=sum(1<<p for p in (1<<j for j in range(1,cap.bit_length())))
    allow=[]
    for d in range(k):
        forbidden=(goals>>(2*d))|(goals>>(2*(k-d)))
        allow.append([sum(1<<j for j in range(n) if not row[j]&forbidden) for row in sums])
    visits=0
    def place(vals,dom):
        nonlocal visits
        visits+=1
        if not dom:return vals
        i=min(dom,key=lambda x:dom[x].bit_count());ds=dom[i]
        while ds:
            b=ds&-ds;ds-=b;label=b.bit_length()-1
            rem={j:t&allow[(j-i)%k][label] for j,t in dom.items() if j!=i}
            if min(rem.values(),default=1)>0:
                a=place(vals|{i:label},rem)
                if a:return a
    for p in range(n):
        full=(1<<(p+1))-1
        dom={j:allow[j][p]&full for j in range(1,k)}
        if min(dom.values(),default=1)>0:
            witness=place({0:p},dom)
            if witness:return n,visits,[reps[witness[i]] for i in range(k)]
    return n,visits,None

if __name__=='__main__':
    for k in map(int,argv[2:]):
        if k&(k-1):
            n,t,ok=run(k,int(argv[1]));print(k,n,t,'survivor' if ok else 'exhausted',flush=True)
