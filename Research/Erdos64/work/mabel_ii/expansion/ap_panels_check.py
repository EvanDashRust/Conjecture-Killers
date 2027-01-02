"""Small checks for separate interval choices and one fixed entry to a fan."""
from itertools import combinations,product
from fractions import Fraction as F
import networkx as nx


def presampled():
    tests=0
    for counts in product(range(1,4),repeat=4):
        for i,j,k in product(range(4),repeat=3):
            if i in (j,k):
                continue
            hits=total=0
            for red in range(16):
                for chosen in product(*(range(v) for v in counts)):
                    total+=1
                    if chosen[i]!=counts[i]-1:continue
                    if red>>i&1 and not(red>>j&1) and not(red>>k&1):
                        hits+=1
            assert hits*counts[i]*(4 if j==k else 8)==total
            tests+=1
    return tests


def fans():
    two=one=both=0
    for G in nx.graph_atlas_g():
        n=len(G)
        if not 3<=n<=5 or not nx.is_connected(G):
            continue
        for c in G:
            H=G.copy()
            H.remove_node(c)
            for a,b in combinations(G,2):
                for x,y in [(a,b),(a,c),(c,b),(c,c)]:
                    routes=lambda v:[[c]] if v==c else list(nx.all_simple_paths(G,c,v))
                    paths=[(p,q) for p,q in product(routes(x),routes(y))
                           if not (set(p[1:])&set(q[1:]))]
                    if not paths:continue
                    # Last incidences into separate target sites are fixed.
                    least=min(len(p)+len(q) for p,q in paths)
                    desired={x,y}-{c}
                    if not desired:
                        both+=1
                        assert least==2
                        continue
                    arms=[]
                    for s in G[c]:
                        for w in desired:
                            if w==s:arms.append([s])
                            else:arms.extend(nx.all_simple_paths(H,s,w))
                    if len(desired)==1:
                        one+=1
                        assert min(map(len,arms))+2==least
                    else:
                        two+=1
                        assert min(len(p)+len(q) for p,q in combinations(arms,2)
                                   if not set(p)&set(q))+2==least
    return two,one,both


def parameters():
    count=0
    for a,b in product(range(1,61),repeat=2):
        eta,nu=F(1,a+1),F(1,b+1)
        d=min(eta,nu,F(1,2))/8
        t=d/100
        gamma=t/4
        assert gamma<t<d/10
        assert t-gamma>t/2 and d/10-t>t/2
        assert d-gamma-t>t/2 and 1-gamma-2*t>t/2
        assert 1-2*d+5*d/10<1-d and 2*d<nu
        assert d-gamma>t/2
        count+=1
    return count


if __name__=="__main__":
    print("single interval and color tests",presampled())
    print("rank two, one direct end, both direct",*fans())
    print("price, panel and cut exponent checks",parameters())
