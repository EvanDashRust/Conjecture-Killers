"""Exact four-jump and hub parity controls on formal and physical instances."""
from collections import Counter
from itertools import combinations,product
from random import Random

rng=Random(641090)
counts=Counter()


def junctions(n,ch):
    # A side is (-1) at the left and (+1) at the right of a junction.
    # A segment runs from (j,+1) to (j+1,-1).
    sides=[(i,d) for i in range(n) for d in (-1,1) if 0<=i+d<n]
    total=0
    both=False
    for mask in range(1<<len(sides)):
        ports=[[] for _ in range(n)]
        for j,(i,d) in enumerate(sides):
            z=ch[j] if (mask>>j)&1 else i
            ports[z].append(j)
        if len(ports[0])!=1 or len(ports[-1])!=1 or any(
                len(e)!=2 for e in ports[1:-1]):
            continue
        # Connect consecutive segment ends, then the two assigned ends at each joint.
        w={}
        for p in ports[1:-1]:
            w[p[0]]=p[1]
            w[p[1]]=p[0]
        j=ports[0][0]
        steps=0
        while True:
            j ^= 1
            steps+=1
            if j==ports[-1][0]:
                break
            j=w[j]
            assert steps<=n
        if steps!=n-1:
            continue
        total+=1
        if mask:
            counts["new spanning paths"]+=1
            assert 0<mask.bit_count()<=2*n-2
            both |= any(all((mask>>i)&1 for i in p) for p in ports[1:-1])
    assert total>0 and total%2==0
    counts["even junction systems"]+=1
    counts["two new arms at a hub"]+=both
    return total


def checks():
    for n in range(2,5):
        choices=[[u for u in range(n) if u!=i] for i in range(n)
                 for d in (-1,1) if 0<=i+d<n]
        for ch in product(*choices):
            junctions(n,ch)
    for n in (5,6,7):
        for _ in range(100):
            ch=[rng.choice([u for u in range(n) if u!=i]) for i in range(n)
                for d in (-1,1) if 0<=i+d<n]
            junctions(n,ch)
    assert junctions(3,[1,2,0,1])==2


def wire():
    # Each path is represented by its actual vertices. Each ear gets a separate interior.
    for a,A,b,B,c,C,d,D in combinations(range(1,17),8):
        jumps=[(a,C),(d,B),(c,A),(b,D)]
        sizes=[rng.randint(1,4) for _ in jumps]
        path=list(range(a+1))
        for i,(x,y) in enumerate(jumps):
            assert path[-1]==x
            path.extend(range(100+10*i,100+10*i+sizes[i]-1))
            end=[d,c,b,17][i]
            path.extend(range(y,end+1))
        assert len(set(path))==len(path)
        saving=(A-a)+(B-b)+(C-c)+(D-d)-sum(sizes)
        assert len(path)-1==17-saving
        counts["four-jump paths"]+=1
        counts["positive savings"]+=int(saving>0)


def hit_graph():
    # Arcs may collide across the two groups. Equal-group intersections are prohibited.
    for p in product(range(-1,4),repeat=4):
        if len({i for i in p if i>=0})!=sum(i>=0 for i in p):
            continue
        for a in combinations(range(4),2):
            b=set(range(4))-{p[i] for i in a}
            assert len(b)>=2
            counts["private two by two choices"]+=1


if __name__=='__main__':
    checks()
    wire()
    hit_graph()
    for k in sorted(counts):
        print(k,counts[k])
