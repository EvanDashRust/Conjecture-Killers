"""Independent small geometric control for sp_mark_transfer.md.

Read the C alphabet and test the join rules in literal networks, using
explicit simple paths and disjoint path pairs, without state compression.
The random sample uses a fixed seed. It is not the full finite closure.
"""
from check_mark_table import symbols, block, mask, threshold
from collections import Counter
from pathlib import Path
import re
import random

gen = random.Random(198317)
edges = {2,4,8,16}
forbid = {2,6,14}
bad = {1,3,7,15}
counts = Counter()

def labels():
    text = Path(__file__).with_name('check_sp_mark.c').read_text()
    def read(name):
        vals = re.search(r'\b'+name+r'\[[^]]*\]=\{([^}]+)\}',text).group(1)
        return list(map(int,vals.split(',')))
    vals = list(zip(read('wt'),read('msk')))
    assert vals[-1]==(0,0)
    assert sorted(vals[:-1])==sorted((v,mask(d))for v,d in symbols)
    for j in range(1<<15):
        h = {k for k in range(15) if j>>k & 1}
        v = 0 if j&60==60 or j&16368==16368 else -1 if any(j&a==a for a in read('neg')) else -2
        assert v==threshold(block,h)
    print('C symbols and 32768 terminal table comparisons matched')

def make(x,y,n,serial=None):
    if n==1:
        return {tuple(sorted((x,y)))}
    if serial is None:
        serial=gen.random()<0.69
    k=gen.randint(1,n-1)
    z=next(new) if serial else -1
    a=make(x,z if serial else y,k)
    b=make(z if serial else x,y,n-k)
    if a&b:
        raise ValueError
    return a|b

def paths(x,avoid,graph):
    stack=[(x,{x})]
    while stack:
        v,vis=stack.pop()
        yield v,len(vis)-1,vis
        for i in graph[v]-vis-avoid:
            stack.append((i,vis|{i}))

def graph(a):
    h={v:set()for e in a for v in e}
    for x,y in a:
        h[x].add(y)
        h[y].add(x)
    return h

def add(x,y):
    return {i+j for i in x for j in y}
def observations(x,y,h):
    def side(k,other):
        ds=[]
        for v,d,vis in paths(k,set(),h):
            if v in {x,y}:continue
            for t in sy[v][1]:
                ds.append((d+t,vis))
        return ds,{l for l,w in ds if other not in w},{l for l,w in ds}
    left,l,L=side(x,y)
    right,r,U=side(y,x)
    p={d for v,d,_ in paths(x,set(),h)if v==y}
    z={v+w for v,t in left for w,u in right if not t&u}
    return p,l,r,L,U,z

def joins(kind,a,b,z=None):
    A,l,r,L,U,Z=a
    B,m,s,M,V,W=b
    anc={i for i in (0,1) if i in sy}
    if kind:
        T=sy[z][1]
        rejected = add(U,M)|add(T,U|M)
        terminal = add(A,M|T)
        blinded = add(A,m|T)
        single = add(r,M)|add(T,r|M)
        bilateral = add(r,m)|add(T,r|m)
        blocked = add(A,m)|add(B,r)|add(A|B,T)
        return (add(A,B),L|add(A,T|m),V|add(B,T|r),L|add(A,T|M),V|add(B,T|U),
                add(Z,B)|add(W,A)|add(L,s)|add(l,V)|add(T,add(l,B)|add(s,A))), \
                (rejected,single,bilateral,terminal,blinded,blocked)
    rejected=add(l,M)|add(L,m)|add(r,V)|add(U,s)|add(Z,B)|add(A,W)
    piece=add(A,s)|add(B,r)
    return (A|B,l|m,r|s,L|M|piece,U|V|add(A,m)|add(B,l),Z|W|add(l,s)|add(m,r)), \
            (rejected,add(r,s),set(),piece,set(),set())

def literal(v,h,avoid):
    return {d+c for k,d,_ in paths(v,avoid,h) if k!=v and k in sy for c in sy[k][1]}

def test():
    global new,sy
    new=iter(range(3,1000))
    serial=gen.choice([False,True])
    x,y,z=0,1,2
    a=make(x,z if serial else y,gen.randint(1,6))
    b=make(z if serial else x,y,gen.randint(1,6))
    if a&b:return
    h=graph(a|b)
    sy={v:gen.choice(symbols+[symbols[0]]*3) if len(h[v])==2 else (0,set()) for v in h if v not in {x,y}}
    left=observations(x,z if serial else y,graph(a))
    right=observations(z if serial else x,y,graph(b))
    actual=observations(x,y,h)
    (predicted,checks)=joins(serial,left,right,z)
    # The tables require only inclusion. With no discarded data, equality is
    # also tested here for P,l,r,L,U and the use of paired paths Z.
    assert all(e<=f for e,f in zip(predicted,actual))
    assert all(e==f for e,f in zip(predicted[:5],actual[:5]))
    counts['serial' if serial else 'parallel']+=1
    counts['paired witnesses']+=len(predicted[-1])
    A,B,C,D,E,F=checks
    def pair(avoid):
        return {d+c+b for v in sy for k,d,vis in paths(v,avoid,h)
                if k!=v and k in sy for b in sy[v][1] for c in sy[k][1]}
    assert A<=pair(set())
    assert B<=pair({x})
    assert C<=pair({x,y})
    assert D<=literal(x,h,set())
    assert E<=literal(x,h,{y})
    assert F<=literal(x,h,{y})|literal(y,h,{x})
    counts['joined comparisons']+=sum(map(len,checks))

if __name__=='__main__':
    labels()
    for _ in range(10000):
        try:test()
        except ValueError:pass
    print(dict(sorted(counts.items())))
    print('literal geometric sample passed')
