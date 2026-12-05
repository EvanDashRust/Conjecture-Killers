"""Exhaust the all-bad-inversion claim and check the physical affine-tail cycles."""
from argparse import ArgumentParser
from itertools import permutations


def good(pi):
    return [(i,j) for i in range(len(pi)) for j in range(i+1,len(pi))
            if pi[i]>pi[j] and (2-(j-i)-(pi[i]-pi[j]))%4]


def check_words(limit):
    for n in range(2,limit+1):
        squarefree=0
        for pi in permutations(range(n)):
            if any(abs(x-y)==1 for x,y in zip(pi,pi[1:])):
                continue
            squarefree+=1
            assert good(pi),pi
        print('order',n,'square-free permutations',squarefree,'all have a good switch')


def affine_cycle(offset):
    # pi(even)=even+offset, pi(odd)=odd on the bi-infinite line.
    assert offset>=6 and offset%4==2
    n=offset
    cycle=[(0,i) for i in range(5)]+[(1,n+4),(1,n+5)]
    cycle += [(0,i) for i in range(n+5,n-2,-1)]+[(1,n-1),(1,n)]
    assert len(cycle)==len(set(cycle))==16
    for (r,i),(s,j) in zip(cycle,cycle[1:]+cycle[:1]):
        if r==s:
            assert abs(i-j)==1
        else:
            left,right=(i,j) if r==0 else (j,i)
            assert right==left+(offset if left%2==0 else 0)
    return cycle


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--limit',type=int,default=9)
    args=p.parse_args()
    check_words(args.limit)
    for g in range(6,259,4):
        affine_cycle(g)
    print('64 affine separations, each a literal C16; first:',affine_cycle(6))
