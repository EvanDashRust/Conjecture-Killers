"""Local packing bounds for matched short ears against an intersecting rim.
Python 3.10+, standard library only.
"""
from functools import lru_cache
from itertools import product

def forbidden(j):
    d=1<<(j-1).bit_length()
    return j==d or 3*j<2*d

def compatible(x,y):
    # vertices are twice center, integral span, ear price
    c=abs(x[0]-y[0]); s=abs(x[1]-y[1]); p=x[2]+y[2]
    return c!=s and (c<s or c<=p) and not forbidden(max(c,s)+p)

def clique(vertices):
    n=len(vertices)
    W=[1+(p==1) for x,d,p in vertices]
    graph=[0]*n
    for i,x in enumerate(vertices):
        for j in range(i):
            if compatible(x,vertices[j]):
                graph[i]|=1<<j;graph[j]|=1<<i
    @lru_cache(None)
    def branch(v):
        if not v:return 0
        i=v.bit_length()-1
        return max(branch(v^(1<<i)),W[i]+branch(v&graph[i]))
    return branch((1<<n)-1),branch.cache_info().currsize

def narrow(width):
    best=0;states=0
    # put one of the records of least span at doubled center zero,
    # taking the first center among those with that span
    for p in [1,2,3]:
        x=(0,0,p)
        V=[]
        for d in range(width):
            for c in range(-max(width,6),max(width,6)+1):
                if (c+d)%2 or (not d and c<=0):continue
                for q in [1,2,3]:
                    y=(c,d,q)
                    if compatible(x,y):V.append(y)
        z,s=clique(V);states+=s
        best=max(best,z+1+(p==1))
    print('span units, maximum weight, states',width,best,states)
    return best

def broad():
    w=18;N=19
    ban=[i for i in range(1,N) if i*w-w+1>6 and
         all(forbidden(d+p) for d in range(i*w-w+1,i*w+w) for p in range(2,7))]
    flag=sum(1<<i for i in ban)
    @lru_cache(None)
    def maximum(S):
        if not S:return 0
        S>>=(S&-S).bit_length()-1
        return max(maximum(S>>1),1+maximum((S&~flag)>>1))
    z=maximum((1<<N)-1)
    print('span blocks, excluded block gaps, maximum occupied',N,ban,z)
    return z

def matching_check(N=15):
    n=0
    for size in range(3,N+1):
        for m in range(1,1<<size):
            s=bin(m)[2:].zfill(size)
            if '000' in s+s:continue
            # '1' a selected far edge. Ignore all nonedges in this check.
            if '0' not in s:
                score=size//2
            else:
                i=s.index('0')
                score=sum((len(w)+1)//2 for w in (s[i:]+s[:i]).split('0'))
            assert size<=4*score
            n+=1
    print('cyclic far-edge words',n)

if __name__=='__main__':
    assert narrow(3)==4 and narrow(18)==10 and broad()==8
    matching_check()
    for a in [683,2731]:
        m=4*a-1
        for p in [1,2,3]:
            possible={d for d in range(1,2*a) if d>p and not forbidden(p+d)
                and not forbidden(m+p-d)}
            expected=set(range(a+p+1,(3*a-3)//2-p+1))|set(range(2*a-p,2*a))
            assert possible==expected
        for u,v in product([0,1],repeat=2):
            p=u+v+1
            dom=[d for d in range(1,p+1) if not forbidden(d+p)]
            assert dom==[2*p-3] if p>=2 else dom==[]
    print('short and far span sets verified')
