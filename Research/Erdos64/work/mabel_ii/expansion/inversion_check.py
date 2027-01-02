"""The four prescribed layouts and the finite two-shift charge."""
from itertools import permutations, combinations, product
from fractions import Fraction
from collections import Counter
import random

import networkx as nx

stats=Counter()
rng=random.Random(841)


def inversions(order):
    return [(i,j) for i,j in combinations(range(len(order)),2)
            if order[i]>order[j]]


def coords(diffs):
    ans=[0]
    for a in diffs:
        ans.append(ans[-1]+a)
    return ans


def four_cases():
    # X=0..3, Y=4..7. 3,7 is the original middle.
    paths={"2413":[0,5,6,3,7,1,2,4],
           "3142":[0,6,5,3,7,2,1,4],
           "3412":[0,6,5,3,7,1,2,4],
           "4123":[0,7,3,6,5,2,1,4],
           "2341":[0,5,6,1,2,7,3,4]}
    found=[]
    for order in permutations(range(4)):
        I=inversions(order)
        G=nx.Graph()
        G.add_nodes_from(range(4))
        G.add_edges_from(I)
        if nx.is_connected(G) and not any(nx.triangles(G).values()):
            key="".join(str(a+1) for a in order)
            found.append(key)
            v=paths[key]
            assert sorted(v)==list(range(8)) and v[0]==0 and v[-1]==4
            actual={frozenset(e) for e in zip(v,v[1:])}
            allowed=[(j,4+order[j]) for j in range(4)]+[(1,2),(5,6),(3,7)]
            assert actual=={frozenset(e) for e in allowed}
            for arr in product(range(1,4),repeat=6):
                X=coords(arr[:3]);Y=coords(arr[3:])
                a,b=arr[1],arr[4]
                P=[rng.randrange(1,7) for _ in range(4)]
                def s(i,j):
                    i-=1
                    j-=1
                    assert (i,j) in I
                    return X[j]-X[i]+Y[order[i]]-Y[order[j]]-P[i]-P[j]
                if key=="2413":
                    val=s(1,3)+s(2,4)-2*a
                elif key=="3142":
                    val=s(1,2)+s(3,4)-2*b
                elif key=="3412":
                    val=s(1,3)+s(2,4)-2*a-2*b
                elif key=="4123":
                    val=s(1,2)+s(1,4)-s(1,3)-2*P[2]
                else:
                    val=s(1,4)+s(3,4)-s(2,4)-2*P[1]
                # Expand every section into individual edges with fresh sites.
                H=nx.Graph()
                seqs={}
                def put(u,w,d):
                    mid=[(u,w,k) for k in range(d-1)]
                    row=[u]+mid+[w]
                    nx.add_path(H,row)
                    seqs[u,w]=row
                    seqs[w,u]=row[::-1]
                for i in range(3):
                    put(i,i+1,arr[i])
                    put(4+i,5+i,arr[i+3])
                for i in range(4):
                    put(i,4+order[i],P[i])
                put(3,7,5)
                def read(row):
                    walk=[row[0]]
                    for u,w in zip(row,row[1:]):
                        walk.extend(seqs[u,w][1:])
                    assert nx.is_simple_path(H,walk)
                    return len(walk)-1
                assert read([0,1,2,3,7,6,5,4])-read(v)==val
                stats["expanded four-ear routes"]+=1
    assert sorted(found)==sorted(paths)


def zero_components():
    for n in range(2,9):
        for pi in permutations(range(n)):
            I=inversions(pi)
            if any(pi[i]>pi[j]>pi[k] for i,j,k in combinations(range(n),3)):
                continue
            if any("".join(str(sorted(z).index(t)+1) for t in z)
                   in ("2413","3142","3412","4123","2341") for z in combinations(pi,4)):
                continue
            H=nx.Graph()
            H.add_nodes_from(range(n))
            H.add_edges_from(I)
            for C in nx.connected_components(H):
                assert max(C)-min(C)+1==len(C)<=3
                assert sorted(C)==sorted(pi[i] for i in C)
                stats["surviving pattern components"]+=1
    types=set()
    for pi in [(1,0),(2,0,1),(1,2,0)]:
        n=len(pi)
        for p in product([1,2,4,8],repeat=n):
            if any(p[i]+p[j]!=j-i+pi[i]-pi[j] for i,j in inversions(pi)):
                continue
            if any(j-i+abs(pi[i]-pi[j])+p[i]+p[j] in (4,8,16,32)
                   for i,j in combinations(range(n),2)):
                continue
            types.add((pi,p))
            H=nx.Graph()
            for start in (0,n):
                nx.add_path(H,list(range(start,start+n)))
            for i in range(n):
                nx.add_path(H,[i]+[(i,j) for j in range(p[i]-1)]+[n+pi[i]])
            for i in (0,n-1):
                actual={len(q)-1 for q in nx.all_simple_paths(H,i,n+i)}
                assert {3,5,7}<=actual
                stats["same-end triple turns"]+=3
    assert types=={((2,0,1),(1,2,2)),((1,2,0),(2,2,1))}


