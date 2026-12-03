"""Test ordinary incidence counts in the mutually exceptional short/long repair case."""
from collections import Counter
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'structural'/'deps'))
import z3

RAIN=((1,4,5),(1,6,7),(2,5,7),(2,4,6))
EXC=((1,2,3),(3,5,6))
NORMAL=RAIN+EXC
GROUPS=((1,2),(5,6),(4,7))


def main():
    s=z3.Solver()
    n=z3.Int('n')
    s.add(n>=4)
    # On each side labels agree with the reciprocal inverse minor. Ordinary
    # vertex types may differ across sides; no coherent incidence pairing.
    type_tables=[]
    slots=[]
    for side in ('X','Y'):
        num={(p,L):z3.Int(f'{side}_{p}_{L[0]}{L[1]}{L[2]}')
             for p in (1,2,4,5,6,7) for L in NORMAL}
        s.add(*(v>=0 for v in num.values()))
        exposed=z3.Int(f'{side}_choice')
        s.add(exposed>=0,exposed<=1)
        data={}
        def val(p,q):
            count=sum((v for (l,L),v in num.items() if p==l and q in L),z3.IntVal(0))
            if p==3:
                count += (4,5).count(q)+(4,6).count(q)
            if p==4:
                count += z3.If(exposed==0,int(q in (1,5)),int(q in (2,6)))
            return count
        for p in range(1,8):
            for q in range(1,8):
                data[p,q]=val(p,q)
        sizes={p:sum((v for (l,_),v in num.items() if l==p),z3.IntVal(0))+
                (2 if p==3 else int(p==4)) for p in range(1,8)}
        s.add(*(sizes[p]>=1 for p in sizes))
        s.add(*(sum(sizes[p] for p in group)==t for group,t in zip(GROUPS,(n-1,n+1,n-1))))
        s.add(sum(v for (p,L),v in num.items() if L==EXC[0])==1)
        s.add(sum(v for (p,L),v in num.items() if L==EXC[1])==3)
        type_tables.append((num,exposed,sizes))
        slots.append(data)
    s.add(*(slots[0][p,q]==slots[1][q,p] for p in range(1,8) for q in range(1,8)))
    case=s.check()
    print('unbounded nonnegative type tables',case)
    if case==z3.sat:
        bound=s.model().eval(n).as_long()
        # Find the least size for the type-level model, checking each smaller integer.
        for h in range(4,bound+1):
            s.push()
            s.add(n==h)
            if s.check()==z3.sat:
                break
            s.pop()
        m=s.model()
        value=lambda expr:m.eval(expr,model_completion=True).as_long()
        out={'group_parameter':value(n),'tables':{}}
        for side,(num,exposed,sizes) in zip(('X','Y'),type_tables):
            out['tables'][side]=dict(port3=[(4,5),(4,6)],
                port4=[(1,5),(2,6)][value(exposed)],
                ordinary=[(p,L,value(v)) for (p,L),v in num.items() if value(v)],
                sizes={p:value(v) for p,v in sizes.items()})
        (HERE/'mutual_types.json').write_text(json.dumps(out,indent=1)+'\n')
        print('minimum type-only class size',3*value(n)+1,out['tables']['X']['sizes'])


if __name__=='__main__':
    main()
