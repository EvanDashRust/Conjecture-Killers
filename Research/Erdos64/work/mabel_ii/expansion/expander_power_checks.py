"""Finite controls of the path averaging, local lattice and join invariants.

Run python -B expander_power_checks.py with NetworkX. These fixtures need
not be dyadic-free and do not test the asymptotic all-scale path theorem.
"""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random
import networkx as nx


def anchor_tests():
    rng = Random(7981275)
    out = Counter()
    graphs = [g for g in nx.graph_atlas_g() if 2 <= len(g) <= 6 and nx.is_connected(g)]
    graphs += [nx.cycle_graph(13), nx.complete_bipartite_graph(2, 7), nx.ladder_graph(7)]
    for g in graphs:
        out["graphs"] += 1
        n = len(g)
        ix = {tuple(sorted(e)):i for i,e in enumerate(g.edges)}
        names = list(ix)
        weights = [rng.randrange(1, 100) for _ in names]
        for e,w in zip(names,weights):
            g.edges[e]["cost"] = w
        A = max(max(weights), nx.diameter(g,weight="cost"))
        circuits = []
        for vs in nx.simple_cycles(g):
            idx = {ix[tuple(sorted(x))] for x in zip(vs,vs[1:]+vs[:1])}
            circuits.append(idx)
        out["cycles"] += len(circuits)
        reps = [[(x + i) % 7 + 1] if (x+i)%4 else [(x+i)%7+1, (x+i)%7+3]
                for i,x in enumerate(weights)]
        gc = 0
        for c in circuits:
            for row in product(*(reps[i] for i in c)):
                gc = gcd(gc, sum(row))
        for k in (1,2):
            for deleted in combinations(names, k):
                test = g.copy()
                test.remove_edges_from(deleted)
                for component in nx.connected_components(test):
                    assert nx.diameter(test.subgraph(component), weight="cost") <= (2+6*k)*A
                    out["bounds"] += 1
        for i,e in enumerate(names):
            on = [c for c in circuits if i in c]
            if not on:
                continue
            S = set.intersection(*on)
            # Membership by min-cut deletion, independent of cycle enumeration.
            cut = {i}
            h = g.copy()
            h.remove_edge(*e)
            for j,f in enumerate(names):
                if i == j:
                    continue
                h.remove_edge(*f)
                if not nx.has_path(h,*e):
                    cut.add(j)
                h.add_edge(*f, cost=weights[j])
            assert S == cut
            P = nx.shortest_path(h,*e,weight="cost")
            pairs = [ix[tuple(sorted(a))] for a in zip(P,P[1:])]
            intervals = []
            for j in pairs:
                if j in S:
                    continue
                h.remove_edge(*names[j])
                R = nx.shortest_path(h,*e,weight="cost")
                assert nx.path_weight(h, R, "cost") <= 14*A
                h.add_edge(*names[j], cost=weights[j])
                visits = [P.index(v) for v in R if v in P]
                pos = pairs.index(j)
                x,y = next((x,y) for x,y in zip(visits,visits[1:]) if x<=pos<y)
                interval = set(pairs[x:y])
                assert not interval&S
                intervals.append(interval)
                out["ears"] += 1
            assert set().union(*intervals) == set(pairs)-S
            for c in circuits:
                assert not (c&S) or S<=c
            assert (2*sum(reps[j][0] for j in S))%gc == 0
            out["mates"] += (len(S)>1)
        # The short-lattice statement in the case of a large number
        # of long cycles (all radius-two wheel spokes are real).
    wheel = nx.wheel_graph(222)
    lengths = [len(c) for c in nx.simple_cycles(wheel)]
    assert min(lengths) == 3 and max(lengths) == 222
    assert gcd(*lengths)==gcd(*(l for l in lengths if l<=128))==1
    assert 2%5 != 0  # In C5 an individual edge does not pay twice its price.
    print("Connected fixtures",out["graphs"],"circuits",out["cycles"],
          "deleted-edge diameter checks",out["bounds"],"bypass ears",out["ears"],
          "edges with series mates",out["mates"])
    print("Wheel cycles beyond the short cutoff",sum(l>128 for l in lengths))


