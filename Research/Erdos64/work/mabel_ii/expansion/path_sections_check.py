"""Finite checks for path_sections.md. Requires Python with networkx.

The tiny graphs test real replacements at every usable port choice. Long
instances of the ladder calculation below use their exact combinatorial
edge coordinates, not enumeration of paths of exponential count.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx

stats=Counter()
rng=Random(64104)


def circumference(G):
    c=3
    for a,b in G.edges:
        c=max(c,max(len(p) for p in nx.all_simple_paths(G,a,b)))
    return c


def edges(path):
    return [tuple(sorted(uv)) for uv in zip(path,path[1:])]


def transition(P,E,S,c):
    idx=[e in E for e in edges(P)]
    assert idx==sorted(idx,reverse=True)
    r=sum(idx)
    visits=[i for i,v in enumerate(P) if v in S]
    assert P[r] in S and visits[-1]-visits[0]<=c
    assert r in (visits[0],visits[-1])
    stats['transitions']+=1
    stats['both visits']+=len(visits)==2
    return r,visits[0],visits[-1]


def connected_names(E):
    V=set(sum(list(E),()))
    if not V:return set()
    Z={min(V)}
    while True:
        W=Z | {b for uv in E for b in uv if Z.intersection(uv)}
        if W==Z:return Z if Z==V else set()
        Z=W


def atlas():
    for G in nx.graph_atlas_g():
        if len(G)<4 or len(G)>6 or G.number_of_edges()>8 or not nx.is_connected(G):
            continue
        c=circumference(G)
        EE=list(sorted(edges((a,b))[0] for a,b in G.edges))
        V=set(G)
        cuts=[]
        for mask in range(1,(1<<len(EE))-1):
            E={e for i,e in enumerate(EE) if mask>>i&1}
            A=connected_names(E)
            B=connected_names(set(EE)-E)
            if not A or not B:continue
            S=A&B
            if len(S)<=2 and A-B and B-A:cuts.append((E,S,A-B,B-A))
        for s,t in combinations(G,2):
            walks=list(nx.all_simple_paths(G,s,t))
            P=max(walks,key=len)
            Q=min(walks,key=len)
            parts=[]
            for E,S,A,B in cuts:
                if s not in A or t not in B:continue
                for W in walks:
                    if W not in (P,Q):transition(W,E,S,c)
                parts.append((E,S,transition(P,E,S,c),transition(Q,E,S,c)))
            for first,second in combinations(parts,2):
                if not first[0]<second[0]:continue
                E,X,(i,x,_),(a,v,_)=first
                F,Y,(j,_,y),(b,_,w)=second
                stats['paired cuts']+=1
                assert i<=j and a<=b
                if X&Y:
                    assert j-i<=2*c
                    stats['common separator site']+=1
                    continue
                H=nx.Graph()
                H.add_edges_from(F-E)
                assert X|Y <= set(H)
                if not nx.is_connected(H):
                    assert j-i<=c
                    stats['disconnected strip']+=1
                    continue
                for r,u in product(X,Y):
                    assert nx.shortest_path_length(H,r,u)<=j-i+2*c
                assert b-a<=j-i+2*c
                for R in nx.all_simple_paths(H,P[x],P[y]):
                    path=P[:x]+R+P[y+1:]
                    assert nx.is_simple_path(G,path) and len(path)<=len(P)
                    stats['all actual extensions']+=1
                R=nx.shortest_path(H,P[x],Q[w])
                path=P[:x]+R+Q[w+1:]
                assert nx.is_simple_path(G,path)
                assert i+len(Q)-1-b-2*c<=len(path)-1<=j+len(Q)-1-b+2*c
                if nx.is_biconnected(G):stats['biconnected changes']+=1
                stats['prefix to cheapest']+=1


def ladders():
    # Two tracks, rungs of k edges at all k+1 stations.
    # A simple cycle uses exactly two rungs. The zigzag uses all of them.
    # Cut just before rung i, with earlier track steps assigned to the left.
    for k in [2000,5000,8100,9900,16000,24000,48000]:
        c=4*k
        p=(k+1)*k+k
        step=k+1
        assert (p-k)//step==k
        cuts=[5,k//5,k//2,3*k//4,k-4]
        for i,j in combinations(cuts,2):
            if j-i<=140:continue
            a,b=i+20,j-20
            assert (j-i)*step>30*c
            assert 4*c<=(a-i)*step<=7*c and 4*c<=(j-b)*step<=7*c
            for start,end in product([0,1],repeat=2):
                # switch once on the left and once on the right if necessary
                stay=(b-a+1)*k+j-i
                extra=(int(start!=a%2)+int(end!=(b+1)%2))*k
                through=stay+extra
                assert (j-i)*step-16*c<=through<=(j-i)*step+2*c
                assert j-i+(start!=end)*k<=(j-i)*step+2*c
                stats["long strips at every orientation"]+=1
        for ii in range(1,len(cuts)-1):
            # Real prefix then stay on the chosen track or switch to match.
            i,j=cuts[ii:ii+2]
            for final in [0,1]:
                d=k+int(final!=0)*k
                z=i*step+(j-i)+k*(final!=i%2)+(k-j)
                assert d<=z<=p
                assert i*step+d-j-2*c<=z<=j*step+d-j+2*c
                stats["large ladder changes"]+=1


def concatenations():
    # Explicit independent sections on an asymmetric chain of two-tracks.
    for n in range(3,11):
        G=nx.Graph()
        for i in range(2*n+1):
            x,y=2*i,2*i+1
            nx.add_path(G,[x,4*n+2+i,y])
            if i<2*n:G.add_edges_from([(x,x+2),(y,y+2)])
        for i in range(n):
            for j in range(i+1,n+1):
                for bit in range(2):
                    # One gap on each side. A segment with fixed first/last
                    # hits may have its inward horizontal step on either track.
                    left=4*i+bit
                    right=4*j+bit
                    mid=4*n+2
                    alt1=list(range(left,right+1,2))
                    alt2=[left,mid+2*i]+list(range(4*i+1-bit,4*j+2-bit,2))+[mid+2*j,right]
                    for alt in [alt1,alt2]:
                        path=list(range(bit,left,2))+alt+list(range(right+2,4*n+1+bit,2))
                        assert nx.is_simple_path(G,path)
                        stats["actual turn choices"]+=1
        for opts in product([0,1],repeat=n):
            P=[0]
            for i,f in enumerate(opts):
                a=4*i
                if f:P.extend([4*n+2+2*i,a+1,a+3,4*n+3+2*i,a+2])
                else:P.append(a+2)
                P.append(a+4)
            assert nx.is_simple_path(G,P)
            assert len(P)-1==2*n+4*sum(opts)
            stats["independent actual paths"]+=1


def overlap():
    # Exact inequalities at the two-sided interpolating cap.
    for c in (3,8,100,10000):
        T=10000*(c+1)
        for _ in range(600):
            i=rng.randint(10,10000)
            a=(2*i+1)*T+rng.randint(10*c,13*c)
            b=(2*i+1)*T+rng.randint(50*c,53*c)
            aa=(2*i+3)*T+rng.randint(10*c,13*c)
            bb=(2*i+3)*T+rng.randint(50*c,53*c)
            for change in (0,bb-b+2*c):
                for old,new in product((a-2*c,b+2*c),(aa-2*c,bb+2*c)):
                    assert abs(new-old-change)<8*T
                    stats["moving interface inequalities"]+=1
    for g in range(1,51):
        S=set(range(g+1))
        for t in range(1,2*g+2):
            step=rng.randrange(1,g+1)
            S={s+step*i for s in S for i in range(3)}
            assert len(S)==1+max(S)
            stats["reserved interval additions"]+=1


if __name__=="__main__":
    atlas()
    ladders()
    concatenations()
    overlap()
    for key in sorted(stats):
        print(key,stats[key])
