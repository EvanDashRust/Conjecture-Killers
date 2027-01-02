"""Finite audits for terminal mass, rank schedules and two-target entry.

Run python -B expander_terminal_trial_check.py. The linkage test checks
both individual target witnesses and two arms to the union alone.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random


def terminal_law():
    # Last increases in a mixture over least-loaded target halves.
    rng = Random(9004)
    total = 0
    for old in range(20,81,4):
        for a in range(old-old//8,old+1):
            for k in (3,7,9):
                mass = [0]*a
                rounds=8*old
                for _ in range(rounds):
                    targets = sorted(range(a),key=mass.__getitem__)[:(a+1)//2]
                    for x in rng.sample(targets,k):
                        mass[x]+=1
                assert max(mass)*old <= 3*k*rounds
                total += 1
    return total


def rank_cost():
    rng = Random(889712)
    count = 0
    for v in range(10,220,3):
        taken = set(rng.sample(range(v),rng.randint(5,v)))
        for r in range(2,min(v,20)):
            groups = [sum(x in taken for x in range(a,min(v,a+r)))
                      for a in range(0,v,r)]
            need = rng.randrange(1,len(taken)+1)
            ordered=sorted(groups,reverse=True)
            num=(len(groups)*need+len(taken)-1)//len(taken)
            assert sum(ordered[:num])>=need
            count += 1
    # For power scales exponents are affine in xi. Check at
    # rational positive xi and the exact logarithmic regime separately.
    for xi in (F(1,5),F(1,30),F(1,10**6)):
        cost=F(1,2)-xi/2
        m0=1-7*xi/8
        m1=1-3*xi/4
        ranks=[1-xi/8-2*i*xi/100 for i in range(1,8)]
        volume=F(3,2)-xi
        assert 2*cost<m0<m1<ranks[-1]
        assert volume-cost<ranks[-1]
        assert ranks[0]+xi/100<1

        assert all(x>y+xi/100 for x,y in zip(ranks,ranks[1:]))
        count+=1
    losses=[20+12*i for i in range(1,8)]
    assert 12<losses[0]-7
    assert all(a<b-7 for a,b in zip(losses,losses[1:]))
    assert losses[-1]<160<180
    return count+1


def entrances():
    # 0,1 starts. 2,3 ordinary internal sites. 4,5 first-hit
    # targets. Paths to the same gate can be disjoint immediately
    # up to that gate. The second test asks for separate gates.
    edges = list(combinations(range(4),2))+list(product(range(4),(4,5)))
    yes = difficult = 0
    for mask in range(1<<len(edges)):
        near=[set() for _ in range(6)]
        for i,(x,y) in enumerate(edges):
            if mask>>i & 1:
                near[x].add(y)
                near[y].add(x)
        # Distinguish final target, keeping the route vertices
        # strictly before the last step.
        def visit(path):
            out=[]
            for w in near[path[-1]]:
                if w in (4,5):
                    out.append((w,set(path)))
                elif w not in path:
                    out.extend(visit(path+[w]))
            return out
        paths = [visit([i]) for i in range(2)]
        if not paths[0] or not paths[1]:
            continue
        if len({x for options in paths for x,_ in options})!=2:
            continue
        uncolored = same = both = False
        for (a,p),(b,q) in product(*paths):
            if p&q:continue
            uncolored=True
            if a==b:same=True
            else:both=True
        if uncolored:
            assert both
            yes+=1
            difficult+=same
    return yes,difficult


def requests():
    rng=Random(39021)
    count=updates=0
    for H in range(1,80):
        for s in range(1,H+1):
            if H%s:continue
            for target in range(0,H,s):
                seen={0}
                while target not in seen:
                    # A different generating set on each occasion.
                    choices=rng.sample(range(0,H,s),rng.randint(1,H//s))
                    if gcd(H,*choices)>s: choices.append(s)
                    for change in choices:
                        new={(v+change)%H for v in seen}
                        if not new<=seen:
                            seen.update(new)
                            break
                    else:
                        raise AssertionError("failed stabilized offer")
                    updates+=1
                    assert len(seen)<=H//s
                count+=1
    return count,updates


if __name__=='__main__':
    print("terminal averages",terminal_law())
    print("interval covers and budgets",rank_cost())
    print("two contacts, including same-gate first solutions",entrances())
    print("residue targets and additions",requests())
