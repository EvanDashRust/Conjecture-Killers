"""Exhaustive verification of every displayed small-cell charge."""
from itertools import combinations
from pathlib import Path
from check_six_types import DATA


def make(edges):
    g = {}
    for a,b in edges.split():
        g.setdefault(a,set()).add(b)
        g.setdefault(b,set()).add(a)
    return g


def costs(g, terminals, pairing):
    def work(pairs, used):
        if not pairs:
            yield len(used)
            return
        (i,j), *other = pairs
        a,b = terminals[i], terminals[j]
        if a in used or b in used:
            return
        todo = [(a,used | {a})]
        while todo:
            x,S = todo.pop()
            if x == b:
                yield from work(other,S)
            else:
                todo.extend((v,S|{v}) for v in g[x]-S)
    return set(work(pairing,set()))


def pairings(v):
    if not v:
        yield ()
        return
    for i in range(1,len(v)):
        for rest in pairings(v[1:i]+v[i+1:]):
            yield ((v[0],v[i]),)+rest


def test():
    sums = alternate = specs = impossible = 0
    supported = {p:set() for p in ['X','P']}
    for line in Path(__file__).with_name("turn_payments.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ") or not line.split("|")[1].strip() in DATA:
            continue
        piece,ports,edges,lab,prices = (s.strip() for s in line.split('|')[1:-1])
        E,Z = DATA[piece]
        assert Z==ports
        phy,model = make(E),make(edges)
        assert len(model)<len(phy) and len(ports)==len(lab)
        assert set(lab)<=set(model) and all(len(model[v])+lab.count(v)>=3 for v in model)
        for charge in prices.split(', '):
            specs += 1
            assert len(charge)==len(lab)
            if piece in supported:
                for i,j in combinations(range(len(ports)),2):
                    if charge[i]==charge[j]=='0':
                        if piece=='P':
                            for d in range(5):
                                supported[piece].add(tuple(sorted(((i+d)%5,(j+d)%5))))
                        else:supported[piece].add((i,j))
            for n in [2,4]:
                for ss in combinations(range(len(lab)),n):
                    B=sum(int(charge[i]) for i in ss)
                    matchings=list(pairings(ss))
                    feasible=[costs(phy,ports,T) for T in matchings]
                    for i,T in enumerate(matchings):
                        original=costs(model,lab,T)
                        impossible+=int(not original)
                        for c in original:
                            ok=[any(0<=2*c-t<=B for t in options) for options in feasible]
                            assert ok[i],(piece,lab,charge,T,c,ok)
                            sums+=1
                            alternate+=int(not ok[i])
    assert specs==21,specs
    for p in supported:
        assert supported[p]==set(combinations(range(5),2))
    for p in ['R4','R5']:
        edges,ports=DATA[p]
        g=make(edges)
        for a,b in combinations(range(3),2):
            assert {4,5,6,7} <= costs(g,ports,[(a,b)])
    print('profiles',specs,'tested feasible sums',sums,'unavailable pairings',impossible)
    print('forced alternate-pair tests',alternate)
    print('P, X zero pairs',*[len(supported[p])for p in ('P','X')])
    print('R4, R5 all six supply port tests passed')


if __name__=='__main__':
    test()
