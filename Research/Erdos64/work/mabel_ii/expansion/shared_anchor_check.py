"""Run python -B shared_anchor_check.py. No third-party packages."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random

rng = Random(71203)
C = Counter()


def splice(witness, at, arc, starts, labels):
    v = witness[at]
    assert arc[0] == v and not set(arc[1:-1]) & (set(witness)|labels)
    if arc[-1] in witness:
        hit = witness.index(arc[-1])
        if hit < at:
            C["upstream"] += 1
            out = witness[:hit] + arc[::-1] + witness[at+1:]
        else:
            C["downstream"] += 1
            out = witness[:at] + arc + witness[hit+1:]
    elif v in starts:
        C["new from end"] += 1
        out = arc
    else:
        C["new from internal"] += 1
        out = witness[:at]+arc
    assert out[0] in starts
    assert out[-1] in labels and out[-1] != out[0]
    assert not set(out[1:-1]) & labels
    assert len(out) == len(set(out))
    on_path = {frozenset(e) for e in zip(out,out[1:])}
    assert all(frozenset(e) in on_path for e in zip(arc,arc[1:]))
    assert len(out) <= len(witness)+len(arc)-1


def hits():
    labels = {0,1,2}
    for n in range(1,21):
        witness = [0]+list(range(10,10+n))+[1]
        for at in range(len(witness)):
            for w in witness+[2]:
                if w == witness[at]:
                    continue
                starts = {0,1} if at == len(witness)-1 else {0}
                for q in range(1,6):
                    arc = [witness[at]]+list(range(100,100+q))+[w]
                    splice(witness,at,arc,starts,labels)


def growth():
    for trial in range(200):
        marked = set()
        comps = []
        last = 4000
        sep = 200
        # Each arm costs 4 or 5 and all earlier vertices together fit in sep.
        for step in range(25):
            options = []
            for j,c in enumerate(comps):
                feasible = [p for p in range(0,last+1,25)
                            if p not in marked and min(abs(p-q) for q in c["feet"]) > sep]
                if feasible:
                    options.append((j,feasible))
            if not options or rng.randrange(4)==0:
                p,q = rng.sample([x for x in range(0,last+1,25) if x not in marked],2)
                if abs(p-q) <= sep:
                    continue
                comps.append(dict(feet={q},tree=defaultdict(set),sites=set()))
                C["new groups"] += 1
            else:
                j,feasible = rng.choice(options)
                p = rng.choice(feasible)
                comps[j],comps[-1] = comps[-1],comps[j]
                q = rng.choice(sorted(comps[-1]["sites"]))
                C["joins"] += 1
            comp = comps[-1]
            if q in comp["sites"]:
                # Existing component paths never use P as an internal site.
                for dest in comp["feet"]:
                    stack = [(q,[q])]
                    while stack:
                        at,prefix = stack.pop()
                        if at == dest:
                            break
                        for u in comp["tree"][at]:
                            if u not in prefix and (u in comp["sites"] or u == dest):
                                stack.append((u,prefix+[u]))
                    assert at == dest
                    for width in (3,4):
                        path = [p]+list(range(5000+10*step,5000+10*step+width))+prefix
                        assert len(path) == len(set(path))
                        assert all(x>last for x in path[1:-1])
                        assert len(path)-1 < sep < abs(p-dest)
                        C["lifts"] += 1
            comp["feet"].add(p)
            marked |= comp["feet"]
            assert all(abs(x-y)>sep for x,y in combinations(comp["feet"],2))
            assert len(comp["feet"]) <= 1+last//sep
            for width in (3,4):
                arc = [p]+list(range(5000+10*step,5000+10*step+width))+[q]
                comp["sites"].update(arc[1:-1])
                for x,y in zip(arc,arc[1:]):
                    comp["tree"][x].add(y)
                    comp["tree"][y].add(x)


if __name__ == "__main__":
    hits()
    growth()
    print("Anchor trials",dict(sorted(C.items())))
