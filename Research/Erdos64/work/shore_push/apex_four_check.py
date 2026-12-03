"""Check a four-spoke binary projection of one explicit near-cubic apex graph."""
from itertools import combinations
from odd_toggle import circuits


def solve_basis(cols):
    piv={}
    for i,x in enumerate(cols):
        load=1<<i
        while x:
            b=x.bit_length()-1
            if b not in piv:
                piv[b]=(x,load)
                break
            w,m=piv[b]
            x^=w
            load^=m
        else:return None
    return piv


def reduce_vec(x,piv):
    m=0
    for b in sorted(piv,reverse=True):
        if x>>b&1:
            w,c=piv[b]
            x^=w
            m^=c
    return x,m


def mask(xs):
    return sum(1<<i for i in xs)


def squarefree(adj):
    seen=set()
    for row in adj:
        for pair in combinations(sorted(row),2):
            if pair in seen:return False
            seen.add(pair)
    return True


def inspect(adj,t,verbose=False):
    # A[0]=y, final t+1 A sites and t B sites are adjacent to apex.
    m=len(adj)
    h=m-t-1
    n=m-t
    rows=[set(row) for row in adj]
    if not squarefree(rows):return
    if any(len(row&set(range(n,m)))>1 for row in rows):return
    if sum(map(len,rows[h:]))!=len(set.union(*rows[h:])):return
    if any(i>=n for i in rows[0]):return
    binary=[mask(r) for r in rows]
    piv=solve_basis([b%2**n for b in binary[1:h]])
    if piv is None:return
    val=[reduce_vec(1<<i,piv)[0] for i in range(n)]
    ny=sorted(rows[0])
    nvals=[val[i] for i in ny]
    frequent=next((a for a in nvals if nvals.count(a)==3),0)
    if not frequent:return
    rest=next(a for a in nvals if a!=frequent)
    if not rest:return
    ns=[i for i in ny if val[i]==frequent]
    termcodes=[]
    for i,j in combinations(ns,2):
        sol=reduce_vec((1<<i)^(1<<j),piv)[1]
        hit=0
        for a in range(1,h):
            if sol>>(a-1)&1:hit^=binary[a]>>n
        termcodes.append(hit)
    if any(z.bit_count() not in (1,2) for z in termcodes):return
    supports=[{i for i in range(n) if val[i] in chosen} for chosen in
              [(frequent,frequent^rest),(rest,frequent^rest),(frequent,rest)]]
    boundaries=[[i for i in range(h,m) if len(rows[i]&S)%2] for S in supports]
    if any(len(b) not in (1,2) for b in boundaries[:2]):return
    S=supports[-1]
    links=[]
    for a in range(1,m):
        ss=sorted(rows[a]&S)
        if len(ss)==1:
            assert a>=h
            ss.append(n)
        if ss:
            assert len(ss)==2
            links.append(tuple(ss))
    r={v:set() for v in {*S,n}}
    for i,j in links:r[i].add(j);r[j].add(i)
    color={}
    odd=False
    for s in r:
        if s in color:continue
        color[s]=0
        queue=[s]
        for i in queue:
            for v in r[i]:
                if v not in color:
                    color[v]=1-color[i]
                    queue.append(v)
                elif color[v]==color[i]:odd=True
    if not odd:return
    if verbose:
        print('neighbors',ny,'labels',nvals,'terminal triangle',termcodes,
              'other-side terminal sets',boundaries,'projected edges',links)
        for k in range(1,4):
            matching=[(ny[0],ny[k]),tuple(ny[i] for i in range(1,4) if i!=k)]
            graph=[set() for j in range(n+1)]
            for i,j in links+matching:
                assert j not in graph[i]
                graph[i].add(j)
                graph[j].add(i)
            edges,cycles=circuits(graph)
            match_mask=mask(edges.index(tuple(sorted(e))) for e in matching)
            bad=[c.bit_count() for c in cycles
                 if c&match_mask==match_mask and c.bit_count()&(c.bit_count()-1)==0]
            print('matching',matching,'dyadics using y twice',bad)
            assert bad and set(bad)=={8}
    return True


if __name__=='__main__':
    rows=[[14,8,9,13],[19,4,3],[2,0,12],[10,8,3],[19,6,9],[11,5,1],
          [7,5,18],[16,12,11],[16,1,7],[4,13,10],[2,1,20],[7,15,0],
          [17,16,14],[0,20,13],[6,8,12],[10,11,15],[5,15],[3,17],
          [14,18],[6,4],[9,2]]
    assert list(map(len,rows))==[4]+[3]*15+[2]*5
    assert [sum(b in row for row in rows) for b in range(21)]==[3]*17+[2]*4
    assert inspect(rows,4,True)