def sweep(pi,X,Y,P):
    inv=inversions(pi)
    rows={}
    for i,j in inv:
        d=X[j]-X[i]+Y[pi[i]]-Y[pi[j]]
        s=d-P[i]-P[j]
        if s<0:
            return
        if s>0:
            rows[i,j]=(d,s)
    left=rows.copy()
    chosen=[]
    while left:
        i,j=max(left, key=lambda t:left[t][0])
        chosen.append((i,j))
        for a,b in list(left):
            if b<i or a>j:
                if pi[a]<pi[j] or pi[i]<pi[b]:
                    assert (b<i)==(pi[a]<pi[j])
                    continue
            del left[a,b]
    chosen.sort()
    cost=sum(rows[t][1] for t in chosen)
    assert len(set(z for pair in rows for z in pair))<=8*sum(rows[t][0] for t in chosen)
    if not chosen:
        return
    n=len(pi)
    G=nx.Graph()
    for i in range(n-1):
        G.add_edge(i,i+1,weight=X[i+1]-X[i])
        G.add_edge(n+i,n+i+1,weight=Y[i+1]-Y[i])
    G.add_edge(n-1,2*n-1,weight=9)
    base=G.size(weight="weight")
    for i,j in chosen:
        for k in range(i,j):
            G.remove_edge(k,k+1)
        for k in range(n+pi[j],n+pi[i]):
            G.remove_edge(k,k+1)
        for k in (i,j):
            G.add_edge(k,n+pi[k],weight=P[k])
    path=nx.shortest_path(G,0,n)
    assert nx.is_simple_path(G,path)
    assert nx.path_weight(G,path,weight="weight")==base-cost
    assert G.number_of_edges()==len(path)-1
    stats["positive box selections"]+=1
    if len(chosen)>1:
        stats["joint positive reversals"]+=1


def arithmetic():
    for a,b in product([1,3],repeat=2):
        for t in range((a+b)//2):
            lo=a+b+2*t+2
            hi=3*(a+b)+2*t-2
            assert any(x in range(lo,hi+1,2) for x in [4,8,16,32])
        i,j=(a+1)//2,(b-1)//2
        deltas=[-1]*i+[1]*(i+j)+[-1]*j
        assert sum(deltas)==0
        assert sum(sum(deltas[:k+1]) for k in range(a+b))==j*j-i*i
        assert 4*(j*j-i*i)==b*b-a*a-2*(a+b)
        stats["center transitions"]+=1
    for t in [4,6,8,10,12]:
        for word in product([1,3],repeat=t):
            if word.count(3)>t//2:
                continue
            area=sum(((b-1)//2)**2-((a+1)//2)**2
                     for a,b in zip(word,word[1:]+word[:1]))
            assert area==-sum(word)
            stats["half-integral periods"]+=1
    for D in [32,64,128,256,512,1024]:
        for q in range(1,D//4+1):
            def overlap(a,b,c,d):
                return max(0,min(b,d)-max(a,c))
            values=[overlap(0,q,u,u+D)-overlap(-q,0,u,u+D)
                    for u in range(-2*D,2*D+1)]
            assert sum(v!=0 for v in values)<=4*q
            assert sum(map(abs,values))<=4*q*q
            stats["unshifted price charges"]+=1
    for j in range(5,29):
        ds=[2**t for t in range(5,j+1)]
        for p in range(1,2000):
            v=sum(Fraction(d) if d<2*p else Fraction(p*p,d) for d in ds)
            assert v<=5*min(p,2**j)
            stats["dyadic scale sums"]+=1


if __name__=="__main__":
    assert __debug__
    four_cases()
    zero_components()
    for n in range(3,9):
        for pi in permutations(range(n)):
            # Positive spans for every inversion; ties at consecutive inversions.
            sweep(pi,range(n),range(n),[1]*n)
    arithmetic()
    for key,count in sorted(stats.items()):
        print(key,count)
    print("PASS. Path layouts, induced patterns, joint savings, finite two-shift identities.")
