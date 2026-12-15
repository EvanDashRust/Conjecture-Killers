"""Exact finite controls for signed physical turns and true parity-specific paths."""
from itertools import combinations, product
from collections import Counter
from random import Random
from weighted_circumference_replay import edge, make_graph, cycles


def check():
    rng = Random(641215)
    stats = Counter()
    # Finite catalogue of non-tree metrics: distances along positively
    # weighted circles at each logical vertex. Signs on links are independent.
    for n in (4, 5, 6, 7):
        q = make_graph(n, combinations(range(n), 2))
        for trial in range(12):
            circle_metric = {}
            for v in q:
                ports = sorted(q[v])
                pos, cost = {}, 0
                for p in ports:
                    pos[p] = cost
                    cost += rng.randint(1, 6)
                for a,b in combinations(ports,2):
                    dif = abs(pos[a]-pos[b])
                    circle_metric[v,edge(a,b)] = min(dif,cost-dif)
            signs = {edge(a,b): rng.randrange(2) for a,b in combinations(q,2)}
            def transit(x,a,b):
                return circle_metric[x,edge(a,b)]
            def price(c):
                return len(c) + sum(transit(x,c[i-1],c[(i+1)%len(c)]) for i,x in enumerate(c))
            def sign(c):
                return sum(signs[edge(c[i-1],x)] for i,x in enumerate(c))%2
            all_cs = list(cycles(q))
            weight = {frozenset(edge(c[i-1],x) for i,x in enumerate(c)):price(c) for c in all_cs}
            assert len(weight) == len(all_cs)
            rim = max((c for c in all_cs if sign(c)==0),key=price)
            r = len(rim)
            for i,j in combinations(range(r),2):
                if j-i in (1,r-1):
                    continue
                u,v = rim[i],rim[j]
                left, right = rim[i-1],rim[(i+1)%r]
                low, high = rim[j-1],rim[(j+1)%r]
                # Work in half-units.
                alpha_u = transit(u,left,right)+transit(u,left,v)-transit(u,right,v)
                gamma_u = transit(u,left,v)+transit(u,right,v)-transit(u,left,right)
                alpha_v = transit(v,low,high)+transit(v,low,u)-transit(v,high,u)
                gamma_v = transit(v,low,u)+transit(v,high,u)-transit(v,low,high)
                a = 2*transit(u,left,right)-alpha_u + alpha_v + 2*(j-i)
                a += sum(2*transit(rim[h],rim[h-1],rim[(h+1)%r]) for h in range(i+1,j))
                p = 2+gamma_u+gamma_v
                c1 = rim[i:j+1]
                c2 = rim[j:]+rim[:i+1]
                assert 2*price(c1) == p+a and 2*price(c2) == p+2*price(rim)-a
                assert sign(c1)==sign(c2)
                stats["signed_physical_chord_splits"] += 1
            stats["weighted_signed_hosts"] += 1
    # Reserved parity smoothing; different parity pairs can have widely
    # separated starting prices. Enumerate the true attainable sums by bitsets.
    for _ in range(600):
        p = 12
        length = rng.randrange(20,41)
        menus = []
        signed = False
        for i in range(length):
            a,b = rng.randrange(1,5)*2, rng.randrange(4)*2+1
            values = {a,a+2}
            if rng.randrange(3)==0:
                values.update([b,b+2]);signed=True
            else:
                values={x+(i%2) for x in values}
            menus.append(sorted(values))
        starts = [m[0] for m in menus]
        if (sum(starts)+length)%2 and not signed:
            continue
        reachable = 1<<length
        for m in menus:
            current = reachable
            reachable=0
            for x in m:
                reachable |= current<<x
        # Directly check the sharper guaranteed even run in the proof:
        # reserve P+2 pairs, with a two-parity turn included when present.
        diverse = [i for i,m in enumerate(menus) if {x%2 for x in m}=={0,1}]
        selected = ([diverse[0]] if diverse else [])
        selected += [i for i in range(length) if i not in selected][:p+2-len(selected)]
        rest = [i for i in range(length) if i not in selected]
        lower = length + sum(menus[i][0] for i in rest)
        lows = {lower}
        for i in selected:
            opts = [x for x in menus[i] if x+2 in menus[i]]
            lows = {v+x for v in lows for x in opts}
        base = min(v for v in lows if v%2==0)
        diffs = [menus[i][-1]-menus[i][0] for i in rest]
        odds = [x for x in diffs if x%2]
        if len(odds)%2: diffs.remove(odds[-1])
        high = base + 2*len(selected) + sum(diffs)
        assert all((reachable>>x)&1 for x in range(base,high+1,2))
        stats["parity_menu_systems"] += 1
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    check()
