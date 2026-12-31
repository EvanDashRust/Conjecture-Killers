"""Independent replay on stored instances only. No third party modules."""
from collections import Counter
from pathlib import Path
import re
from check_dyadic_slack_rank import cycle_masks, rank


def decision(n, E, circuits, unavailable):
    d = Counter(x for e in E for x in e)
    remaining = [d[i]//2 for i in range(n)]

    def rec(i, hits):
        while i < len(circuits) and circuits[i] & hits:
            i += 1
        if i == len(circuits):
            return hits
        mask = circuits[i] & ~unavailable
        while mask:
            b = mask & -mask
            mask -= b
            x,y = E[b.bit_length()-1]
            if remaining[x] and remaining[y]:
                remaining[x] -= 1
                remaining[y] -= 1
                found = rec(i+1, hits | b)
                remaining[x] += 1
                remaining[y] += 1
                if found is not None:
                    return found
        return None

    q = rec(0,0)
    assert q is not None and not(q & unavailable)
    c = Counter(x for i,e in enumerate(E) if q>>i & 1 for x in e)
    assert all(2*c[x]<=d[x] for x in range(n))
    assert rank(n,E,((1<<len(E))-1)^q)==0


def replay(key, first, last):
    data = (Path(__file__).parent/'demand_tests'/(key+'.txt')).read_text().splitlines()
    assert len(data)==last-first+1
    trials = cases = cycles = 0
    for n0,row in enumerate(data,first):
        assert row.startswith('done ') and 'NO ' not in row
        m=re.search(r'n=(\d+) m=(\d+) (.*)',row)
        n=int(m[1])
        E=[tuple(map(int,w.split('-'))) for w in m[3].split()]
        assert n==n0 and len(E)==int(m[2])==len(set(E))
        assert all(n>x>y>=0 for x,y in E)
        assert rank(n,E,(1<<len(E))-1)==len(E)-n+1
        C=sorted(cycle_masks(n,E),key=int.bit_count)
        assert all(a.bit_count() & (a.bit_count()-1) for a in C)
        d=Counter(x for e in E for x in e)
        trials+=1
        cycles+=len(C)
        if key=='half_evo':
            s=2*n-sum((v+1)//2 for v in d.values())
            assert s==int(re.search(r'min=(\d+)',row)[1])>=3
            continue
        if key=='forest':assert max(d.values())<=3
        decision(n,E,C,0)
        cases+=1
        if key=='bforest':
            assert 'forced=0 ' in row
            for j in range(len(E)):
                decision(n,E,C,1<<j)
                cases+=1
        if key=='bfpath':
            for x in range(n):
                if d[x]!=2:continue
                decision(n,E,C,sum(1<<j for j,e in enumerate(E) if x in e))
                cases+=1
    print(key,"rows",trials,"cycles",cycles,"deletion tests",cases)


if __name__=='__main__':
    replay('forest',6,32)
    replay('bforest',5,30)
    replay('bfpath',5,26)
    replay('half_evo',7,25)
