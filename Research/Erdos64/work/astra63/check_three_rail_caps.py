"""Five aligned tripods on three rails. Python 3 with assertions."""
from itertools import product,permutations
from random import Random
from math import gcd

def matchings(S):
    if not S:yield ();return
    for j in range(1,len(S)):
        for rest in matchings(S[1:j]+S[j+1:]):
            yield ((S[0],S[j]),)+rest

def step(layer,left,right):
    path=[(layer,left)]
    if left!=right:
        path.extend(((layer,3),(layer,right)))
    return path

def layout(p,q,r,s):
    return [step(0,*(i for i in range(3) if i!=p)),
            step(4,*(i for i in range(3) if i!=q)),
            [(0,p)]+step(1,p,r)+step(2,r,s)+step(3,s,q)+[(4,q)]]

def test_layout():
    ports=tuple(product((0,4),range(3)))
    hits=[]
    for M in matchings(ports):
        valid=0
        for p,q in product(range(3),repeat=2):
            for r,s in product(range(3),repeat=2):
                tracks=layout(p,q,r,s)
                vertices=sum(tracks,[])
                assert len(vertices)==len(set(vertices))
                g={w:[] for w in vertices}
                for x,y in list(M)+[e for t in tracks for e in zip(t,t[1:])]:
                    g[x].append(y)
                    g[y].append(x)
                assert all(len(g[v])==2 for v in g)
                v=ports[0]
                reached=set()
                while v not in reached:
                    last=v
                    reached.add(v)
                    a,b=g[v]
                    v=a if a not in reached else b
                connected=(len(reached)==len(g))
                if r==s==0:
                    ok=connected
                    valid+=int(ok)
                assert connected==ok
        assert valid
        hits.append(valid)
    assert len(hits)==15
    print('exterior pairings',len(hits),'valid choices',sorted(hits),'physical layouts',sum(hits)*9)

def test_prices():
    rng=Random(6426)
    tested=units=corrections=0
    for a in product(range(1,8),repeat=3):
        for _ in range(36):
            L=[rng.randrange(80) for _ in range(3)]
            R=[rng.randrange(80) for _ in range(3)]
            if all(x%2==0 for x in a) and _<12:
                L=[v-v%4+c%4 for v,c in zip(L,a)]
                R=[v-v%4+c%4 for v,c in zip(R,a)]
            M={(i,j):L[i]+R[j]+(a[i]+a[j] if i!=j else 0)
               for i,j in product(range(3),repeat=2)}
            g=gcd(*(v-M[0,0] for v in M.values()))
            for i,j,k in permutations(range(3)):
                assert M[i,j]-M[i,i]+M[k,i]-M[k,j]==2*a[i]
                tested+=1
                if a[i]==1:
                    assert g in (1,2)
                    units+=1
                if a[i]==2 and g==4:
                    for A in [L,R]:
                        truncated=[A[i]+1,A[j]+a[j]+1]
                        assert {(x+y)%4 for x in truncated for y in [0,1]}==set(range(4))
                        corrections+=1
    assert corrections
    print('identities',tested,'unit relations',units,'step-four corrections',corrections)

if __name__=='__main__':
    assert __debug__
    test_layout()
    test_prices()
