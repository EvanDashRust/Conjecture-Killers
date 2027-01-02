"""Exact interval description of the Level 4 family in SaturatedRepairs.md.

Order and all prices can be much greater than the size of the input.
No degree comparison is made on this graph.
"""
from itertools import combinations
import argparse
import json
import networkx as nx


def pow2(n):
    return 1 << ((n-1).bit_length())


def power_in(a,b):
    return pow2(max(4,a))<=b


def singles(a):
    return [(t,t) for t in a]


def model(k,cap,menus,minimum=1,ratio=1):
    """Gate names are 1..k. menus[i,j] lists actual connector lengths."""
    assert k>=2 and cap>=4
    m=pow2(max(minimum,2**14*(cap+5)*(k+1)))
    P=2*m
    U=pow2(max(8*(m<<(k+1)),m*ratio))
    off={i:32*(cap+5)*(k+1+i) for i in range(1,k+1)}
    rows={}
    for j in range(1,k+1):
        a=[(m,m+2),(P+off[j],P+off[j])]
        for i in range(1,j):
            a+=singles(P-off[i]-d for d in range(-4,cap+1)
                       if d not in menus[i,j])
        q=m<<(j+1)
        a.append((q-cap,q+4))
        rows[j]=dict(early=a,padding=U//2,repeat=U//100,final=(U,U+U//8))
    return rows


def menu(d):
    a=d["padding"]
    return [*d["early"],(a,a),d["final"]]


def core(n):
    assert n>=5 and n&(n-1)
    return {(i,j):{j-i,n+i-j} for i,j in combinations(range(1,n),2)}


def check_arm(row):
    """All internal cycles apart from triangles, batching the equal padding."""
    early=row["early"]
    a,k=row["padding"],row["repeat"]
    v,w=row["final"]
    for j,(p,q) in enumerate(early):
        assert p-2*(j+1)>=2*(q-p)+2
        for r,s in early[j+1:]+[(a,a),(v,w)]:
            assert not power_in(p+r-4*(j+1),q+s-4*(j+1))
    assert v-2*(len(early)+k+1)>=2*(w-v)+2
    assert a-2*(len(early)+k)>=3
    # Test a containing interval for every choice of first padding index.
    assert not power_in(2*a-4*(len(early)+k),2*a-4*(len(early)+1))
    assert not power_in(a+v-4*(len(early)+k),a+w-4*(len(early)+1))


def realize(records):
    """Expand a finite ordered list of cross-path intervals into literal edges.

    The full family has extremely large unit-edge expansions. Pass just
    the desired explicit record list here, with repetitions as needed.
    """
    g=nx.Graph()
    left,right=0,1
    fresh=2
    for j,(a,b) in enumerate(records):
        k=b-a
        length=a-2*(j+1)
        assert k>=0 and length>=2*k+2
        path=list(range(fresh,fresh+length+1))
        fresh+=length+1
        nx.add_path(g,[left,*path,right])
        for i in range(k):
            g.add_edges_from([(path[2*i+1],fresh),(path[2*i+2],fresh)])
            fresh+=1
        left,right=path[0],path[-1]
    return g


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cycle",type=int,default=9)
    p.add_argument("--cap",type=int)
    p.add_argument("--ratio",type=int,default=1000000)
    a=p.parse_args()
    n=a.cycle
    b=n+4 if a.cap is None else a.cap
    assert b>=n+4
    arms=model(n-1,b,core(n),ratio=a.ratio)
    for arm in arms.values():
        check_arm(arm)
    print(json.dumps(arms,indent=2))
