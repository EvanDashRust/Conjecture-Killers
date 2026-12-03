"""Verify interval charges for five ordinary/identified-join modules and triangles."""
from fractions import Fraction
from itertools import combinations,combinations_with_replacement,permutations

from live_boundary_joins import SMALL,code_graph,combine,has_cycle,paths


def elements(mask):return [k for k in range(mask.bit_length()) if mask>>k&1]


for token in SMALL:
    g=code_graph(token);ports=[v for v,row in enumerate(g) if len(row)==2]
    charges=[]
    for i,j in combinations(ports,2):
        other=next(w for w in ports if w!=i and w!=j);a,b=paths(g,i,j,other)
        clean=elements(a);full=elements(a|b)
        assert all(s==list(range(min(s),max(s)+1)) for s in [clean,full])
        assert min(clean)==min(full) and max(full)-max(clean)<=2 and max(full)>=2*min(full)
        charges.append(max(full)-2*min(full)-1)
    print('port data',token,sorted(charges),sum(charges))

bad=[(s,h,j) for s in range(1,9) for h in range(s+1) for j in range(s+1)
     if all(not (3*s+2*h+j<=2**k<=6*s+8*h+j) for k in range(2,10))]
assert bad==[(8,1,7)]

for girth,bound in ((8,7),(9,8)):
    for d in range(1,bound+1):
        for n in range(max(d,girth),3*d):
            if (n-d)%2:continue
            avg=3-Fraction(d,n)
            terms=sum((avg-1)**i for i in range(4))
            moore=1+avg*terms if girth==9 else 2*terms
            assert n<moore,(d,n,moore)
print('short cycles and irregular Moore inequalities verified')

for a,b in combinations_with_replacement(SMALL,2):
    ga,gb=code_graph(a),code_graph(b)
    x=[i for i,neigh in enumerate(ga) if len(neigh)==2];ports=[i for i,neigh in enumerate(gb) if len(neigh)==2]
    for y in permutations(ports):
        g=combine(ga,gb,x,y,[(i,i,0) for i in range(3)])
        masks=[sum(1<<v for v in row) for row in g]
        assert any(has_cycle(masks,1<<k) for k in range(2,len(g).bit_length()))==(a!='Bw' or b!='Bw')
print('all 126 triple-port fusions verified')
