"""Physical path checks for paired replacements on a reserved and a freed rail.

These tests exercise combinatorial claims only. The small fixtures are not
designed to have full stars or forbidden dyadic cycles.
"""
from collections import Counter
from itertools import product


def lifted(order, core, t, count, label):
    # Each name appears twice for a real link. Realize the old path on
    # distinct integer positions with a nonempty middle at every join.
    names = list(order)
    n = 3*len(order)+3
    pos = {u: [3*(i+1) for i,x in enumerate(order) if x ==u] for u in order}
    assert all(len(row) == 2 for row in pos.values())
    add = [str(i) for i in range(t)]
    cost = []
    for j in range(t+1):
        graph = {v:set() for v in range(n+1)}

        def edge(a,b):
            graph.setdefault(a,set()).add(b)
            graph.setdefault(b,set()).add(a)

        for i in range(n):
            edge(i,i+1)
        tips = sorted(v for u in core+add for v in pos[u])
        for a,b in zip(tips[::2],tips[1::2]):
            for i in range(a,b):
                graph[i].remove(i+1)
                graph[i+1].remove(i)
        for u in core+add:
            a,b = pos[u]
            path = [a,(u,0)]
            if u in add and add.index(u)<j:
                path.append((u,1))
            path.append(b)
            for x,y in zip(path,path[1:]):
                edge(x,y)
        assert all(len(s) == 1 if x in (0,n) else len(s) in (0,2)
                   for x,s in graph.items())
        walk = [0]
        while walk[-1] != n:
            options = graph[walk[-1]]-set(walk[-2:-1])
            assert len(options)==1
            x = options.pop()
            assert x not in walk
            walk.append(x)
        assert set(walk) == {x for x,s in graph.items() if s}
        assert all((u,0) in walk for u in core+add)
        cost.append(len(walk)-1)
        count[label] += 1
    assert cost == list(range(cost[0],cost[0]+t+1))

def table():
    count = Counter()
    for t in (2,4,6,8):
        mid = ''.join(map(str,range(t)))
        for increasing, order, C in product((False,True),range(3),("xy","yx")):
            if increasing:
                A = "ax"+mid+"yb"
                B = "a"+mid+"b"
            elif order == 1:
                A = "x"+mid+"yab"
                B = "ba"+mid[::-1]
            else:
                A = "abx"+mid+"y"
                B = mid[::-1]+"ba"
            word = (C+A+B, A+C+B, A+B+C)[order]
            lifted(word,list('abxy'),t,count,"four-link")
        for reverse in (False, True):
            rev = mid[::-1] if reverse else mid
            for word in ("x"+mid+"x"+rev,rev+"x"+mid+"x"):
                lifted(word,['x'],t,count,"same-rail")

        # Increasing matching, x earlier in A rank, or later. Take f
        # as the backup index before or after both ranks.
        for before,early in product((True,False),repeat=2):
            A,B = (("x"+mid,mid+"x") if early else (mid+"x","x"+mid))
            word = ("f"+A+"f"+B) if before else (A+"f"+B+"f")
            lifted(word,list("fx"),t,count,"cross-increasing")
        # Decreasing matching. Backup f is first among the indices
        # strictly between the two ranks.
        for early in (True,False):
            if early:
                A,B = "xf"+mid, "x"+mid[::-1]+"f"
            else:
                A,B = "f"+mid+"x", mid[::-1]+"fx"
            # In the early case B must contain the ordinary x before
            # all intermediate positions in original (decreasing) order.
            lifted(A+B,list("fx"),t,count,"cross-decreasing")
    return dict(count)

def reserve():
    count = Counter()
    for t in (2,4,8,18):
        for used,rev,prior in product((False,True),repeat=3):
            for j in range(t+1):
                A = [('A',x) for x in range(0,2*t+2)]
                B = [('B',x) for x in range(0,2*t+2)]
                if rev:
                    B.reverse()
                h = ('H',0)
                backup = [h,('back',0),A[-1]]
                primary = [h,('forward',0)]
                if used:
                    # h-to-b on the original is dropped. All A tips
                    # of the activated links are now strictly free.
                    old = B
                    aux = A
                else:
                    old = A
                    aux = B
                path = old[:1]
                for i in range(0,t,2):
                    path.append(old[2*i+1])
                    path.append(('active',i))
                    if i < j:
                        path.append(('extra',i))
                    path.extend(aux[2*i+1:2*i+4])
                    path.append(('active',i+1))
                    if i+1 < j:
                        path.append(('extra',i+1))
                    path.extend(old[2*i+3:2*i+5])
                path.append(old[-1])
                if used:
                    full = (path+backup) if prior else (backup+path)
                else:
                    full = primary+path
                assert len(set(full)) == len(full)
                assert sum(x=='active' for x,_ in full)==t
                assert sum(x=='extra' for x,_ in full)==j
                count["used" if used else "unused"] += 1
    return dict(count)


if __name__=="__main__":
    print("rank and orientation checks",table())
    print("reserved passages",reserve())
