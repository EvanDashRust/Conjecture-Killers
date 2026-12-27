"""Tiny synthetic checks on local formulas only. Graphs may contain dyadics."""
from itertools import permutations, product


def edges(raw):
    return [tuple(map(int, uv)) for uv in raw.split()]


T = edges('01 12 02')
L = edges('05 06 13 16 24 25 34 36 45')
assert len(L) == 9


def graph(E):
    g = {}
    for a,b in E:
        assert a != b
        g.setdefault(a,set()).add(b)
        g.setdefault(b,set()).add(a)
    return g


def paths(g,a,b):
    stack = [(a,)]
    while stack:
        p = stack.pop()
        if p[-1] == b:
            yield p
        else:
            for v in g[p[-1]]:
                if v not in p:
                    stack.append(p+(v,))


def cycles(g):
    lengths = set()
    for a in g:
        stack = [(a,)]
        while stack:
            p = stack.pop()
            for v in g[p[-1]]:
                if v == a and len(p) >= 3 and p[1] < p[-1]:
                    lengths.add(len(p))
                if v > a and v not in p:
                    stack.append(p + (v,))
    return lengths


def turns(g,a,b):
    return {len(p)-1 for p in paths(g,a,b)}


def join(A,B,pi,w,rung=False):
    # pi,w have domain 1,2 (old spare 0) or 0,1,2 (no spare).
    b = {j:10+j for j in graph(B)}
    E = list(A)
    for i,j in pi.items():
        if w[i] == 0:
            b[j] = i
        elif w[i] == 1:
            E.append((i,b[j]))
        else:
            E.extend([(i,20+i),(20+i,b[j])])
    if rung:
        E.append((21,22))
    E.extend((b[u],b[v]) for u,v in B)
    return graph(E),b


def check_two(A,B,pi,w):
    a,b = graph(A),graph(B)
    c = sum(w.values())
    g,f = join(A,B,pi,w,c==4)
    assert len(g) == len(a)+len(b)+c-2
    assert sorted(v for v in g if len(g[v])==2)==[0,10]
    X,Y = turns(a,1,2),turns(b,1,2)
    expected = cycles(a)|cycles(b)|{x+y+c for x in X for y in Y}
    if c == 4:
        expected |= {x+3 for x in X|Y}
    assert cycles(g) == expected
    predicted = set()
    for i,j in product((1,2),repeat=2):
        if pi[i]!=j and c!=4:
            continue
        r = w[i] if pi[i]==j else 3
        for p in paths(a,0,i):
            for q in paths(b,0,j):
                if set(p)&{f[v] for v in q} != ({i} if r==0 else set()):
                    continue
                predicted.add((p[1],f[q[1]],len(p)+len(q)-2+r))
    actual = {(p[1],p[-2],len(p)-1) for p in paths(g,0,10)}
    assert predicted == actual


def check_three(A,B,pi,w):
    a,b = graph(A),graph(B)
    g,f = join(A,B,pi,w)
    assert len(g) == len(a)+len(b)-3+sum(w.values())
    assert min(map(len,g.values())) >= 2
    assert sum(len(g[x])==2 for x in g)==list(w.values()).count(2)
    expected = cycles(a)|cycles(b)
    for k in pi:
        i,j = sorted(set(pi)-{k})
        for p in paths(a,i,j):
            for q in paths(b,pi[i],pi[j]):
                if w[k]==0 and k in p and pi[k] in q:
                    continue
                total = len(p)+len(q)-2+w[i]+w[j]
                if total >= 3:
                    expected.add(total)
    assert cycles(g)==expected


def strict_deficit(g):
    vertices = sorted(g)
    n = len(vertices)
    bits = [sum(1<<vertices.index(y) for y in g[x]) for x in vertices]
    for mask in range(1,(1<<n)-1):
        score = 0
        rest = mask
        while rest and score < 3:
            bit = rest & -rest
            score += max(0,3-(mask & bits[bit.bit_length()-1]).bit_count())
            rest ^= bit
        if score < 3:
            return False
    return True


def fans():
    simple = graph(T+edges('34 45 35 67 78 68 23 56 19 49 79'))
    assert strict_deficit(simple)
    # In J=K-x a mate lies on every s,t path.
    assert set.intersection(*(set(p[1:-1]) for p in paths(simple,0,8)
                              if 9 not in p)) == {2,3,5,6}
    xy = turns(graph(T),1,2)
    assert cycles(simple)==({3}|{x+y+3 for x in xy for y in xy}
                            |{x+y+z+4 for x in xy for y in xy for z in xy})
    # A and B share a single interface, with the second connector of length two.
    b = {j:(2 if j==0 else j+10) for j in graph(L)}
    start = L+[(b[u],b[v]) for u,v in L]+[(1,30),(30,b[1])]
    with_tail = start + [(b[2],20),(30,21),(20,21),(21,22),(22,20)]
    assert strict_deficit(graph(with_tail))
    replacement = graph(L+[(u+10,v+10) for u,v in L]+[(2,10),(1,11)])
    assert len(replacement)==len(graph(start))<len(graph(with_tail))
    assert cycles(replacement)==cycles(graph(start))


def arithmetic():
    D = {4,8,16,32,64,128,256,512}
    base = lambda p:{p-4,p-2,p-1,p,p+1,2*p+2}
    for c in (0,1,2,4):
        X,Y = base(16),base(128)
        Y |= {128-min(X)-j for j in range(min(c,3))}
        assert not D & {x+y+c for x in X for y in Y}
        for j in range(min(c,3)):
            assert D & {x+y+j for x in X for y in Y}
        if c==4:
            assert not D & {z+3 for z in X|Y}


if __name__=='__main__':
    n2 = n3 = 0
    for A,B in ((L,L),(T,L),(L,T)):
        for perm in permutations((1,2)):
            pi = dict(zip((1,2),perm))
            for prices in ((0,0),(0,1),(1,0),(1,1),(2,2)):
                check_two(A,B,pi,dict(zip((1,2),prices)))
                n2 += 1
        for perm in permutations(range(3)):
            pi = dict(enumerate(perm))
            for prices in product((0,1,2),repeat=3):
                if sum(prices)<=4:
                    check_three(A,B,pi,dict(enumerate(prices)))
                    n3 += 1
    print('Two-link formulas including both prescribed directions:',n2,'passed')
    print('Three-link formulas including privacy:',n3,'passed')
    fans()
    print('Two synthetic fans, strict deficit and equal-price replacement passed')
    arithmetic()
    print('All four abstract price separations passed')
