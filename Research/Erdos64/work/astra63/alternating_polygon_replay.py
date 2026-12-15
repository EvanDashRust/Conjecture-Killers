"""Exact local simple paths and independent sums, including the short circuit cases."""
from itertools import combinations, combinations_with_replacement
from collections import Counter

NAMES = ['pent-adj','pent-diag','hept-1','hept-2','hept-3','F-outer','F-middle']
MENUS = [(1,4),(2,3),(1,6),(2,5),(3,4),(1,4,5,6),(2,3,5,6,7)]
F_MIXED=(3,4,6,7)


def f_table():
    g=[{1,4,5},{0,2},{1,3,6},{2,4},{3,0},{0,6,7},{2,5,7},{5,6}]
    def rec(path,dst):
        if path[-1]==dst:
            return {len(path)-1}
        return set().union(*(rec(path+[v],dst) for v in g[path[-1]]-set(path)))
    actual={pair:sorted(rec([pair[0]],pair[1])) for pair in combinations((1,3,4,7),2)}
    assert actual=={(1,3):[2,3,5,6,7],(1,4):[2,3,5,6,7],
                    (3,4):[1,4,5,6],(1,7):[3,4,6,7],
                    (3,7):[3,4,5,6,7],(4,7):[3,4,5,6,7]}
    print('F, all simple internal routes:',actual)


def verify(h):
    misses=[]
    for a in range(h+1):
        c=h-a
        for turns in combinations_with_replacement(range(len(MENUS)),a):
            t=sum(i in (1,3,4) for i in turns)
            if t>2:
                continue
            x=set(range(3*a+c,4*a+c+1))
            for m in [MENUS[i] for i in turns]+[F_MIXED]*c:
                x={u+v for u in x for v in m}
            b=sum(i>=5 for i in turns)
            j=turns.count(6)
            w=sum(2<=i<=4 for i in turns)
            delta=sum((0,1,0,1,2,0,0)[i] for i in turns)
            assert min(x)==4*h+j+delta and max(x)==8*h+2*b+j+2*w-delta
            if h>=4 or not w:
                assert len(x)==1+max(x)-min(x)
            if not any(n>=4 and n&(n-1)==0 for n in x):
                misses.append((t,tuple(NAMES[i] for i in turns),c))
                if t<=1:
                    assert (h==3 and turns==(2,2,2)) or (
                        t==1 and h&(h-1)==0 and b==0 and w==0)
    return misses


if __name__=='__main__':
    f_table()
    for h in (2,3,4,5,6,8):
        misses=verify(h)
        print('h',h,'misses by bad count',sorted(Counter(v[0] for v in misses).items()))
        if h<=3:
            for case in misses:
                print(case)
