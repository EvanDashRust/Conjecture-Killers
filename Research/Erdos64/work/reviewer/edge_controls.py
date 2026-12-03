"""Independent comparisons for the native cubic-census checker."""
from edge_check import build,HERE
import ctypes as ct
from random import Random
from two_defects import has_cycle


def encode(g):
    bits=[bool(g[i] & (1<<j)) for i in range(len(g)) for j in range(i)]
    bits.extend([False]*((-len(bits))%6))
    return bytes([len(g)+63]+[63+sum(int(x)<<(5-b) for b,x in enumerate(bits[i:i+6])) for i in range(0,len(bits),6)])


def main():
    build()
    dll=ct.CDLL(str(HERE/"edge_check.dll"))
    fn=dll.check_general
    fn.argtypes=[ct.c_char_p,ct.c_int,ct.c_int,ct.c_int]
    rng=Random(1512)
    for n in range(3,27):
        cycle=[(1<<((i+1)%n)) | (1<<((i-1)%n)) for i in range(n)]
        s=encode(cycle)
        assert fn(s,n,-1,-1)==(n if n in (4,8,16) else 0)
        for i in range(n):
            assert fn(s,n,i,(i+1)%n)==0
    for n in range(4,20):
        for case in range(40):
            g=[0]*n
            for i in range(n):
                for j in range(i):
                    if rng.random()<2.5/n:
                        g[i] |= 1<<j
                        g[j] |= 1<<i
            s=encode(g)
            i,j=rng.sample(range(n),2)
            g[i] &= ~(1<<j)
            g[j] &= ~(1<<i)
            expected=next((k for k in (4,8,16) if has_cycle(g,k)),0)
            assert fn(s,n,i,j)==expected
    print("Polygon, deleted-edge and 640 independent random-graph controls passed.")

if __name__=="__main__":
    main()
