"""Order and congruence tests for reversed_tripod_rungs.md. Requires only Python 3."""
from itertools import product
from collections import Counter

def line(i,j):
    s=1 if i<j else -1
    return list(range(i,j+s,s))

def combine(*parts):
    out=[]
    for p in parts:
        if out:
            assert p[0]==out[-1]
            out.extend(p[1:])
        else:
            out.extend(p)
    return out

def prepare(inward):
    # Three nodes with X[0..11] and Z[0..11] within each, separated by gaps.
    global x,y,z,near_edges
    x,y,z={},{},{}
    for i in range(36):
        s=i//12
        x[i]=40+s*100+3*(i%12)+inward
        y[i]=40+s*100+3*(i%12)+1-inward
        z[i]=123+s*100-2*(i%12)
    near_edges={min(x[i],y[i]) for i in range(36)}

def cross(i):
    return [x[i],("w",i),z[i]]

def access(p,q,k):
    return [p,("e",k),q]

def layouts():
    first,last=0,380
    # Each case designates its free six-place segment by first index 3,
    # 15 or 27 on a named rail, for actual two-turn tests later.
    def surround(p):
        return combine(line(first,p[0]),p,line(p[-1],last))
    yield ("left",surround(combine(access(10,x[10],10),line(x[10],x[1]),cross(1))),3,x)
    yield ("middle",surround(combine(access(x[0],93,0),line(93,x[2]),cross(2))),3,x)
    yield ("right",surround(combine(cross(0),line(z[0],z[2]),cross(2)[::-1],
                                    line(x[2],x[10]),access(x[10],134,10))),3,x)
    yield ("f before",surround(combine(access(5,x[10],10),line(x[10],13),
                        access(13,z[1],1))),3,x)
    yield ("f after",surround(combine(access(x[1],135,1),line(135,z[10]),
                        access(z[10],139,10))),3,z)
    yield ("f before, distant",surround(combine(access(5,x[10],10),line(x[10],13),
                        access(13,z[34],34))),3,x)
    yield ("f after, distant",surround(combine(access(x[1],335,1),line(335,z[34]),
                        access(z[34],369,34))),27,z)
    # Off-rail label cycle with one skipped auxiliary node on either side.
    yield ("off rail",surround(combine(cross(0),line(z[0],x[12]),
                      access(x[12],-1,12),access(-1,x[3],3),line(x[3],x[7]),
                      access(x[7],-2,7),access(-2,x[27],27),line(x[27],x[31]),
                      access(x[31],-3,31),access(-3,x[22],22),line(x[22],x[14]),
                      cross(14),line(z[14],x[24]),cross(24))),15,x)

def cost(p,a,b,d):
    w=0
    for s,t in zip(p,p[1:]):
        if isinstance(s,tuple) or isinstance(t,tuple):
            (kind,i),u=(s,t) if isinstance(s,tuple) else (t,s)
            if kind=="e":
                w+=1
            else:
                w+={x[i]:a,y[i]:b,z[i]:40+i}[u]
        else:
            assert abs(s-t)==1
            w+=d if min(s,t) in near_edges else 1
    return w

def detour(p,k,rail,variant,side):
    i,j=k+1,k+4
    if rail is x:
        lo=min(x[k],y[k])
        hi=max(x[k+5],y[k+5])
        directed=(-1,1)
    else:
        lo,hi=z[k],z[k+5]
        directed=(1,-1)
    # The two stations are listed in X order, regardless of the traversal.
    piv=(i,j)[side]
    h=piv+directed[side]
    def tip(r):
        return y[r] if r==piv and variant&1 else x[r]
    if rail is x:
        mid=combine(line(lo,tip(i)),[tip(i),("w",i),z[i]],line(z[i],z[j]),
                    [z[j],("w",j),tip(j)],line(tip(j),hi))
    else:
        mid=combine(line(lo,z[i]),[z[i],("w",i),tip(i)],line(tip(i),tip(j)),
                    [tip(j),("w",j),z[j]],line(z[j],hi))
    if variant&2:
        s,t=sorted((mid.index(x[h]),mid.index(y[h])))
        assert s+1==t
        mid.insert(t,("w",h))
    if p.index(lo)>p.index(hi):
        lo,hi,mid=hi,lo,mid[::-1]
    s,t=p.index(lo),p.index(hi)
    assert p[s:t+1]==line(lo,hi)
    out=p[:s]+mid+p[t+1:]
    assert len(out)==len(set(out)) and out[0]==0 and out[-1]==380
    return out,directed[side]*(y[piv]-x[piv])>0

def test():
    counts=Counter()
    for inward in (False,True):
        prepare(inward)
        for name,p,k,rail in layouts():
            assert len(p)==len(set(p)),name
            # A protected f on the reversed portion is still an edge.
            if name.startswith("f "):
                f=22 if "before" in name else (327 if "distant" in name else 129)
                assert p[p.index(f)-1]==f+1
            for side in range(2):
                paths=[]
                for variant in range(4):
                    q,toward=detour(p,k,rail,variant,side)
                    paths.append(q)
                for a,b,e in product(range(1,3),range(1,7),range(4)):
                    d=a+b+e
                    l=[cost(q,a,b,d) for q in paths]
                    assert l[2]-l[0]==-e and l[3]-l[1]==-e
                    if toward:
                        assert l[1]-l[2]==-2*a
                    else:
                        assert l[3]-l[0]==2*b
                    counts[name]+=1
    return counts

def arithmetic():
    n=0
    for a,b,e in product(range(1,3),range(1,41),range(41)):
        d=a+b+e
        for g in range(3,2*max(a,b)+1):
            if (2*a%g and 2*b%g) or e%g:
                continue
            for sign in (-1,1):
                vals={0,1}
                if a==2:
                    vals|={(v+b+sign*d)%g for v in vals}
                for r in (a,b):
                    vals={(v+2*j*r)%g for v in vals for j in range(g)}
                assert len(vals)==g
                n+=1
    return n

if __name__=="__main__":
    print("reversed passage tests:",sorted(test().items()))
    print("residue completions:",arithmetic())
