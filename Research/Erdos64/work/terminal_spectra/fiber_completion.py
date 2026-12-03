"""Check the 14-type boundary table used to complete nonuniform Heawood immersions."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from punctured_heawood import base_cycles

HERE=Path(__file__).resolve().parent
edges,cycles=base_cycles()
counts=Counter()
for subset in range(1,1<<14):
    size=subset.bit_count()
    if size>7:
        continue
    boundary=sum((subset>>(a-1)^subset>>(b-1))&1 for a,b in edges)
    if boundary<=6:
        counts[size,boundary]+=1
minimum=min(sum(not mask&sum(1<<e for e in drop) for mask in cycles) for drop in combinations(range(21),3))
assert minimum==3 and set(counts)=={(1,3),(2,4),(2,6),(3,5),(4,6),(6,6)}
out=dict(small_cuts={str(k):v for k,v in sorted(counts.items())},minimum_octagons_after_three_edges=minimum)
(HERE/'fiber_completion.json').write_text(json.dumps(out,indent=1)+'\n')
print(out)
