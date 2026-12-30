"""Finite controls for occupied_bypass. Run python -B check_occupied_bypass.py."""

from itertools import product, permutations, combinations
from math import ceil


def one_cycle(edges):
    incidence = {}
    for u,v in edges:
        assert u != v
        incidence.setdefault(u, []).append(v)
        incidence.setdefault(v, []).append(u)
    if not all(len(n)==2 for n in incidence.values()):return False
    seen=set()
    todo=[edges[0][0]]
    while todo:
        x=todo.pop()
        if x not in seen:
            seen.add(x)
            todo.extend(incidence[x])
    return seen==set(incidence)


def edges(path):
    return [*zip(path,path[1:])]


def intersection_switch():
    # Record complete vertex paths, including both old labels as true vertices.
    exterior = [('y+','z-'),('z+','a'),('b','y-')]
    tests=0
    for a_receives in ('y','z'):
        for n,m,p in product(range(1,7),repeat=3):
            yleg=[f'Y{i}' for i in range(n)]
            zleg=[f'Z{i}' for i in range(m)]
            bridge=[f'P{i}' for i in range(p)]
            if a_receives=='z':
                joins=[['a',*zleg,'z','z-'],['b',*yleg,'y','y+'],['y-',*bridge,'z+']]
            else:
                joins=[['a',*yleg,'y','y-'],['b',*zleg,'z','z-'],['y+',*bridge,'z+']]
            assert one_cycle(exterior + [e for path in joins for e in edges(path)])
            tests+=1
    print('overlapping bypass tests', tests)


def one_label():
    exterior=[('v','a'),('b','u')]
    tests=0
    for hit_a,hit_b in product((0,1),repeat=2):
        for n,m in product(range(1,9),repeat=2):
            P=[f'P{i}' for i in range(n)]
            Q=[f'Q{i}' for i in range(m)]
            if not hit_a and not hit_b:
                joins=[['a',*P,'y',*Q,'b'],['u','s','v']]
            elif hit_a and hit_b:
                joins=[['a',*P,'s',*Q,'b'],['u','y','v']]
            elif hit_a:
                joins=[['u','s',*P,'a'],['v','y',*Q,'b']]
            else:
                joins=[['v','s',*Q,'b'],['u','y',*P,'a']]
            assert one_cycle(exterior + [e for path in joins for e in edges(path)])
            tests+=1
    print('one-label route tests', tests)


def reversals():
    # Labels meeting the same two bins cross in the bad order.
    encounters=0
    for d in range(2,9):
        for bits in product((0,1),repeat=d):
            anybad=False
            for i,j in combinations(range(d),2):
                order=['a','b'] if bits[i]==0 else ['b','a']
                order+=['A','B'] if bits[j]==0 else ['B','A']
                old=[(order[1],order[2]),(order[3],order[0])]
                turned=old+edges(['a','y','A'])+edges(['b','z','B'])
                assert one_cycle(turned)==(bits[i]==bits[j])
                anybad|=one_cycle(turned)
                encounters+=1
            if d>=3:assert anybad
    # Four alternating pairs of starts in the eight-position test.
    assert one_cycle([(1,6),(2,5),(3,8),(4,7),(2,3),(4,5),(6,7),(8,1)])
    print('two-bin comparisons',encounters,'plus the alternating four-link test')


def sampling():
    tests=0
    for t in (16,32,64,128,256,512,1024,2048):
        for n in range(t,2*t):
            pairs=n*(n-1)//2-2*n
            probability=pairs*(1/(2*t))**2*(1-1/(2*t))**(n-2)
            assert probability>0.02
            tests+=1
    print('sampling lower bounds',tests)


if __name__=='__main__':
    intersection_switch()
    one_label()
    reversals()
    sampling()
