"""No order cutoff. Carry reduction, two valuations and physical chord tests."""
from functools import lru_cache
from itertools import product,combinations
@lru_cache(None)
def solve(c,i,j):
    out={(0,0)} if not c else set()
    for a,b in product(range(2),repeat=2):
        if not(c or a or b) or a>i or b>j:
            continue
        d=c-5*a+11*b
        if d%2:continue
        for u,v in solve(d//2,i-a,j-b):
            out.add((2*u+a,2*v+b))
    if not c:assert out=={(0,0)},(c,i,j,out)
    return out

def first():
  for z,cap in [(0,18),(1,9),(2,8)]:
    for a in range(z%2,cap+1,2):
        b=(a+3*z)//2-3
        for x in range(1+int(z%2==0),b,2):
            y=b-x
            for u,v in sorted(solve(2*(x-y)-6+3*z,x,y)):
                p=4*u+3*a-x
                if p%22:continue
                s=p//22
                m=8*s-a
                r=(m-z)//2+1
                if m<4 or s<0 or m<s:continue
                assert y==4*v-3*r+2*s
                yield z,s,a,m,r,x,y,u,v

# All retained rows here have even m and z=0 or 2.  The test below
# also allows odd m and the empty minimizing family.
def second(row):
    z,s,a,m,r,x,y,u,v=row
    budget=4*s+m-3*r
    # G is the top degree loss m-2*degree in the second polynomial.
    for G in range(1 if m%2 else 2,budget+1,2):
        possible=False
        for omitted in range(G):
            for missed in range(min(s,omitted)+1):
                D=2*(m-omitted)-(s-missed)-(m-G)//2
                if D>=4 and D%4==0 and D.bit_count()<=G-omitted:
                    possible=True
        if not possible:
            continue
        # q residual rank, w used rigid sites, surplus l-lambda.
        # An empty minimizing family has no power summands.
        if 2*max((r+1)//2,2*r-3*s)<=m-G:
            return True
        for w in range(min(s,(budget-G)//2)+1):
            for err in range(-budget,budget+1):
                q=2*(s-w)+err
                if not 0<=q<=r:
                    continue
                for surplus in range(budget//3+1):
                    length=r-q+surplus
                    if length<max(3,w) or length>m-s+w:
                        continue
                    for cost in range(1,budget+1):
                        if (length+cost)%2:
                            continue
                        D=(3*length-2*w+cost)//2
                        if D%4 or D.bit_count()>cost:
                            continue
                        if 2*(D+max((q+1)//2,2*q-3*(s-w)))<=m-G:
                            return True
    return False


@lru_cache(None)
def ok(j,s):
    # The precise turn interval avoids powers, and all-rigid
    # triangles are excluded after contracting *all* triangles.
    lo,hi=2*j-s,3*j-2*s
    return (j,s)!=(3,3) and 0<=s<=j and hi<1<<(lo-1).bit_length()


def top_rows(row):
    z,s,a,m,r,x,y,u,v=row
    items=[]
    for j in range(3,m+1):
        d=1<<((j-1).bit_length()-1)
        for k in range(max(0,s-m+j),min(j,s)+1):
            err=4*d-3*j+2*k
            if 1<=err<=x and ok(j,k):
                items.append((j,k,err))
    def visit(at,n,h,rem):
        if n+2*h==rem:
            yield ()
        if rem==0:
            return
        for idx in range(at,len(items)):
            j,k,cost=items[idx]
            if k<=h and j-k<=n-h and cost<=rem:
                for tail in visit(idx,n-j,h-k,rem-cost):
                    yield ((j,k),)+tail
    result=list(visit(0,m,s,x))
    for family in result:
        assert family
        assert sum(j-(1<<((j-1).bit_length()-1)) for j,k in family)==v
    return result

@lru_cache(None)
def allowed(j,k):
  ans=[]
  for d in range(1,j//2+1):
   for z in range(3):
    for r in range(d):
     if 0<=k-r-z<j-d:
      ans.append(((d+1,r+z),(j-d+1,k-r)))
  return ans
@lru_cache(None)
def cross(aa,bb):
 j,k=aa;m,s=bb
 opts=set()
 for a in allowed(j,k):
    for b in allowed(m,s):
        if all(ok(l+r,x+y) for (l,x),(r,y) in product(a,b)):
            opts.add((a[0][0]-1,b[0][0]-1))
 if not opts:return 1
 if not any((min(abs(u-p),j-abs(u-p)),min(abs(v-q),m-abs(v-q))) in opts
          for u,v in opts for p0,q0 in opts for p in (p0,j-p0) for q in(q0,m-q0)):
    return 2
 return min(j,m)

def lower(pair,no_two_cuts):
    j,s=pair
    if (j,s)==(5,0):
        return 5   # Every chord closes a prohibited flexible triangle.
    low=2*j-s
    D=1<<((low-1).bit_length()-1)
    a=2*D-3*j+2*s
    b=low-D
    if not (D>=8 and 1<=a<=3 and b+3<=D//2
            and 9*(b-1)<=4*(D-a) and 2*((j+2)//3)-s>=b
            and 2*(b+3)<low):
        return 0
    # q below the bound would force b units of lower saving.
    q=j-s-b+1
    if not no_two_cuts:
        q-=2*(s//2)
    return max(0,q+((q-j)%2))


def excess(row,family):
    z,s,a,m,r,x,y,u,v=row
    missed=m-sum(j for j,k in family)
    deficits=[]
    for i,t in enumerate(family):
        cap=z+3*missed
        for j,b in enumerate(family):
            if i!=j:
                cap+=cross(t,b)
        deficits.append(lower(t,z==0 and j<m)-cap)
    return max(deficits)



def last_chords(j,s):
    cases=0
    matchings=0
    for rigid in combinations(range(j),s):
        # The single outside vertex is flexible. Its three contacts
        # must realize every two-contact cycle using either arc.
        def allow(a,b,ext):
            k=sum(a<=v<=b for v in rigid)
            h=s-sum(a<v<b for v in rigid)
            return ok(b-a+1+ext,k) and ok(j-b+a+1+ext,h)
        def paired(x,p):
            nonlocal matchings
            if not x:
                matchings+=1
                yield p
                return
            a=min(x)
            for b in sorted(x-{a}):
                if b-a in (1,j-1) or not allow(a,b,0):
                    continue
                yield from paired(x-{a,b},p+[(a,b)])
        for tips in combinations(range(j),3):
            if any(not allow(a,b,1) for a,b in combinations(tips,2)):
                continue
            cases+=1
            for pairs in paired(set(range(j))-set(tips),[]):
                # Check all real simple cycles through the remaining graph.
                edges=pairs+[(v,j) for v in tips]+[(v,(v+1)%j) for v in range(j)]
                nei=[set() for i in range(j+1)]
                for a,b in edges:
                    nei[a].add(b)
                    nei[b].add(a)
                def bad(start,path):
                    for end in nei[path[-1]]:
                        if end==start and len(path)>=3:
                            if not ok(len(path),len(set(path)&set(rigid))):
                                return True
                        elif end>start and end not in path and bad(start,path+[end]):
                            return True
                    return False
                if not any(bad(i,[i]) for i in range(j+1)):
                    raise AssertionError((rigid,tips,pairs))
    print("near-spanning cycle",j,"viable triples",cases,"matchings",matchings)

if __name__=="__main__":
    rows=list(first())
    print("states in unbounded carry recursion",solve.cache_info().currsize)
    assert len(rows)==18
    # First certify the two sides used to exclude small edge cuts.
    total=0
    for row in sorted(rows,key=lambda x:(-x[0],x[2],x[1])):
        z,s,a,m,r,x,y,u,v=row
        if not second(row):
            print("second valuation eliminates",z,s,a,m)
            continue
        families=top_rows(row)
        severity=[excess(row,f) for f in families]
        print("cycle test",z,s,a,m,"families",len(families),
              "need explicit matching tests",sum(short<=0 for short in severity))
        for f,short in zip(families,severity):
            if short>0:
                continue
            assert z==0 and f in [((7,3),),((13,4),)] and m==f[0][0]+1 and s==f[0][1]
            last_chords(*f[0])
        total+=len(families)
    print("all rows excluded, families",total)
