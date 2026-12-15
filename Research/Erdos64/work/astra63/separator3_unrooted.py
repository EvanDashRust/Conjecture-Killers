"""Check the only new production when attachment at all three exterior sites is not assumed."""
from itertools import product,permutations
import json
from pathlib import Path
import separator3_physical as f
count=0
for row in json.loads(Path("separator3_physical_states.json").read_text()):
    s=tuple(row["degree"]),tuple(row["masks"])
    rep=row["size"],row["edges"]
    for p in permutations(range(3)):
        child=f.dressed(rep,p)
        for mask in range(4):
            E=tuple((v,3) for v in (1,2) if mask>>(v-1)&1)
            if f.relabel(s,p)[0][2]+len(E)<3:continue
            count+=1
            assert f.signature(*f.construct([child],[(1,2,3)],E,True)) is None
print("weak-contact productions all force a dyadic",count)
