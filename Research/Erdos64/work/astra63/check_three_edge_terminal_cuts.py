"""Local contraction, entropy and fixed-price checks for three_edge_terminal_cuts."""
from collections import Counter
from itertools import product
from random import Random

def test(rng,C):
    # F denotes a fixed vertex, H one in the second palette,
    # U one in neither. The three internal roles are u,z,v.
    for statuses in product("FHU",repeat=3):
        for _ in range(200):
            u,z,v=statuses
            owners={0:0,4:4}
            fixed={0,4}
            for j in (1,3):
                if statuses[j-1]=="F":
                    owners[j]=j
                    fixed.add(j)
                else:
                    owners[j]=0 if j==1 else 4
            if z in "FH":
                owners[2]=2
                fixed.add(2)
            else:
                owners[2]=owners[1]
            H={s:set() for s in fixed}
            for i in range(4):
                a,b=owners[i],owners[i+1]
                if a!=b:
                    H[a].add(b)
                    H[b].add(a)
            seen={0}
            stack=[0]
            for x in stack:
                for y in H[x]-seen:
                    seen.add(y)
                    stack.append(y)
            assert 4 in seen
            C["targeted_roles"]+=1

    # On degree-two orientations, incoming direct terminals
    # and unavailable outgoing choices cost the asserted ranks.
    for _ in range(500):
        n=rng.randrange(20,70)
        W=set(rng.sample(range(n),n//4))
        E=[set(rng.sample(range(i+1,n),min(2,n-i-1))) for i in range(n)]
        adj=[set(row) for row in E]
        for i,row in enumerate(E):
            for j in row:
                adj[j].add(i)
        H={i for i in range(n) if i not in W and len(adj[i]&W)>=3}
        early=set().union(*(E[i] for i in W))-W
        assert H<=early and len(early)<=2*len(W)
        visited=set()
        for z in set(range(n))-W:
            lost=set()
            for u in adj[z]-W-early:
                if u in E[z]:
                    lost|=adj[u]&W
                else:
                    for w in adj[u]&W:
                        assert E[u]=={z,w}
                        assert u not in visited
                        visited.add(u)
                        C["private_arms"]+=1
            assert len(lost)<=4
        C["orientations"]+=1

def main():
    C=Counter()
    test(Random(64111),C)
    for d,e,r in product(range(2,129),[1,2],range(1,150)):
        p=1<<(d*r*max(4,d+1)-1).bit_length()
        s=p//(d*r)
        s-=s%e
        assert 4<=s<2*max(4,d+1)
        cost=p-d*r*s
        assert 0<=cost<e*d*r<=e*r*s and cost%e==0
        C["clique_turns"]+=1
    for key in sorted(C):
        print(key,C[key])

if __name__=="__main__":
    main()
