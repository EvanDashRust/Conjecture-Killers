"""Independent finite replay for shared_closure.md. No imports of the first scripts."""
from itertools import combinations, product
from functools import lru_cache

BAD=set()
for k in range(2,13):
    d=2**k
    BAD.add(d)
    BAD.update(range(d//2+1,(2*d+2)//3))
def ok(l):return l>=3 and l not in BAD

def circular(a,long_only,cap):
    # Oriented ear list in physical endpoint coordinates.
    m=4*a-1
    V=[]
    for x in range(m):
        for p in (1,2,3):
            for d in range(p+1,m//2+1):
                if ok(d+p) and ok(m-d+p) and (not long_only or d>2*a-4):
                    V.append((x,(x+d)%m,p))
    assert len(V)==(1026 if long_only else 344)

    # Two closing edge subsets on the rim are obtained by solving parity
    # at consecutive positions, once with and once without the edge m-1 -> 0.
    def valid(A):
        v=set()
        for x,y,p in A:
            if x in v or y in v:return False
            v.update((x,y))
        pts=sorted(v)
        cost=sum(e[2]for e in A)
        for seed in [0,1]:
            active=seed;extra=0
            # union of chosen extra edges and the uniquely forced rim arcs
            classes={s:s for s in pts}
            def unite(a,b):
                u,w=classes[a],classes[b]
                if u!=w:
                    for h,x in classes.items():
                        if x==w:classes[h]=u
            for x,y,p in A:unite(x,y)
            for i,x in enumerate(pts):
                active ^=1
                if active:
                    y=pts[(i+1)%len(pts)]
                    extra+=(y-x)%m
                    unite(x,y)
            if not ok(extra+cost) and len(set(classes.values()))==1:return False
        return True

    # Independent direct pair test by rotating and using the preceding
    # parity construction. Symmetry only at the stage of evaluating pairs.
    @lru_cache(None)
    def pair(d,p,z,e,q):return valid([(0,d,p),(z,(z+e)%m,q)])
    def adjacent(x,y):
        a,b,p=x;c,d,q=y
        return pair((b-a)%m,p,(c-a)%m,(d-c)%m,q)

    # Root any shortest-price record at x=0, then color-prune
    # using independent sets in the pair graph.
    ncount=[0]*25;counter=0
    for x in V:
        if x[0]:continue
        P=[y for y in V if y[2]>=x[2] and adjacent(x,y)]
        P.sort(key=lambda t: t[2])
        adj=[sum(1<<j for j,y in enumerate(P) if adjacent(v,y))for v in P]
        wt=[1+int(p==1)for a,b,p in P]
        @lru_cache(None)
        def color(S):
            upper=0
            while S:
                w=S;maximum=0
                while w:
                    j=(w&-w).bit_length()-1
                    maximum=max(maximum,wt[j]);S&=~(1<<j)
                    w &= S&~adj[j]
                upper+=maximum
            return upper
        def visit(A,S,value):
            ncount[len(A)]+=1
            assert value<=cap,A
            while S and value+color(S)>cap:
                u=S&-S;S^=u;i=u.bit_length()-1
                if value+wt[i]+color(S&adj[i])<=cap:continue
                if all(valid(f+(P[i],)) for k in range(2,len(A)+1)for f in combinations(A,k)):
                    visit(A+(P[i],),S&adj[i],value+wt[i])
        visit((x,),(1<<len(P))-1,1+int(x[2]==1))
        counter+=color.cache_info().currsize
    print('circular physical-coordinate checks',m,sum(ncount),counter,flush=True)

def allowed_gap(i,j,m=11):
    p=j[0]-i[0]+i[2]+j[2]
    d=(j[1]-i[1])%m
    return ok(p+d) and ok(p+m-d)
def project_graph(C):
    # Start B, then disjoint private A vertices except at shared contacts.
    ident={x:y for x,y,k in C if not k}
    f=lambda i:ident.get(i,11+i)
    return ([(i,(i+1)%11)for i in range(11)]
             +[(f(i),f((i+1)%11))for i in range(11)]
             +[(f(i),j)for i,j,k in C if k])
def basis_check(G):
    # All even supports from a binary basis. A connected 2-regular
    # support in the prohibited set rejects the graph.
    old=set()
    pivots={};supports=[0]
    for j,(x,y) in enumerate(G):
        mask=(1<<x)|(1<<y)
        if x==y or mask in old:return False
        old.add(mask);s=1<<j
        while mask:
            i=mask.bit_length()
            if i not in pivots:
                pivots[i]=mask,s;break
            u,v=pivots[i];mask^=u;s^=v
        if mask:continue
        L=[]
        for t in supports:
            w=t^s;L.append(w)
            if ok(w.bit_count()):continue
            degree={};adj={}
            for i,(a,b) in enumerate(G):
                if w>>i&1:
                    degree[a]=degree.get(a,0)+1;degree[b]=degree.get(b,0)+1
                    adj.setdefault(a,set()).add(b);adj.setdefault(b,set()).add(a)
            if max(degree.values())>2:continue
            V=set();stack=[next(iter(adj))]
            while stack:
                a=stack.pop()
                if a not in V:V.add(a);stack.extend(adj[a])
            if V==set(adj):return False
        supports.extend(L)
    return True
def small():
    # Name only actual contacts. Between two consecutive contacts the
    # segment of A gives two genuine cycles with B. Impose these tests
    # in each direction after closing, and enumerate the residual chords.
    steps=[0]*15
    def extend(C,Y):
        r=C[-1];steps[len(C)]+=1
        if len(C)>=3 and allowed_gap(r,(11,0,0)):
            D=sorted((y,x,v)for x,y,v in C)
            if all(allowed_gap(a,b) for a,b in zip(D,D[1:]+[(11,0,0)])):
                steps[11]+=1
                G=project_graph(C)
                if basis_check(G):
                    steps[12]+=1
                    opts=[]
                    for base,used in [(11,{v[0]for v in C}),(0,Y)]:
                        for i in range(11):
                            j=(i+5)%11
                            if i not in used and j not in used:opts.append((base+i,base+j))
                    for sub in combinations(opts,9-len(C)):
                        if len({v for P in sub for v in P})!=2*len(sub):continue
                        steps[13]+=1
                        assert not basis_check(G+list(sub))
        if len(C)==9:return
        for x in range(r[0]+1,11):
            for y in range(1,11):
                if y in Y:continue
                for k in (0,1):
                    s=(x,y,k)
                    if allowed_gap(r,s):extend(C+[s],Y|{y})
    extend([(0,0,0)],{0})
    # With 1 or 2 contacts the 4-bivalent condition would demand
    # >= 7 matching chords in all. Check the one-parent cap of three.
    T=[(v,(v+5)%11)for v in range(11)]
    for sub in combinations(T,4):
        if len({x for z in sub for x in z})==8:
            assert not basis_check([(i,(i+1)%11)for i in range(11)]+list(sub))
    print('11-cycle contact replay',steps,flush=True)
if __name__=='__main__':
    circular(11,False,8)
    circular(43,True,10)
    small()
