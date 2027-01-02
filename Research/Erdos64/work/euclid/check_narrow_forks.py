"""Small full binary trees, dyadic masks, separated positions."""
from collections import Counter
from itertools import product
from math import comb
from random import Random


def rank_test():
    # Exact attainable (height, leaves, rank) states through height 11.
    frontier = {(1,0)}
    count = 0
    for h in range(1,12):
        prev=frontier
        frontier=prev | {(l+k,max(r,t)+int(r==t))
                         for l,r in prev for k,t in prev}
        for l,r in frontier:
            assert l <= sum(comb(h,j) for j in range(r+1))
            count += 1
        for r in range(h+1):
            assert (sum(comb(h,j) for j in range(r+1)),r) in frontier
    return count


def power(k):
    return k>=4 and k&(k-1)==0


def menu_test(cnt):
    for item in product(range(4),repeat=8):
        b={i+1 for i,m in enumerate(item) if m&1}
        c={i+1 for i,m in enumerate(item) if m&2}
        if not b or not c or any(power(x+y) for x in b for y in c):
            continue
        a=b|c
        hit={x for x in a if any(power(x+y) for y in a)}
        assert hit<=b^c
        assert len(b^c)<=2*(len(a)-min(len(b),len(c)))
        cnt["menu pairs"]+=1
        cnt["distinct price hits"]+=len(hit)


def reflection(cnt):
    rng=Random(640519)
    for p in list(range(600,820))+[2**i+j for i in range(10,23) for j in range(-4,5)]:
        margin=p//500
        near=(11*margin,12*margin)
        far=(31*margin,39*margin)
        for a in [0,p,p-1,p-2*near[1],*(rng.randrange(1,p+1) for _ in range(100))]:
            def works(r):
                lo=a+2*r+margin
                D=1<<(lo-1).bit_length()
                if D>a+2*r+p-margin:
                    return False
                x=D-2*r-a
                assert margin<=x<=p-margin
                return True
            # The proof only needs far>2*near+2*margin.
            for i in near:
                for j in far:
                    assert works(i) or works(j)
                    cnt["reflections"]+=1
                    cnt["bad near"]+=int(not works(i))
                    cnt["bad far"]+=int(not works(j))


if __name__=="__main__":
    cnt=Counter()
    cnt["height-leaf-rank states"]=rank_test()
    menu_test(cnt)
    reflection(cnt)
    print("Binary rank through depth 11. Every pair of subsets of [1,8]. Integer centers either side of powers.")
    print(sorted(cnt.items()))
