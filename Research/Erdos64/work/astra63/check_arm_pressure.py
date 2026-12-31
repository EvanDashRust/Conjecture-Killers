"""Exact integer replay of directed arm placements and the scale-cover LP.

No numerical solver is used here.  The json array is just a list of nonnegative
weights for universally valid placement constraints.
"""
from fractions import Fraction
from pathlib import Path
from itertools import product, combinations
import json

def check_hex():
    # The short case has two path alternatives of length three.
    # If the directional union had size three, the extra placement from
    # the other alternative must match one of the two internal entries
    # of its own alternative. Matching leaves only small choices at that
    # pole. The hand argument covers arbitrary other powers.
    powers={1<<j for j in range(7)}
    seen=0
    options=[]
    for a,b in product(powers,repeat=2):
        E={1+a,2+b}
        if len(E)<2:continue
        L={t for t in E if t in powers}
        R={3+t for t in (2+a,1+b) if t in powers}
        for p in powers-{1}:
            for e in (p,3+p):
                if p==2 and (a if e==2 else b)!=1:continue
                if e not in E or L|R|{e}!={e}:continue
                options.append((a,b,e))
    for (a,b,e),(c,d,f) in combinations(options,2):
        if e==f or f in (1+a,2+b) or e in (1+c,2+d):continue
        seen+=1
        assert len({1+a,2+b,f,1+c,2+d,e})>=4
    print('Six-cycle bounded endpoint controls',len(options),seen)

def check_cells():
    M={3:4}
    for d in range(5,21):
        if not d&(d-1):continue
        best=d
        def visit(r,count,paid,lo):
            nonlocal best
            if r+count>=2:
                best=min(best,1+paid+max(0,r-count-1))
            for j,m in M.items():
                if lo<=j<=r:visit(r-j,count+1,paid+m,j)
        visit(d,0,0,3)
        M[d]=best
    print('Directional lower counts',M)
    assert all(5*m>=3*(d+1) for d,m in M.items())

def check_dual():
    data=json.loads(Path(__file__).with_name('pressure_dual.json').read_text())
    n,r,h0,h1=data['args']
    assert [n,r,h0,h1]==[32,7,-8,8]
    C={(u,e):0 for u in range(n,2*n) for e in range(r+2)}
    B=0
    active=0
    def row(a,b,sign,limit,w):
        for h in range(h0,h1+1):
            scale=2**(8+h)
            for e in range(r+2):
                p=Fraction(scale*n,2**e)
                if limit is not None and p>limit:continue
                left=right=p*sign
                if e==r+1:
                    left=min(0,left);right=max(0,right)
                for u in range(n,2*n):
                    if a<=scale*u+left and scale*(u+1)+right<=b:
                        C[u,e]+=w*scale
    for rec in data['rules']:
        rule,w=rec['rule'],rec['weight']
        assert type(w)==int and w>=0
        if rule[0]=='quota':continue
        active+=1
        a,b=rule[1]*256,rule[2]*256
        assert a<b
        B+=(b-a)*w
        if rule[0]=='simple':
            assert rule[3] in (-1,1)
            row(a,b,rule[3],None,w)
        else:
            assert rule[0]=='double'
            d,f,g=rule[3:]
            assert (f,g) in [(2,4),(4,2)]
            D=Fraction(256*n,1)*Fraction(2)**d
            row(a,b,1,D/f,w)
            row(a-D,b-D,-1,D/g,w)
    A=sum(min(C[u,e] for e in range(r+2)) for u in range(n,2*n))
    assert A>0 and B*100<59*A, (A,B)
    print('Nonnegative covering inequalities',active)
    print('Upper density at most',Fraction(B,A),'strictly below 59/100')

if __name__=='__main__':
    check_hex()
    check_cells()
    check_dual()
