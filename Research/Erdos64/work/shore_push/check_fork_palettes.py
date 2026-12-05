"""Independent arithmetic verification. No graph realization is asserted."""
import argparse
import json
from itertools import combinations
from pathlib import Path


def sumset(menus):
    result = {0}
    for menu in menus:
        result = {a+b for a in result for b in menu}
    return result


def dyadic(n):
    return n >= 4 and (n & (n-1)) == 0


def accepts(menus, minima, cubic, tetrahedra=False):
    if any(not s or min(s) != h or max(s) not in (2*h+1,2*h+2)
           for s,h in zip(menus,minima)):
        return False
    for i,k in [(0,3),(1,2)]:
        if all(max(menus[j]) == 2*minima[j]+2 for j in (i,k)):
            return False
    for r in range(1,5):
        for ids in combinations(range(4),r):
            values = sumset(menus[i] for i in ids)
            def hits(q):
                return any(dyadic(v+q) for v in values)
            if r == 1:
                h, = [minima[i] for i in ids]
                offsets = [2]+([1] if h>=2 else [])+([0] if h>=3 else [])
                if cubic and h>=4:
                    offsets.append(-1)
                if not (hits(3) or hits(4)):
                    return False
            else:
                offsets = list(range(r+2))
                if r == 2 and all(minima[i] == 1 for i in ids):
                    offsets.remove(0)
                if r == 2 and minima[ids[0]] == minima[ids[1]]:
                    offsets.append(4)
                if ids in [(0,1),(2,3)]:
                    if hits(5):
                        return False
                    offsets.append(6)
                if r == 2 and tetrahedra:
                    i,j = ids
                    for p in range(3):
                        for q in range(3):
                            if not (any(dyadic(x+p+v) for x in menus[i] for v in (2,3))
                                    or any(dyadic(x+q+v) for x in menus[j] for v in (2,3))
                                    or hits(p+q+1) or hits(p+q+2)):
                                return False
                if r == 4:
                    if hits(8):
                        return False
                    offsets.append(6)
            if any(not hits(q) for q in offsets):
                return False
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('witness',type=Path)
    args = parser.parse_args()
    data = json.loads(args.witness.read_text(encoding='utf-8'))
    assert accepts([set(s) for s in data['menus']],data['minima'],data['cubic'],
                   data.get('tetrahedra',False))
    print('Every listed necessary cap holds. Neither five-edge triangle nor the eight-edge outer sum hits a dyadic.')
