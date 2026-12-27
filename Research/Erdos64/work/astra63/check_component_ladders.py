"""Finite controls on the two-spare resolution, component coloring and clipping.
The incidence and exterior pairings are formal tests, independent of graph size.
"""

from itertools import product,combinations


def pairings(T):
    if not T:
        yield ()
        return
    for j,b in enumerate(T[1:],1):
        for rest in pairings(T[1:j]+T[j+1:]):
            yield ((T[0],b),)+rest


def edge_set(xs):
    return {frozenset(p) for p in xs}


def single_cycle(N,M):
    E=edge_set(N)|edge_set(M)
    if len(E)!=6:return False
    S={0}
    while True:
        T=S.union(*[e for e in E if S&e])
        if T==S:return len(S)==6
        S=T


def ladder_modes(x0,x1,R):
    # tips 0,1 on X, 3,2 on Y. Red records A and B have connector
    # portions x0 and x1 to X, with the complementary portions to Y.
    # Blue spares have price R. The first spare precedes A and B.
    y0,y1=R-x0,R-x1
    return [
        (((0,4),(1,5),(2,3)),x0+x1),
        (((0,1),(2,5),(3,4)),y0+y1),
        (((0,3),(1,4),(2,5)),R+x0+y1),
        (((0,3),(1,5),(2,4)),R+x1+y0),
        (((1,2),(0,4),(3,5)),R+x0+y1),
        (((1,2),(0,5),(3,4)),R+x1+y0),
    ]


def resolve():
    tests=0
    for R in range(2,21):
        for xs in product(range(1,R),repeat=2):
            modes=ladder_modes(*xs,R)
            for N in pairings(tuple(range(6))):
                assert any(price>=R and single_cycle(N,M) for M,price in modes)
                tests+=1
    print("two-spare exterior/price tests",tests)


def color():
    # All possible overlaps of the four required blue components.
    cases=0
    for colors in product(range(4),repeat=4):
        if colors[0]==colors[1] or colors[2]==colors[3]:continue
        have=0
        for bits in product((False,True),repeat=5):
            if bits[-1] and all(not bits[x] for x in colors):
                have+=1
        assert have>=1
        cases+=1
    print("local color-overlap cases",cases)


def brackets():
    # Each neighboring rung alone beats both bin gaps. Test all positions
    # for an extra X contact reached from the middle rung's Y end.
    count=0
    X=range(10)
    for xs in combinations(X,3):
        for ys in combinations(X,3):
            y=ys[::-1]
            for i in X:
                possible=all((i-xs[j])*(y[1]-y[j])<=0 for j in (0,2))
                assert possible==(xs[0]<=i<=xs[2])
                count+=1
    print("literal tip bracket comparisons",count)


def clipping():
    # Distinct local endpoints 0 and n. A route from another anchor a
    # joins the middle at depth j at positive cost c. The two endpoint
    # spans cannot both pay the two direct prices.
    cases=0
    for n in range(8,26):
        for t in range(1,n//4+1):
            for span in (n,n+1,n+2):
                for a in range(-t,span+t+1):
                    if a in (0,span) or min(abs(a),abs(span-a))>t:continue
                    for j in range(2*t,n-2*t+1):
                        for c in (1,4,20):
                            assert j+c>abs(a) or n-j+c>abs(span-a)
                            cases+=1
    print("clipped-link price contradictions",cases)


if __name__=="__main__":
    assert __debug__
    resolve()
    color()
    brackets()
    clipping()
