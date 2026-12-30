"""Finite arithmetic and contact controls. No theorem constants are evaluated."""
from itertools import product
from random import Random


def budget():
    total = 0
    for q,R,C,T in product((2,5,8,13,21,34), range(1,121),
                           (1,2,5,10), (3,5,8)):
        for boundary in range(q,2*q+1):
            if q*R < 2*(C+1)*boundary:
                continue
            # Least integer f meeting qR <= (C+1)(boundary+T f).
            den = (C+1)*T
            f = (q*R - (C+1)*boundary + den-1)//den
            assert 2*den*f >= q*R
            r = R//(8*den)
            assert 4*den*(f - 2*q*r) >= q*R
            if r >= 1:
                assert r*16*den >= R
            total += 1
    print("formal budget inequalities", total)


def contact_controls():
    rng = Random(63980)
    internal = old_intersections = conflicts = kept = 0
    for _ in range(2500):
        q,R = rng.randint(4,32),rng.randint(12,50)
        T = rng.randint(4,10)
        r = rng.randint(1,4)
        sites = [(i,j) for i in range(q) for j in range(1,R+1)]
        rng.shuffle(sites)
        # Some flows use an F-site on their target trivially, and
        # others have disjoint exterior approaches represented implicitly.
        f = rng.randint(q, min(len(sites)//T,4*q))
        start = sites[:f]
        del sites[:f]
        targets = []
        for a in start:
            target = {a} if rng.randrange(3)==0 else set()
            need = rng.randint(0,T-1-len(target))
            if need:
                target.update(sites[-need:])
                del sites[-need:]
            targets.append(target)
        active = {}
        trimmed = {}
        for idx, ((i,pos), target) in enumerate(zip(start,targets)):
            if pos<=r or any(j<=r for _,j in target):
                continue
            if i in active:
                continue
            active[i]=idx
            end=min([pos]+[j for k,j in target if k==i])
            assert end>r
            trimmed[i]=set((i,j) for j in range(1,end+1))
            assert all(j==end for _,j in trimmed[i]&target)
            old_intersections += int(end<pos)
            internal += 1
        directed={(i,j) for j in active for i in active
                  if i!=j and trimmed[i]&targets[active[j]]}
        conflicts+=len(directed)
        assert all(sum(y==j for x,y in directed)<=T for j in active)
        todo=set(active)
        result=[]
        while todo:
            neighbors={i:set() for i in todo}
            for u,v in directed:
                if u in todo and v in todo:
                    neighbors[u].add(v)
                    neighbors[v].add(u)
            a=min(todo,key=lambda i:len(neighbors[i]))
            assert len(neighbors[a])<=2*T
            result.append(a)
            todo-={a}|neighbors[a]
        assert len(result)*(2*T+1)>=len(active)
        used=set()
        for i in result:
            region=trimmed[i]|targets[active[i]]
            assert used.isdisjoint(region)
            used.update(region)
        kept+=len(result)
    print("prefixes, earlier self-hits, directed conflicts, independent donors",
          internal,old_intersections,conflicts,kept)
    assert old_intersections*conflicts>0


if __name__=="__main__":
    budget()
    contact_controls()
