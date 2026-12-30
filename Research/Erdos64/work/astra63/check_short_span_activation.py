"""Local arithmetic and monotone endpoint tests for short_span_activation.md."""
from random import Random
from math import gcd

def line(a,b):
    sign=1 if a<=b else -1
    return list(range(a,b+sign,sign))
def stitch(*sets):
    out=[]
    for s in sets:
        if out:
            assert out[-1]==s[0]
            out.extend(s[1:])
        else:out.extend(s)
    return out

def check(p,g,lower,reverse,reflect,rng):
    # Generate a literal pair of disjoint intervals in one cell.
    n=8*g+3
    def sites(a):
        out=[a]
        for j in range(1,n):out.append(out[-1]+2*p*rng.randrange(1,4))
        return out
    I=sites(3)
    J=sites(I[-1]+27)
    X,Y=(I,J) if lower else (J,I)
    if reverse:Y=Y[::-1]
    limit=J[-1]+4
    if reflect:
        X=[limit-a for a in X][::-1]
        Y=[limit-a for a in Y][::-1]
    i=n//2
    if X[0]>max(Y):q=n-1
    else:q=Y.index(max(Y))
    inds=line(i,q)
    triples=[inds[3*j+1:3*j+4] for j in range(g)]
    assert all(i not in a and q not in a and len(a)==3 for a in triples)
    def rung(a):
        return [X[a]]+[('r',a,j) for j in range(p-1)]+[Y[a]]
    def path(choices):
        out=[X[i]]
        for tri,(j,k) in zip(triples,choices):
            if j==k:continue
            a,b=tri[j],tri[k]
            out=stitch(out,line(out[-1],X[a]),rung(a),line(Y[a],Y[b]),rung(b)[::-1])
        if X[0]>max(Y):
            out=stitch(out,line(out[-1],limit))
        else:out=stitch(out,line(out[-1],X[q]),rung(q),line(Y[q],limit))
        assert len(set(out))==len(out)
        return len(out)
    options=[(0,0),(0,1),(1,2),(0,2)]
    base=path([(0,0)]*g)
    attainable={0}
    for tri in triples:
        gains=[0]+[2*p+abs(Y[tri[j]]-Y[tri[k]])-abs(X[tri[j]]-X[tri[k]]) for j,k in options[1:]]
        assert gcd(*gains)==2*p
        attainable={(a+b)%g for a in attainable for b in gains}
    assert len({(a+v)%g for a in attainable for v in range(2*p)})==g
    choices=[rng.choice(options) for _ in range(g)]
    actual=path(choices)
    assert (actual-base)%(2*p)==0

def run():
    rng=Random(93129)
    n=0
    for p in range(1,12):
        for g in range(1,23):
            for flags in range(8):
                check(p,g,flags&1,flags&2,flags&4,rng)
                n+=1
    print("endpoint layouts and residue checks:",n)
if __name__=="__main__":run()
