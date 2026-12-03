"""Compare each of the sixteen direct matching minors with the four-bit formula."""
from itertools import product
from pathlib import Path
import json
from mutual_realize import rank
from reciprocal_check import inverse


HERE=Path(__file__).resolve().parent


def check(token):
    data=json.loads((HERE/token).read_text())
    cols=data["cols"]
    n=len(cols)
    rows=[{i for i,c in enumerate(cols) if j in c} for j in range(n)]
    ren={u:k for k,u in enumerate(i for i in range(n) if i!=2)}
    compact=[[ren[v] for v in cols[u] if v!=2] for u in ren]
    N=inverse(compact)
    at=lambda u,v: (N[ren[u]]>>ren[v])&1
    xports=[sorted(rows[i],key=lambda u:data["xlabels"][u]!=4) for i in (0,1)]
    yports=[sorted(cols[i],key=lambda v:data["ylabels"][v]!=4) for i in (0,1)]
    Z=[[at(xs[0],ys[0]) for ys in yports] for xs in xports]
    for i,k in product(range(2),repeat=2):
        assert all(at(u,v)==Z[i][k] for u in xports[i] for v in yports[k])
    odd=[]
    for e0,e1,f0,f1 in product(range(2),repeat=4):
        e,f=(e0,e1),(f0,f1)
        drop_y={yports[i][e[i]] for i in range(2)}
        drop_x={xports[j][f[j]] for j in range(2)}
        chosen=[sum(1<<v for v in cols[u] if v>=3 and v not in drop_y)
                for u in range(3,n) if u not in drop_x]
        actual=rank(chosen)==n-5
        predicted=e0*e1*f0*f1
        for j,i in product(range(2),repeat=2):
            predicted ^= Z[j][i]*e[1-i]*f[1-j]
        assert predicted==actual
        if actual:
            odd.append(''.join(map(str,e+f)))
    return dict(source=token, Z=Z, odd_patterns=odd)


if __name__=="__main__":
    for name in ("mutual_realization.json","second_palette_64461.json",
                 "second_palette_64522.json","mutual_girth10.json"):
        print(json.dumps(check(name)))
