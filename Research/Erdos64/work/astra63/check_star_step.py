"""Exact uniform-subdivision controls. Standard Python 3.10+ with asserts.

The Hamiltonian chord lists encode publicly listed mathematical graphs,
in the file order of the two Markstrom data sets in star_step.md.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product


INPUTS = """
AC BU DF EP GI HL JW KM NS OQ RT VX
AC BV DH EW FJ GM IK LP NR OU QS TX
AC BV DF EQ GI HL JT KW MO NX PR SU
AC BK DF EO GQ HN IT JL MS PU RW VX
AC BF DR EZ GI HU JN KP LX MO QS TV WY
AC BF DR EZ GI HU JL KO MX NP QS TV WY
AC BF DP EZ GI HT JN KU LX MO QS RV WY
AC BF DO EZ GT HJ IM KX LN PR QV SU WY
AC BW DF ER GI HL JU KM NP OY QS TV XZ
AC BW DF ER GL HJ IU KM NP OY QS TV XZ
AC BW DF EQ GK HR IU JL MY NP OS TV XZ
AC BW DF EI GT HM JO KY LN PR QV SU XZ
AC BW DF EJ GT HR IN KM LV OQ PY SU XZ
AC BW DF ER GL HJ IV KM NY OQ PT SU XZ
AC BW DO EG FJ HU IR KY LQ MS NP TV XZ
AC BW DQ EG FJ HU IK LY MO NS PR TV XZ
AC BG DM EO FZ HY IV JL KX NS PU QW RT
AC BG DT EK FZ HQ IO JS LU MY NW PR VX
AC BK DP EG FV HU IW JZ LY MR NT OQ SX
AC BX DF ER GK HS IV JY LN MZ OQ PT UW
AC BX DF ET GM HU IK JW LY NP OZ QS RV
AC BX DF ES GK HT IW JL MO NZ PU QY RV
AC BS DF EN GL HJ IR KX MV OQ PU TZ WY
AC BO DF ES GI HX JL KP MR NZ QU TV WY
AC BW DU EJ FZ GP HY IS KQ LT MR NV OX
AC BK DM EY FV GT HX IZ JS LR NW OQ PU
AC BW DQ EG FK HR IV JX LN MY OT PZ SU
"""


def adj(n, edges):
    g=[set() for _ in range(n)]
    for a,b in edges:
        assert a!=b and b not in g[a]
        g[a].add(b)
        g[b].add(a)
    return g


def cycle_list(g, bound):
    for v in range(len(g)):
        todo=[(v,)]
        while todo:
            p=todo.pop()
            if len(p)>=3 and v in g[p[-1]] and p[1]<p[-1]:yield p
            if len(p)<bound:
                todo.extend(p+(x,) for x in g[p[-1]] if x>v and x not in p)


def controls():
    seen=Counter()
    for line in INPUTS.strip().splitlines():
        match=[tuple(ord(c)-65 for c in e) for e in line.split()]
        n=2*len(match)
        edges=match+[(i,(i+1)%n) for i in range(n)]
        g=adj(n,edges)
        assert all(len(r)==3 for r in g)
        assert all(len(c) not in (4,8) for c in cycle_list(g,8))
        seen[n]+=1
        yield n,seen[n],g


def step_two(g):
    # Cubic donors require zero odd outside neighborhoods. With one
    # deficient donor vertex, its omitted incidence goes to the unique
    # odd outside neighborhood. That vertex can be chosen in 1 or 3 ways.
    masks=[sum(1<<x for x in row) for row in g]
    out=[0,0]
    def search(left,selected,odd):
        if selected and odd.bit_count()<=1:
            if not odd:out[0]+=1
            else:out[1]+=(masks[odd.bit_length()-1]&selected).bit_count()
        while left:
            x=left&-left
            left-=x
            nb=masks[x.bit_length()-1]
            search(left & ~nb,selected|x,odd^nb)
    search((1<<len(g))-1,0,0)
    return tuple(out)


def step_four(g):
    n=len(g)
    stats=Counter()
    def candidates(A, tips, available, defect=None):
        bypair=defaultdict(list)
        live=set()
        covered=set()
        for v in available:
            arms=[x for x in g[v] if x in tips]
            for x,y in combinations(arms,2):
                a,b=tips[x],tips[y]
                if a==b:continue
                if a>b:a,b=b,a;x,y=y,x
                bypair[a,b].append((a,x,v,y,b))
                live.update((x,y))
                covered.add(v)
        if defect is None and len(bypair)==6:stats['four pairwise']+=1
        if defect is not None and covered==available:stats['five midpoint']+=1
        if len(live)!=len(tips):return
        if defect is not None and covered!=available:return
        if defect is None:stats['four live']+=1
        if defect is None and len(bypair)==6:stats['four pass both']+=1
        if defect is not None:stats['five pass both']+=1
        def match(L,used,routes):
            if not L:
                assert len(used)==3*len(routes)
                assert all(len(p)==5 and all(y in g[x] for x,y in zip(p,p[1:])) for p in routes)
                stats['models'+str(len(routes))]+=1
                return
            for p in bypair[L[0]]:
                fresh=set(p[1:-1])
                if not fresh & used:match(L[1:],used|fresh,routes+[p])
        edges=list(combinations(A,2))
        if defect is None:
            wants=[edges]
        else:
            wants=[[e for e in edges if e!=omit]+[tuple(sorted((x,defect))) for x in omit] for omit in edges]
        for need in wants:
            if all(e in bypair for e in need):
                match(sorted(need,key=lambda e:len(bypair[e])),set(),[])
    V=set(range(n))
    for A in combinations(range(n),4):
        tips={v:a for a in A for v in g[a]}
        if len(tips)<12 or not set(A).isdisjoint(tips):continue
        free=V-set(A)-set(tips)
        stats['four stars']+=1
        candidates(A,tips,free)
        if n==26:
            for d in sorted(free):
                for arms in combinations(g[d]&free,2):
                    add=dict.fromkeys(arms,d)
                    stats['five stars']+=1
                    candidates(A,tips|add,free-{d}-set(arms),d)
    return stats


H=[(1,3),(3,4),(4,2),(5,1),(2,6),(3,5),(5,0),(0,6),(6,4)]
F=H+[(u+7,v+7) for u,v in H]+[(1,8),(2,14),(9,14)]
J=[(0,3),(1,3),(2,3),(0,4),(1,5),(2,6),(4,5),(5,6),(6,4)]
PIECES={'H':(adj(7,H),(0,1,2)),'F':(adj(15,F),(14,7,0)),
        'J':(adj(7,J),(0,1,2))}


@cache
def vertex(L):
    table={}
    seeds=[(0,0,0),(1,1,1),(1,1,0)]+[(j+1,L-j+1,0) for j in range(1,L)]
    for word in seeds:
        for row in permutations(word):
            table[row]=(0,1) if row.count(1)==2 else (1,0)
    return table


def tensor(neighbors,tables,order,L):
    """The two coefficients count assignments with 0 and 1 deficient sites."""
    current={(): (1,0)}
    frontier=[]
    done=set()
    for v in order:
        row=neighbors[v]
        old=[j for j,w in enumerate(row) if w in done]
        used=[frontier.index((row[j],v)) for j in old]
        carry=[i for i in range(len(frontier)) if i not in used]
        later=[j for j,w in enumerate(row) if w not in done]
        grouped=defaultdict(list)
        for word,(a,b) in tables[v].items():
            pre=tuple(L+1-word[j] if word[j] else 0 for j in old)
            grouped[pre].append((tuple(word[j] for j in later),a,b))
        nxt={}
        for before,(c,d) in current.items():
            pre=tuple(before[i] for i in used)
            keep=tuple(before[i] for i in carry)
            for changes,a,b in grouped.get(pre,()):
                if a*c+a*d+b*c:
                    tag=keep+changes
                    e,f=nxt.get(tag,(0,0))
                    nxt[tag]=e+a*c,f+a*d+b*c
        frontier=[frontier[i] for i in carry]+[(v,row[j]) for j in later]
        done.add(v)
        current=nxt
    return {tuple(row[j] for j in sorted(range(len(frontier)),key=lambda i:frontier[i][1])):value
            for row,value in current.items()}


@cache
def table(typ,L):
    G,P=PIECES[typ]
    Ns=[sorted(links)+([len(G)+P.index(x)] if x in P else []) for x,links in enumerate(G)]
    order=[1,3,5,0,6,4,2] if typ=='H' else [1,3,5,0,6,4,2,14,9,11,13,7,10,8,12]
    return tensor(Ns,[vertex(L)]*len(G),order,L)


def marked_neighbors(G,D):
    return [[D[i]]+sorted(row-{D[i]}) for i,row in enumerate(G)]


def profile78(G,D,L):
    tables=[table(k,L) for k in 'F'+'H'*9]
    a,b=tensor(marked_neighbors(G,D),tables,[0,1,5,6,8,3,2,7,9,4],L)[()]
    return a-1,b


def allpaths(G,x,y):
    todo=[(x,)]
    while todo:
        p=todo.pop()
        if p[-1]==y:yield p
        else:todo.extend(p+(v,) for v in G[p[-1]] if v not in p)


@cache
def turns(typ,i,j):
    G,P=PIECES[typ]
    return {len(p)-1:p for p in allpaths(G,P[i],P[j])}


@cache
def tripods(typ):
    G,P=PIECES[typ]
    out={}
    for x in range(len(G)):
        for three in product(*(allpaths(G,x,v) for v in P)):
            arm=tuple(len(p)-1 for p in three)
            if len(set().union(*map(set,three)))==sum(arm)+1:
                out[arm]=three
    return out


def test_poles():
    for typ,(G,P) in PIECES.items():
        assert all(len(row)==3-(i in P) for i,row in enumerate(G))
        assert all(len(p) not in (4,8,16) for p in cycle_list(G,16))
        for i,j in combinations(range(3),2):
            first=(3 if i==0 else 5) if typ=='F' else (3 if typ=='H' and i>0 else 2)
            assert set(turns(typ,i,j))==set(range(first,len(G)))
    assert {(0,2,2),(2,1,2),(2,2,1)}<=set(tripods('H'))
    assert (1,1,1) in tripods('J')


def hard_demand_test():
    """Necessary and sufficient local tests on the six fixed K4 relays."""
    neighbors=[[j for j in range(4) if i!=j] for i in range(4)]
    incidence=[(i,j,neighbors[i].index(j),neighbors[j].index(i))
               for i,j in combinations(range(4),2)]
    options=[]
    for short in range(3):
        A=set()
        for tripod in tripods('H'):
            p=list(tripod)
            p.insert(short,p.pop(0))
            A.add(tuple(p))
        # All constraints are upper bounds on sums. A dominated
        # tripod can be replaced by one whose three arms are no longer.
        options.append([p for p in A if not any(q!=p and all(a<=b for a,b in zip(q,p)) for q in A)])
    counts=Counter()
    for short in product(range(3),repeat=4):
        orient=[neighbors[i][x] for i,x in enumerate(short)]
        good=set()
        for turns4 in product(*(options[x] for x in short)):
            sums=[turns4[i][u]+turns4[j][v] for i,j,u,v in incidence]
            if max(sums)<=4:good.add(sum((r<=3)<<k for k,r in enumerate(sums)))
        for mask in range(64):
            fails=not any((M&mask)==mask for M in good)
            k=mask.bit_count()
            if k<=4:assert not fails
            if k==6:assert fails
            if k==5:
                i,j,_,_=incidence[(63-mask).bit_length()-1]
                prediction=(orient.count(i)==3 or orient.count(j)==3 or
                            all(orient[orient[t]]==t for t in range(4)))
                assert prediction==fails
            counts[k,fails]+=1
    print('K4 local tests by (demands, fails)',sorted(counts.items()))


def caps(G):
    return [A for A in combinations(range(len(G)),4)
            if all(b not in G[a] for a,b in combinations(A,2))
            and len(set().union(*(G[a] for a in A)))==6
            and all(len(G[a]&G[b])==1 for a,b in combinations(A,2))]


def demand(G,A,types,D):
    needs={}
    for a,b in combinations(A,2):
        w=next(iter(G[a]&G[b]))
        if types[w]=='F' and D[w] not in (a,b):return None
        if types[w]=='F' or (types[w]=='H' and D[w] not in (a,b)):
            needs[a,b]=w
    return needs


def realize78(G,A,D,allow_long_F=False):
    assert 0 not in A
    N=marked_neighbors(G,D)
    types='F'+'H'*9
    R=demand(G,A,types,D)
    if R is not None:
        earmark=next(B for B in product(*R) if len(set(B))==len(R))
        assign={u:w for u,w in zip(earmark,R.values())}
    def physical(i,x):
        return x if i==0 else x+7*i+8
    graph_edges=set()
    for v,t in enumerate(types):
        H0,p=PIECES[t]
        for i,row in enumerate(H0):
            for j in row:
                graph_edges.add(frozenset((physical(v,i),physical(v,j))))
        for i,w in enumerate(N[v]):
            j=N[w].index(v)
            graph_edges.add(frozenset((physical(v,p[i]),physical(w,PIECES[types[w]][1][j]))))
    assert len(graph_edges)==117
    chosen={}
    if R is None:
        assert allow_long_F
        legal=[]
        for u,v in combinations(A,2):
            w=next(iter(G[u]&G[v]))
            b=6-min(turns(types[w],N[w].index(u),N[w].index(v)))
            legal.append((A.index(u),A.index(v),N[u].index(w),N[v].index(w),b))
        values=next(V for V in product(tripods('H'),repeat=4)
                    if all(V[u][i]+V[v][j]<=b for u,v,i,j,b in legal))
        chosen={u:tripods('H')[d] for u,d in zip(A,values)}
    else:
        for u in A:
            j=N[u].index(assign[u]) if u in assign else 0
            chosen[u]=tripods('H')[[(0,2,2),(2,1,2),(2,2,1)][j]]
    branches={physical(i,chosen[i][0][0]) for i in A}
    assert len(branches)==4
    used=branches.copy()
    paths=[]
    for u,v in combinations(A,2):
        w=next(iter(G[u]&G[v]))
        first=chosen[u][N[u].index(w)]
        last=chosen[v][N[v].index(w)]
        middle=turns(types[w],N[w].index(u),N[w].index(v))[8-len(first)-len(last)]
        p=([physical(u,x) for x in first]+[physical(w,x) for x in middle]+
           [physical(v,x) for x in last[::-1]])
        assert len(p)==len(set(p))==9 and not set(p[1:-1])&used
        assert all(frozenset((i,j)) in graph_edges for i,j in zip(p,p[1:]))
        used.update(p[1:-1]);paths.append(p)
    assert len(used)==46
    return paths


def petersen():
    G=adj(10,[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+
          [(i+5,(i+2)%5+5) for i in range(5)])
    C=list(cycle_list(G,5))
    assert len(C)==12 and all(len(p)==5 for p in C)
    K=caps(G)
    assert len(K)==5
    evidence=Counter();profiles=Counter();every=Counter()
    for D in product(*map(sorted,G)):
        options=[]
        last=[]
        for A in K:
            if 0 in A:continue
            R=demand(G,A,'F'+'H'*9,D)
            if R is not None:options.append((len(R),A))
            else:last.append(A)
        assert len(options)==2 and len(last)==1
        k,A=min(options)
        every[k]+=1
        if k>4:assert len(realize78(G,last[0],D,True))==6
        if any(sum((4 if v==0 else 3)+(2 if v==0 else 1)*
                   (D[v] not in (p[i-1],p[(i+1)%5])) for i,v in enumerate(p))<17 for p in C):
            continue
        assert k<=4
        routes=realize78(G,A,D)
        assert len(routes)==6
        evidence[k]+=1
        two=profile78(G,D,2)
        four=profile78(G,D,4)
        profiles[two,four]+=1
    assert sum(evidence.values())==48
    assert sum(every.values())==3**10 and every[5]==18
    print('Petersen all orientations, smaller short-F demand count',sorted(every.items()))
    print('Petersen minimum demands',sorted(evidence.items()))
    for key,num in sorted(profiles.items()):print('78 counts (two, four)',key,'orientations',num)
    print('Exact price-eight K4 routes checked',6*sum(evidence.values()))


def heawood():
    G=adj(14,[(i,7+(i+j)%7) for i in range(7) for j in (0,1,3)])
    K=[A for A in caps(G) if max(A)<7]
    assert len(K)==7
    for i in range(7,14):
        for j in G[i]:
            assert sum(len(G[i]&set(A))==2 and j not in A for A in K)==2
    print('Heawood point caps',len(K),'relay incidence counts all two')


if __name__=='__main__':
    assert __debug__
    for n,i,G in controls():
        p=step_four(G)
        print(n,i,'two',step_two(G),'four',(p['models6'],p['models7']))
        if p['models6']+p['models7']==0:print('  obstruction',dict(p))
    test_poles()
    hard_demand_test()
    petersen()
    heawood()
