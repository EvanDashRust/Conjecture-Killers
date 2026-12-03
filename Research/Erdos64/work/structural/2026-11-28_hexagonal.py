"""A short-cycle cover for all abelian quotients of the hexagonal lattice."""
from itertools import combinations

def norm(x,y):return max(abs(x),abs(y),abs(x+y))

def neighbors(v):
    x,y,t=v
    sign= -1 if t else 1
    return [(x+sign*a,y+sign*b,1-t) for a,b in [(0,0),(1,0),(0,1)]]

def cycles(n):
    def visit(path):
        if len(path)==n:
            if path[0] in neighbors(path[-1]):yield tuple(path)
            return
        for v in neighbors(path[-1]):
            if v not in path:yield from visit(path+[v])
    yield from visit([(0,0,0)])

def differences(c):
    return {(x-p,y-q) for (x,y,t),(p,q,s) in combinations(c,2) if t==s}

def divides(v,w):
    a,b=v;x,y=w
    return a*y==b*x and (x%a==0 if a else y%b==0)

def finite_quotient(a,b,h):
    # Rows of the lattice basis are (a,0) and (h,b).
    def number(x,y,t):
        q,r=divmod(y,b)
        return 2*(a*r+(x-q*h)%a)+t
    adj=[set() for _ in range(2*a*b)]
    for x in range(a):
        for y in range(b):
            for v in neighbors((x,y,0)):
                i=number(x,y,0);j=number(*v)
                adj[i].add(j);adj[j].add(i)
    return adj

def has_cycle(adj,n):
    # Transitivity on each color class lets us fix the root in color zero.
    def visit(path):
        if len(path)==n:return 0 in adj[path[-1]]
        return any(visit(path+[v]) for v in adj[path[-1]] if v not in path)
    return visit([0])

if __name__=='__main__':
    vectors={(a,b) for a in range(-4,5) for b in range(-4,5)
             if 3<=norm(a,b)<=4 and (a>0 or (a==0 and b>0))}
    options={}
    for c in cycles(16):
        ds=differences(c)
        assert max(norm(*v) for v in ds)<=4
        avoid=frozenset(v for v in vectors if not any(divides(v,w) for w in ds))
        options.setdefault(avoid,c)
    cover=[]
    remaining=vectors.copy()
    while remaining:
        opt=max(options,key=lambda s:len(s&remaining))
        if not opt&remaining: print('uncovered',remaining); break
        cover.append(options[opt]); remaining-=opt
    print('directions',len(vectors),'signatures',len(options),'cycles',len(cover))
    for c in cover: print(c)
    count={}
    for a in range(1,17):
        for b in range(1,16//a+1):
            for h in range(a):
                adj=finite_quotient(a,b,h)
                if len(adj[0])!=3:continue
                spec=tuple(q for q in (4,8,16) if has_cycle(adj,q))
                assert spec, (a,b,h)
                count[spec]=count.get(spec,0)+1
    print('C4/C8/C16 finite spectra by indexed lattice:',count)
