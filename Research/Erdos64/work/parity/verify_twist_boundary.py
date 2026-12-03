"""Verify the bridge-end transfer bound using only exact integer arithmetic."""
from itertools import combinations_with_replacement, permutations
from pathlib import Path
import json
from verify_twist_spacing import main as verify_bulk, unpack, join, encode, compatible, BAD

def verify():
    states,bulk=verify_bulk()
    src=Path(__file__).with_name('twist_boundary_lp.json')
    data=json.loads(src.read_text())
    table={(a,b):round(4*x) for (a,b),x in data['dual']}
    def F(a,b):return table.get((a,b),0)-table.get((b,a),0)
    cnt=0
    for ins in combinations_with_replacement(states,3):
        x,y,z=map(unpack,ins)
        if not (x|y|z)&BAD:
            for out in set(permutations((-2,-2,2))):
                assert 96+sum(F(i,j) for i,j in zip(ins,out))<=12
        if ins.count(-2)>1 or not(compatible(x,y) and compatible(y,z) and compatible(z,x)):continue
        out=tuple(map(encode,[join(y,z),join(z,x),join(x,y)]))
        fs=[F(i,j) for i,j in zip(ins,out)]
        assert sum(fs)<=12
        for k,i in enumerate(ins):
            if i==0:
                assert sum(fs)-fs[k]<=12+52
                cnt+=1
    assert max(map(abs,bulk.values()))==17
    assert cnt
    print('verified integer boundary certificate for',cnt,'empty-branch contexts')
    for n in range(5,42,2):
        ordinary=(3*n+13)//24
        active=(3*n+17)//24
        assert n-7*active+2>=-3
        assert n-7*ordinary>=0 or (n,ordinary) in [(5,1),(13,2)]
    # For n>=40, 7(3n+17)<=24n.
if __name__=='__main__':verify()
