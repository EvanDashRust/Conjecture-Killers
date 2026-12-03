"""Direct physical validation of every dyadic-charge theta and barbell, with exact lattice witnesses."""
from itertools import combinations
from pathlib import Path
from collections import Counter
import runpy,json

here=Path(__file__).resolve().parent
lib=runpy.run_path(str(here/'2026-11-29_class2_local_check.py'))
edge=lib['edge']
out={}
for typ,code in lib['graphs'].items():
    n,E=lib['edges'](code)
    d=json.loads((here.parent/'parity'/('nilpotent_'+typ+'_dyadic.json')).read_text())
    chords=list(map(tuple,d['chords']));assert len(set(chords))==len(chords) and set(chords)<=E
    T=E-set(chords);assert len(T)==n-1
    reached={0}
    for _ in range(n):reached|={b for e in T if set(e)&reached for b in e}
    assert len(reached)==n
    def walk(p,closed=False):
        assert len(p)==len(set(p)) and (len(p)>=3 if closed else len(p)>=2)
        z=list(zip(p,p[1:]+(p[:1] if closed else [])))
        assert all(edge(a,b) in E for a,b in z)
        return z
    def vec(z):return [z.count((a,b))-z.count((b,a)) for a,b in chords]
    rows=[]; hist=Counter()
    for obj in d['certificates']:
        A,B,C=obj['paths'];kind=obj['kind']
        if kind=='theta':
            u,v,w=walk(A),walk(B),walk(C)
            assert len({A[0],B[0],C[0]})==len({A[-1],B[-1],C[-1]})==1
            for x,y in combinations((A,B,C),2):
                assert set(x[1:-1]).isdisjoint(y[1:-1])
                assert {edge(*e) for e in walk(x)}.isdisjoint({edge(*e) for e in walk(y)})
            l=len(u)+len(v)+len(w)
            x=[b-a for a,b in zip(vec(u),vec(v))]
            y=[c-a for a,c in zip(vec(u),vec(w))]
        else:
            assert kind=='dumbbell'
            u,v,w=walk(A,True),walk(B),walk(C,True)
            assert set(A).isdisjoint(C) and B[0] in A and B[-1] in C
            assert set(B[1:-1]).isdisjoint(set(A)|set(C))
            l=len(u)+2*len(v)+len(w);x,y=vec(u),vec(w)
        assert l>=4 and not l&(l-1)
        row=[x[i]*y[j]-x[j]*y[i] for i,j in combinations(range(len(chords)),2)]
        assert row==obj['wedge'];hist[kind,l]+=1;rows.append(row)
    ind,w=lib['span'](rows,1)
    out[typ]={'basis_multiple':ind,'coefficients':w}
    print(typ,hist,'rank',len(w),'index',ind,'integer witness terms',sum(map(len,w)))
(here/'2026-11-29_nilpotent_integer_witnesses.json').write_text(json.dumps(out,indent=1))
