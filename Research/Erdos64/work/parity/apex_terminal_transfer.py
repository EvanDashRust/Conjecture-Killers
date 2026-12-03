"""Binary elimination and pure equal-length routes at one odd-cycle apex."""
from collections import Counter
from itertools import combinations
from random import Random
import argparse

def solve_inverse(rows):
    n=len(rows)
    a=[v|(1<<(n+i)) for i,v in enumerate(rows)]
    for i in range(n):
        piv=next((j for j in range(i,n) if a[j]>>i&1),None)
        if piv is None:return None
        a[i],a[piv]=a[piv],a[i]
        for j in range(n):
            if i!=j and a[j]>>i&1:a[j]^=a[i]
    return [v>>n for v in a]
def apply(rows,x):
    return sum(((r&x).bit_count()%2)<<i for i,r in enumerate(rows))
def terms(n,count):
    return (sum(1<<i for i in j) for j in combinations(range(n),count))
def diagnose(rows,t):
    m=len(rows);d=m-t
    mask=(1<<d)-1
    inv=solve_inverse([r&mask for r in rows[:d]])
    if inv is None:return 'singular'
    term=rows[d:]
    p=[apply(term,apply(inv,1<<i)) for i in range(d)]
    s=[]
    for j in range(d,m):
        a=1<<j
        x=apply(inv,apply(rows[:d],a))
        s.append(apply(term,a|x))
    if any(i.bit_count() not in (1,2) for i in p+s):return 'apex branch'
    possible={0}|{1<<i for i in range(t)}|set(p)
    if any((a^b) in possible for a,b in combinations(s,2)):return 'apex pair'
    if any(a^b^c==0 for a,b,c in combinations(s,3)):return 'apex pair and exception'
    return 'survives'
def transpose(rows):
    m=len(rows)
    return [sum(((r>>j)&1)<<i for i,r in enumerate(rows)) for j in range(m)]
def sample(m,t,rng):
    # Assign t degree-two terminals each side. Every vertex has at most one
    # terminal neighbor. Rejection does not condition on physical C8 or C16.
    d=m-t
    if d<2*t:return None
    # No edge between terminals in this model. Their other endpoints are distinct.
    na=rng.sample(range(d),2*t);nb=rng.sample(range(d),2*t)
    rows=[0]*m
    for j,i in enumerate(na):rows[d+j//2]|=1<<i
    for j,i in enumerate(nb):rows[i]|=1<<(d+j//2)
    slots=[i for i in range(d) for _ in range(3-(i in na))]
    rng.shuffle(slots);pos=0
    for i in range(d):
        need=3-((rows[i]>>d).bit_count())
        for k in slots[pos:pos+need]:
            if rows[i]>>k&1:return None
            rows[i]|=1<<k
        pos+=need
    if any((r&s).bit_count()>1 for r,s in combinations(rows,2)):return None
    return rows
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for param,default in [('m',20),('t',4),('count',10000),('seed',6401)]:ap.add_argument('--'+param,type=int,default=default)
    opt=ap.parse_args();rng=Random(opt.seed);count=Counter()
    for it in range(opt.count):
        rows=sample(opt.m,opt.t,rng)
        if rows is None:continue
        a=diagnose(rows,opt.t);b=diagnose(transpose(rows),opt.t)
        count[a,b]+=1
        if a==b=='survives':print('surviving rows',rows,flush=True);break
    print(opt,dict(count),flush=True)
