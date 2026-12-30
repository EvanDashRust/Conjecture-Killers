"""Independent orbit-sum arithmetic for symmetric_degree.md, Python 3.10+."""
from functools import lru_cache
from itertools import permutations

def toggle(s,x):
    if x in s:s.remove(x)
    else:s.add(x)

@lru_cache(None)
def profile(length):
    # Path edge counts are positive, whole cycle counts negative.
    tab=set()
    for bits in range(2**length-1):
        word=format(bits,'0%db'%length)
        p=word.index("0")
        paths=(word[p:]+word[:p]).split("0")
        toggle(tab,tuple(sorted(len(t) for t in paths if t)))
    toggle(tab,(-length,))
    return tab

def degree(shape):
    return sum(map(abs,shape))

def orbit_sum(words):
    out=set()
    for w in words:
        tab={()}
        for d in w:
            fresh=set()
            for x in tab:
                for y in profile(d):
                    toggle(fresh,tuple(sorted(x+y)))
            tab=fresh
        out^=tab
    return out

def test(N,k,step):
    assert N>=8 and N&(N-1)==0 and step*(k-1)<N//2
    words=set()
    for p in permutations(range(k)):
        w=tuple(sorted(N+step*(i-p[i]) for i in range(k) if p[i]!=i))
        assert sum(w)==N*len(w) and all(l&(l-1) for l in w)
        toggle(words,w)
    assert () in words
    out=orbit_sum(words)
    target=(k-1)*(N-step)
    assert min(map(degree,out))==target and (step-N,)*(k-1) in out
    print('N k step',N,k,step,'supports after cancellation',len(words),'first order',target)

if __name__=='__main__':
    assert __debug__
    old=((),(3,),(3,3,3),(3,5),(3,7),(5,),(5,5),(7,))
    assert min(map(degree,orbit_sum(old)))==6
    print('ten-site seed first order',6)
    for k in (2,3,4):
        test(8,k,1)
    test(8,2,2)
    test(8,2,3)
    test(16,2,2)
    test(16,3,1)
