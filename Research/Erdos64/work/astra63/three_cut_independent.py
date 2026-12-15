"""Independent local interval certificate. Vertex and adjacency formulas are explicit."""
from itertools import product,permutations,combinations
from collections import Counter
SPECTRA=[((0,0),)*3,((1,2),)*3,((2,6),(2,6),(3,6)),((3,14),(3,14),(5,14))]
OPTIONS=sorted(set(p for s in SPECTRA for p in permutations(s)))
D=(4,8,16,32)
def interval(n,*parts):
    return set(range(n+sum(p[0] for p in parts),n+sum(p[1] for p in parts)+1))
def classify(ext):
    for t in (1,2,3):
        for options in permutations(SPECTRA[t]):
            if all(set(range(a,b+1))<=L for (a,b),L in zip(options,ext)):
                return t
    raise AssertionError(ext)
def triangle(c):
    if set(D)&interval(3,*(t[2] for t in c)):
        return
    def endpoint(v,to):
        links=[u for u in range(3) if u!=v]
        return c[v][1-links.index(to)]
    out=[]
    for k in range(3):
        i,j=[v for v in range(3) if v!=k]
        out.append(interval(1,endpoint(i,j),endpoint(j,i)) |
                   interval(2,endpoint(i,k),c[k][2],endpoint(j,k)))
    return classify(out)
def utility(c):
    mid=c[:3]
    u,v=c[3:]
    out=[]
    for k in range(3):
        i,j=[w for w in range(3) if w!=k]
        if set(D)&interval(4,u[k],v[k],mid[i][2],mid[j][2]):
            return
        out.append(interval(2,mid[i][1],u[k],mid[j][1]) |
                   interval(2,mid[i][0],v[k],mid[j][0]) |
                   interval(4,mid[i][1],u[j],mid[k][2],v[i],mid[j][0]) |
                   interval(4,mid[i][0],v[j],mid[k][2],u[i],mid[j][1]))
    return classify(out)
def domino():
    ends=sorted(set(t for p in OPTIONS for t in p))
    # Contract the outer two three-edge paths into independent pair minima/maxima.
    sides=set(tuple(a+b for a,b in zip(x,y)) for x,y in product(ends,repeat=2))
    count=0
    for x,y,p,q in product(sides,sides,OPTIONS,OPTIONS):
        # p,q have arms left, middle, right; end-path sums exclude physical frame edges.
        menus=interval(4,x,p[2],q[2]) | interval(4,y,p[0],q[0]) | interval(6,x,y,p[1],q[1])
        assert set(D)&menus
        count+=1
    return count
if __name__=="__main__":
    for f,n in [(triangle,3),(utility,5)]:
        counts=Counter(f(c) for c in product(OPTIONS,repeat=n))
        print(f.__name__,counts)
    print("all domino price systems hit by 32",domino())
