"""Search for a completed bounded-pathwidth graph using monotone path profiles."""
from collections import defaultdict
from itertools import combinations, permutations
from functools import lru_cache
from time import perf_counter
import sys
from forest_search import step


def search(width, target, all_degrees, cap, cap_seconds):
    empty = ((),())
    seen = {empty}
    old = [empty]
    groups = defaultdict(list)
    t = perf_counter()
    for order in range(1,200):
        new = []
        for state in old:
            b = len(state[0])
            for k in range(b+1):
                for neighbors in combinations(range(b),k):
                    for s,_ in step(state,neighbors,width,target,all_degrees):
                        if s == empty:
                            print('COMPLETED',order,flush=True)
                            return True
                        if s in seen:
                            continue
                        seen.add(s)
                        ds,fs = s
                        pairs = dict(fs)
                        # An equal-degree boundary with a subset of every
                        # path witness accepts every continuation that the
                        # candidate accepts.
                        if any(all((v & ~pairs.get(k,0))==0 for k,v in f)
                               for f in groups[ds]):
                            continue
                        groups[ds].append(fs)
                        new.append(s)
                    if len(seen)>cap or perf_counter()-t>cap_seconds:
                        print('BUDGET LIMITED',order,len(seen),len(new),flush=True)
                        return
        print(order,len(new),len(seen),round(perf_counter()-t,2),flush=True)
        if not new:
            print('EXHAUSTED',flush=True)
            return False
        old = new


if __name__=='__main__':
    search(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='all',int(sys.argv[4]),int(sys.argv[5]))
