"""Seeded four-port occupancy controls under edits of directed order."""
from random import Random

def connect(edges):
    out = {}
    for a,b in edges:
        out[a]=b
        out[b]=a
    return out


def score(port_edges,turns):
    # The connector and transition matchings alternate on four distinct
    # labelled ports for each switch. Parallel edges remain distinct.
    other=connect(turns)
    seen=set()
    cycles=[]
    for s in port_edges:
        if s in seen:
            continue
        flow=[]
        u=s
        while u not in seen:
            v=port_edges[u]
            flow.append((u,v))
            seen.update((u,v))
            u=other[v]
        assert u==s
        cycles.append(flow)
    return cycles


def transitions(n,bits):
    return [(4*i+a,4*i+b)
            for i in range(n)
            for a,b in ([(0,2),(1,3)] if bits>>i &1 else [(0,1),(2,3)])]


def links(order):
    result=set()
    for a,b in zip(order,order[1:]+order[:1]):
        result.add(tuple(sorted((a[1],b[0]))))
    return result


def run(seed=6681):
    rng=Random(seed)
    full=edits=dual=0
    for n in range(1,12):
        for _ in range(120):
            order=[(2*i,2*i+1) for i in range(2*n)]
            rng.shuffle(order)
            order=[t if rng.randrange(2) else t[::-1] for t in order]
            first=links(order)
            c=connect(first)
            assert len(score(c,transitions(n,0)))==1
            cycles=score(c,transitions(n,(1<<n)-1))
            r=n+1-len(cycles)
            assert 0<=r<=n
            assert sum(len(row)-2 for row in cycles)==2*r-2
            if n>=2:
                for row in cycles:
                    if len(row)==2:
                        assert all(u//4 != v//4 for u,v in row)
                        dual+=1
            if n<=7:
                counts={bits.bit_count() for bits in range(1<<n)
                        if len(score(c,transitions(n,bits)))==1}
                assert max(counts)==r and set(range(0,r+1,2))<=counts
                full+=1

            for _ in range(6):
                i,j=sorted(rng.sample(range(2*n+1),2))
                new=order[:i]+[row[::-1] for row in order[i:j][::-1]]+order[j:]
                second=links(new)
                m=len(first ^ second)
                assert m<=4
                keep=(1<<n)-1
                for t in rng.sample(range(n),rng.randrange(n+1)):
                    keep ^= 1<<t
                rnew=keep.bit_count()+1-len(score(connect(second),transitions(n,keep)))
                assert rnew>=r-2*(n-keep.bit_count())-m
                edits+=1
    print("full count tests",full,"edit tests",edits,"double connectors",dual)


if __name__=="__main__":
    assert __debug__
    run()
