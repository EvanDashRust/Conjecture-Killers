"""Check physical geodesic attachments of the four archived dyadic-free tripoles."""
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'reviewer'))
from three_profiles import PROBES, PAIRS, data


def dyadic(x):
    return x>=4 and x&(x-1)==0


for name,token in PROBES.items():
    graph,menus = data(token)
    feasible = surviving = 0
    for a,b,c in permutations(range(3)):
        def menu(i,j):
            return menus[PAIRS.index(tuple(sorted((i,j))))]
        left,right,outer = menu(a,b),menu(b,c),menu(a,c)
        for p in range(1,min(left)+3):
            for q in range(1,min(right)+3):
                if p+q>min(outer)+2:
                    continue
                feasible += 1
                if not any(dyadic(v+g+2) for g,s in ((p,left),(q,right),(p+q,outer))
                           for v in s):
                    surviving += 1
                    print('survivor',name,(a,b,c),p,q)
    print(name,len(graph),'admissible placements',feasible,'dyadic-free',surviving)
    assert surviving == 0