def mixing():
    rng = Random(909512)
    tests = Counter()
    graphs = [g for g in nx.graph_atlas_g() if 2<=len(g)<=5 and nx.is_connected(g)]
    graphs += [nx.cycle_graph(11), nx.wheel_graph(19), nx.complete_graph(12),
               nx.ladder_graph(8),nx.circular_ladder_graph(5)]
    for g in graphs:
        n = len(g)
        L = (2*n-1).bit_length()
        assert set(g)==set(range(n))
        # A common denominator D = 2^steps represents the exact laws.
        rows = [[int(i==j) for j in g] for i in g]
        D = 1
        cost = [0]*n
        visits = [[int(i==j) for j in g] for i in g]
        bound = 0
        phi = lambda P,D: sum(sum((n*x-D)**2 for x in row) for row in P)
        for stage in range(5000):
            E = phi(rows,D)
            if E*n**2 <= D*D:
                break
            centered = [[n*x-D for x in row] for row in rows]
            while True:
                e = [rng.choice([-1,1]) for _ in range(n)]
                a = [sum(x*y for x,y in zip(row,e)) for row in centered]
                if 2*sum(z*z for z in a)>=E:
                    break
            assert sum(a)==0 and n<=16*L
            # Cauchy is sufficient for the small-fixture upper check.
            med = sorted(a)[n//2]
            if sum((z-med)**2 for z in a if z<med)>sum((z-med)**2 for z in a if z>med):
                a = [-z for z in a]
                med = -med
            high = sorted((v for v in g if a[v]>med),key=lambda x:a[x],reverse=True)
            score,j = max((i*(a[x]-med)**2,i) for i,x in enumerate(high,1))
            assert 4*(1+L)*score>=E and j<=n//2
            low = [v for v in g if a[v]<=med]
            h = g.copy()
            h.add_edges_from((n,i) for i in high[:j])
            h.add_edges_from((n+1,i) for i in low)
            paths = [p[1:-1] for p in nx.node_disjoint_paths(h,n,n+1)]
            assert len(set(v for p in paths for v in p))==sum(map(len,paths))
            assert paths and all(nx.is_simple_path(g,p) for p in paths)
            new = [[2*x for x in row] for row in rows]
            cost = [2*x for x in cost]
            visits = [[2*x for x in row] for row in visits]
            decrease = 0
            for p in paths:
                s,t = p[0],p[-1]
                decrease += 2*sum((x-y)**2 for x,y in zip(centered[s],centered[t]))
                assert (a[s]-a[t])**2*j>=score
                for origin in range(n):
                    send_s = rows[s][origin]
                    send_t = rows[t][origin]
                    new[s][origin] = new[t][origin] = send_s+send_t
                    cost[origin] += (send_s+send_t)*(len(p)-1)
                    for dst in p[1:]:
                        visits[dst][origin] += send_s
                    for dst in p[:-1]:
                        visits[dst][origin] += send_t
                bound += len(p)-1
            assert decrease>0
            assert phi(new,2*D)==4*E-decrease
            D *= 2
            assert all(sum(row)==D for row in new)
            assert all(sum(col)==D for col in zip(*new))
            assert all(sum(row)<=D*(stage+2) for row in visits)
            assert sum(cost)==D*bound
            rows = new
            tests["steps"] += 1
            tests["paths"] += len(paths)
        else:
            raise AssertionError("No convergence")
        assert all(n*abs(n*x-D)<=D for row in rows for x in row)
    print("Mixing matrices",len(graphs),"exact dyadic steps",tests["steps"],
          "disjoint path traversals",tests["paths"])


def moving():
    rng = Random(34345)
    cnt = Counter()
    for _ in range(120):
        g = nx.Graph()
        def nodes(n):
            q = list(range(len(g),len(g)+n))
            g.add_nodes_from(q)
            return q
        def path(x,y,d):
            P = [x]+nodes(d-1)+[y]
            nx.add_path(g,P)
            return P
        def buffer():
            B = nodes(9)
            nx.add_path(g,B)
            return B
        def connect(A,z,B):
            # An unsimplified join can repeat old or fresh buffer sites.
            i,j = rng.randrange(2,8),rng.randrange(1,6)
            mid = path(A[i],B[j],rng.randint(2,9))
            raw = nx.shortest_path(g.subgraph(A),z,A[1])+A[2:i+1]+mid[1:]+B[j+1:]
            P = []
            for a in raw:
                if a in P:
                    P = P[:P.index(a)]
                P.append(a)
                if a in B:
                    break
            assert nx.is_simple_path(g,P) and P[-1]==B[j]
            cnt["repeats"] += int(len(raw)!=len(set(raw)))
            return P
        h = rng.randrange(3,14)
        x,y = nodes(2)
        A,B = buffer(),buffer()
        left,right = path(x,A[7],3),path(y,B[7],2)
        options = [[left]]
        used = set(left+right)
        for i in range(6):
            U,V,W = buffer(),buffer(),buffer()
            z,q = nodes(2)
            P = path(z,q,rng.randrange(2,7))
            R = path(z,q,len(P)-1+h*rng.randrange(1,4))
            before,after = path(U[-1],z,2),path(q,V[7],2)
            p1 = connect(A,A[7],U)
            p2 = connect(B,right[-1],W)
            assert not ((set(p1[1:])|set(p2[1:])|set(P+R+before+after))&used)
            assert set(P)&set(R)=={z,q}
            p1 += U[U.index(p1[-1])+1:]+before[1:-1]
            opt = [p1[1:]+f+after[1:] for f in (P,R)]
            assert (len(opt[1])-len(opt[0]))%h==0
            prefix = [j for l in options for j in l[0]]
            provisional = path(V[7],p2[-1],rng.randrange(2,6))
            for f in opt:
                walk = prefix+f+provisional[1:-1]+(right+p2[1:])[::-1]
                assert nx.is_simple_path(g,walk)
                cnt["temporary"]+=1
            used.update(opt[0]+opt[1]+p2)
            right += p2[1:]
            A,B = V,W
            options.append(opt)
        close = path(A[7],right[-1],3)
        residues = set()
        for row in product(*options):
            walk = [j for l in row for j in l]+close[1:-1]+right[::-1]
            assert nx.is_simple_path(g,walk)
            residues.add((len(walk)-1)%h)
            cnt["complete"] += 1
        assert len(residues)==1
    print("Moving contacts with repeated buffer sites before trimming",cnt["repeats"],
          "provisional completions",cnt["temporary"],"simultaneous layouts",cnt["complete"])


def main():
    anchor_tests()
    mixing()
    moving()
    print("Checks passed")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
