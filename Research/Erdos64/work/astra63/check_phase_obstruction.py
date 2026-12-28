"""Independent graph controls for the phase and nested-ladder obstructions.
Bare links of the phase fixture are contracted only along degree-two chains.
"""
from itertools import combinations, product


def add(G, u, v):
    assert u!=v and not (G[u] >> v & 1)
    G[u] |= 1<<v
    G[v] |= 1<<u


def visits(mask):
    while mask:
        step = mask & -mask
        yield step.bit_length()-1
        mask ^= step


def cycles(G):
    for a in range(len(G)):
        allowed = ((1 << len(G))-1) ^ ((2 << a)-1)
        stack = [((a,), 1<<a)]
        while stack:
            seq, used = stack.pop()
            x = seq[-1]
            if len(seq)>=3 and (G[x] >> a & 1) and seq[1]<x:
                yield seq
            for y in visits(G[x] & allowed & ~used):
                stack.append((seq+(y,),used | (1<<y)))


def weighted_checks():
    tests = cases = 0
    for n in range(3,14):
        G = [0]*(n+2)
        # u=0 and v=1, remaining vertices are the first sites.
        for i in range(2,n+2):
            add(G,0,i)
            add(G,1,i)
            if i>2:
                add(G,i-1,i)
        for P in (16, 1<<24, 1<<63, 1<<145):
            found = 0
            for seq in cycles(G):
                cases += 1
                minimum = upper = length = uses = 0
                for x,y in zip(seq,seq[1:]+seq[:1]):
                    if 0 in (x,y):
                        length += 1
                        minimum += 1
                        upper += 1
                    elif 1 in (x,y):
                        length += 6
                        minimum += P+1
                        upper += 2*P-2
                        uses += 1
                    else:
                        length += 2*P
                        minimum += 2*P
                        upper += 2*P
                found = max(found, length)
                assert uses in (0,2)
                assert uses or 0 in seq
                for flags in product(range(2),repeat=uses):
                    lo = minimum + 2*P*sum(flags)
                    hi = upper + 2*P*sum(flags)
                    assert (1 << (lo-1).bit_length()) > hi
                    tests += 1
            assert found == 2*P*(n-1)+12
    print("compressed cycles",cases,"intervals checked",tests)


def block(r,d):
    n = r*(d+3)
    G = [0]*n
    for i in range(2*r-1):
        add(G,i,i+1)
    targets, hub_tips = [], []
    for i in range(r):
        a,b = i,2*r-1-i
        begin = 2*r+i*(d+1)
        w = begin+d
        add(G,a,begin)
        add(G,b,w)
        for j in range(d):
            add(G,begin+j,w)
            if j:
                add(G,begin+j-1,begin+j)
        targets.append(w)
        hub_tips.append(w-1)
    return G,targets,hub_tips


def core_check():
    cuts = paths = graphs = 0
    for r in range(2,6):
        for d in range(4,7):
            B,T,Z = block(r,d)
            endpoints = (0,2*r-1)
            target = sum(1 << v for v in T)
            stack = [(0,1)]
            cov = 0
            while stack:
                a,S = stack.pop()
                if a == endpoints[1]:
                    assert (S&target).bit_count()<=1
                    cov |= S
                    paths += 1
                else:
                    for v in visits(B[a]&~S):
                        stack.append((v,S | 1<<v))
            assert cov == (1<<len(B))-1
            # Build the full r-block fixture, with final s,t,z.
            G = [0]*(r*len(B)+3)
            s,t,z = range(len(G)-3,len(G))
            prev = s
            for j in range(r):
                off = j*len(B)
                for i,row in enumerate(B):
                    G[off+i] = row << off
                add(G,prev,off)
                prev = off+endpoints[1]
                for v in Z:
                    add(G,z,off+v)
            add(G,prev,t)
            for x in (s,t):
                add(G,z,x)
            V = (1<<len(G))-1
            remaining = V
            while remaining:
                take = next(v for v in visits(remaining) if
                            (G[v]&remaining).bit_count()<=2)
                remaining ^= 1<<take
            assert all(G[v].bit_count()>=3 for v in range(s))
            assert G[s].bit_count()==G[t].bit_count()==2
            seen=1<<z
            for _ in range(4):
                for v in visits(seen):
                    seen |= G[v]
            assert seen==V
            add(G,s,t)
            for i,j in combinations(range(len(G)),2):
                avail = V ^ (1<<i) ^ (1<<j)
                seen = avail & -avail
                todo = seen
                while todo:
                    b = todo & -todo
                    todo ^= b
                    v = b.bit_length()-1
                    todo |= G[v] & avail & ~seen
                    seen |= todo
                assert seen == avail
                cuts += 1
            graphs += 1
    print("hub models",graphs,"two-site cuts",cuts,"through paths",paths)


if __name__ == "__main__":
    assert __debug__
    weighted_checks()
    core_check()
    print("The phase model is numerical, and the topology fixtures admit dyadics.")
