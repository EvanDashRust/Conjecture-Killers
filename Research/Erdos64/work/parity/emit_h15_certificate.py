"""Emit integral combination witnesses for a verifier with no lattice code."""
import json
from pathlib import Path
from integer_pole_cuts import basis,coedges,orientation
from abelian_pole_constraints import walk_forms
from pole_covers import graph6,LIB,wiring

DIR=Path(__file__).parent


def combination(rows,v):
    """Keep row-operation ancestry while computing echelon form."""
    r=len(v);m=len(rows)
    mat=[list(w)+[int(i==j) for j in range(m)] for i,w in enumerate(rows)]
    k=0;coeff=[0]*m;w=list(v)
    for j in range(r):
        i=next((i for i in range(k,m) if mat[i][j]),None)
        if i is None:continue
        mat[k],mat[i]=mat[i],mat[k]
        for i in range(k+1,m):
            while mat[i][j]:
                q=mat[k][j]//mat[i][j]
                mat[k],mat[i]=mat[i],[x-q*y for x,y in zip(mat[k],mat[i])]
        assert w[j]%mat[k][j]==0
        d=w[j]//mat[k][j]
        w=[a-d*b for a,b in zip(w,mat[k][:r])]
        coeff=[a+d*b for a,b in zip(coeff,mat[k][r:])]
        k+=1
    assert not any(w)
    return coeff


def build(name='H15',source='integer_H15_final.json'):
    d=json.loads((DIR/source).read_text());assert not d['unknown']
    g=graph6(LIB[name]);tree,chords=wiring(g);r=len(chords)
    co=coedges(len(g),tree,chords)
    def typ(R):return tuple(map(tuple,R))
    states={typ(R):('leaf',e) for R,e in d['coedge_leaves']}
    states.update({typ(R):('walk',w) for R,w in d['branches']})
    keys=list(states);idx={R:i for i,R in enumerate(keys)};out=[]
    for R in keys:
        tag,obj=states[R]
        if tag=='leaf':
            e=tuple(obj[0]);h={0:0}
            for _ in range(len(g)):
                for a,b in tree:
                    if a in h:h[b]=h[a]+int((a,b)==e)
                    elif b in h:h[a]=h[b]-int((a,b)==e)
            v=[h[a]-h[b]+int((a,b)==e) for a,b in chords]
            j=next(i for i,x in enumerate(v) if abs(x)==1)
            K=[tuple(int(i==k)-int(i==j)*v[j]*v[k] for i in range(r)) for k in range(r) if k!=j]
            out.append(dict(basis=R,edge=e,coeff=[combination(R,w) for w in K]))
            continue
        t,gaps=walk_forms(obj,chords)
        children=[]
        for w in sorted(set(map(orientation,gaps))):
            S=basis((*R,w),r);children.append([w,idx[S],[combination((*R,w),v) for v in S]])
        out.append(dict(basis=R,walk=obj,total=combination(R,t),children=children))
    return dict(root=idx[()],states=out)


if __name__=='__main__':
    d=build();(DIR/'h15_checked_combinations.json').write_text(json.dumps(d,separators=(',',':')))
    print(len(d['states']),'states',sum(len(s.get('children',[])) for s in d['states']),'collision branches')
