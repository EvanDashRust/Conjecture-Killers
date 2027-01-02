"""Run python -B shared_metric_screens_check.py. Pure standard library."""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from random import Random
import re

rng = Random(91735)


def record(bits, groups):
    # Four- and eight-link tests, use only source separation to pay.
    links = []
    for rows,cols in groups:
        for i,x in enumerate(rows):
            order = cols if bits[i]=="1" else reversed(cols)
            links.append((x,[(x,y) for y in order]))
    tips = [e for _,group in sorted(links) for e in group]
    for y in range(len(links)):
        tips.extend(sorted([e for e in tips if e[1]==y], reverse=bits[2]=="0"))
    order = [0]
    while True:
        hit = next(i for i,v in enumerate(tips)
                   if i!=order[-1] and v==tips[order[-1]])
        order.append(hit)
        if hit==len(tips)-1:
            break
        order.append(hit+1 if hit%2 else hit-1)
    assert len(set(order))==len(order)
    return "".join(hex(x)[2:] for x in order)


def counts():
    invalid = []
    for bits in product("01",repeat=3):
        if len(record(bits,[((0,1),(0,1))])) < 8:
            invalid.append("".join(bits))
    assert set(invalid)=={"111","000","010","100"}
    total = 0
    def pair(j):
        out = tuple(int(k) for k in j)
        return out,tuple(k for k in range(4) if k not in out)
    note = Path(__file__).with_name("metric_channel_count.md")
    for line in note.read_text(encoding="utf8").splitlines():
        if not re.match(r"^\| [01]{3} \|",line):
            continue
        parts = [s.strip() for s in line.strip(" |").split("|")]
        for i,entry in enumerate(parts[1:],1):
            cols,witness = entry.split()
            assert record(parts[0],zip(pair("0"+str(i)),pair(cols)))==witness[1:-1]
            total += 1
    assert total==12
    return total


def packing():
    examined = common = one = 0
    for trial in range(900):
        u = 9
        terminals = 6
        n = 13
        graph = [set() for _ in range(n)]
        for x,y in combinations(range(n),2):
            if y<terminals:
                continue
            if (trial==0 and x<terminals and y==terminals) or (
                    trial and rng.randrange(6)==0):
                graph[x].add(y)
                graph[y].add(x)
        candidates = [[] for _ in range(terminals)]
        def routes(p):
            if len(p)==u:
                return
            for v in graph[p[-1]]:
                if v in p:
                    continue
                if v>=terminals:
                    routes(p+(v,))
                elif v>p[0]:
                    seq = p+(v,)
                    mask = sum(1<<z for z in seq)
                    candidates[p[0]].append((mask,u-len(p),seq))
        for t in range(terminals):
            routes((t,))
        @lru_cache(None)
        def best(taken):
            free = next((i for i in range(terminals) if not (taken>>i)&1),None)
            if free is None:
                return 0,()
            score,chosen = best(taken|(1<<free))
            for mask,profit,path in candidates[free]:
                if mask&taken:
                    continue
                other,L = best(taken|mask)
                if profit+other > score:
                    score,chosen = profit+other,(path,)+L
            return score,chosen
        score,chosen = best(0)
        assert score==sum(u+1-len(e) for e in chosen)
        used = {v for e in chosen for v in e}
        free = set(range(terminals))-used
        reached = {e:[] for e in chosen}
        for x in free:
            seen = {x}
            rim = {x}
            for _ in range(u//3):
                rim = {v for t in rim for v in graph[t] if v>=terminals and v not in seen}
                seen |= rim
                for e in chosen:
                    reached[e] += [(x,v) for v in rim.intersection(e)]
                rim -= used
        deleted = set()
        for e,arms in reached.items():
            examined += 1
            source = {x for x,v in arms}
            target = {v for x,v in arms}
            if not arms:
                continue
            if len(source)==1:
                free -= source
                one += 1
            else:
                assert len(target)==1
                deleted |= target
                common += 1
        for x in free:
            seen = {x}
            rim = {x}
            for _ in range(u//3):
                nxt = {v for t in rim for v in graph[t] if v not in seen|deleted}
                assert not (nxt&free)
                rim = {v for v in nxt if v>=terminals}
                seen |= rim
    assert common and one
    return examined,common,one


def ball():
    total = 0
    for r,D in product((200,1000,13491),(1,2,200,800)):
        R = 10**9*r
        G = 10**4 * D*r*R
        u = G//10**4
        t = u//20
        assert t > 2*(R+10*r+2)
        assert 2*t <= u//7 and 2*(u//7)<=u//3
        assert G//8-9*R >= 100*u and G//3-G//6 >= 100*u
        assert G//6-G//8 >= 100*u
        total += 1
    return total


if __name__=="__main__":
    print("Two-record lifts",counts())
    print("Optimal paths, common blocker, single origin",packing())
    print("Joint ball margins",ball())
