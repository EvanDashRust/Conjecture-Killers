"""Decide if some ring of at least three copies of a given two-pole misses every dyadic."""
import argparse
from heapq import heappop,heappush
from itertools import combinations
import json
from math import gcd


def hit(bits):
    power=4
    while power<bits.bit_length():
        if bits>>power&1:return True
        power*=2
    return False


def finite_misses(A,stop):
    bits=1;missing=[]
    for n in range(1,stop):
        b=0
        for a in A:b|=bits<<a
        bits=b
        if n>=3 and not hit(b):missing.append(n)
    return missing


def apery(C):
    D=max(C);best=[None]*D;best[0]=(0,0);queue=[(0,0,0)]
    while queue:
        z,h,r=heappop(queue)
        if best[r]!=(z,h):continue
        for s in C:
            if s==0:continue
            q=(r+s)%D;t=(z+s,h+1)
            if best[q] is None or t<best[q]:
                best[q]=t;heappush(queue,(*t,q))
    assert all(v is not None for v in best)
    return best


def orbit(mod):
    track={};v=1%mod
    while v not in track:
        track[v]=len(track);v=2*v%mod
    return {r for r,j in track.items() if j>=track[v]}


def solve(A):
    A=tuple(sorted(set(A)))
    if not A or A[0]<1:raise ValueError('positive charges required')
    a=A[0];b=A[-1]
    if a==b:return dict(infinite=True,reason='one charge',witness=3)
    g=gcd(*(x-a for x in A));odd=g
    while odd%2==0:odd//=2
    if odd>1:return dict(infinite=True,reason='odd divisor of differences',witness=odd)
    if a%g:
        return dict(infinite=True,reason='fixed 2-adic valuation at odd copy counts',witness=3)
    A=tuple(x//g for x in A);a=A[0];b=A[-1];D=b-a
    if b<2*a:
        P=1
        while True:
            n=max(3,P//a+1)
            if n*b<2*P:return dict(infinite=True,reason='strictly narrow span',witness=n)
            P*=2
    lower=apery([x-a for x in A])
    K=max(max(z,h*D-z) for z,h in lower)
    if b>2*a:
        M=max(3,(3*K+b-2*a-1)//(b-2*a))
        return dict(infinite=False,reason='strictly wide span',threshold=M,misses=finite_misses(A,M))
    upper=apery([b-x for x in A])
    M=max(3,K+1)
    low_orbit=orbit(a);up_orbit=orbit(2*a)
    d=[z for z in range(1,K) if z<lower[z%D][0] and z%a in low_orbit]
    e=[z for z in range(1,K) if z<upper[z%D][0] and (-z)%(2*a) in up_orbit]
    small=finite_misses(A,M)
    out=dict(infinite=bool(d or e),reason='critical span',normalized_a=a,threshold=M,
             misses_below_threshold=small,lower_gaps=d,upper_gaps=e)
    if not (d or e):
        out['misses']=small;return out
    power=1
    while True:
        witness=[(power-z)//a for z in d if (power-z)%a==0 and (power-z)//a>=M]
        witness.extend((power+z)//(2*a) for z in e if (power+z)%(2*a)==0 and (power+z)//(2*a)>=M)
        if witness:
            out['witness']=min(witness);return out
        power*=2


def tests():
    cases=checks=0
    for size in range(1,10):
        for A in combinations(range(2,11),size):
            ans=solve(A);M=max(90,ans.get('witness',0)+1,ans.get('threshold',0)+15)
            missed=set(finite_misses(A,M));cases+=1
            if not ans['infinite']:
                assert missed==set(ans['misses']),(A,ans,missed)
            else:assert ans['witness'] in missed,(A,ans,missed)
            if ans['reason']!='critical span':continue
            a=ans['normalized_a']
            for n in range(ans['threshold'],M):
                p=1<<(n*a-1).bit_length()
                pred=p-n*a in ans['lower_gaps'] or 2*n*a-p in ans['upper_gaps']
                assert pred==(n in missed),(A,n,p,ans,missed)
                checks+=1
    print(cases,'spectra;',checks,'critical-span copy counts checked independently')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('charges',type=int,nargs='*');parser.add_argument('--test',action='store_true')
    arg=parser.parse_args()
    if arg.test:tests()
    if arg.charges:print(json.dumps(solve(arg.charges),indent=2))
