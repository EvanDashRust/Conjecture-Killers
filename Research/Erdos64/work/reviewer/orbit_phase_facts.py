"""Emit small finite certificates for propagation and anchoring."""
import json
from itertools import product
from pathlib import Path
from orbit_junction_ac import search,profile
here=Path(__file__).resolve().parent
records=[]
def case(name,lens,cap,flags):
    tr=[];ans,nodes,leaves=search(lens,cap,flags,trace=tr)
    assert ans is None
    records.append(dict(name=name,lengths=lens,cap=cap,flags=[[a,d,v] for (a,d),v in sorted(flags.items())],tree=tr,states=nodes,leaves=leaves))

case('line_propagation',[5],16,{(0,1):True,(0,3):True,(0,5):False})
case('four_eligible',[4],16,{(0,d):True for d in range(1,5)})
for i,pat in enumerate(product([False,True],repeat=7)):
    if not any(pat[j] and pat[j+2] for j in range(5)):
        case('anchor_pair_'+str(i),[7],16,{(0,j+1):v for j,v in enumerate(pat)})
case('opposite_across_junction',[7,7],16,{(a,d):True for a in range(2) for d in range(1+a,8,2)})
case('three_odd_arms',[7,7,7],32,{(a,d):True for a in range(3) for d in [1,3,5,7]})
for d in [2,4,6]:
    case('direct_even_anchor_'+str(d),[7,7,7],32,{(0,d):False})
counter=[[4,0,1,0,2,0],[6,0,4,0,1,0],[6,0,4,0,1,0]]
feasible=set()
flat=[(a,d,i) for a,row in enumerate(counter) for d,i in enumerate(row,1)]
for j,(a,d,x) in enumerate(flat):
    for b,e,y in flat[:j]:
        dist=abs(d-e) if a==b else d+e
        feasible.update(i+k+2*dist for i in profile(x) for k in profile(y))
assert not any(not v&(v-1) for v in feasible)
(here/'orbit_phase_facts.json').write_text(json.dumps(dict(records=records,radius_six=counter,pair_sums=sorted(feasible)),indent=2)+'\n')
for a in records:
    if not a['name'].startswith('anchor_pair_'):print(a['name'],a['states'],a['leaves'])
print('length7_pats',sum(a['name'].startswith('anchor_pair_') for a in records),'radius6_pair_sums',sorted(feasible))
