"""Decide whether t>=2 copies of a two-pole have no dyadic traversing cycle.

Input lengths are d+1, with d the simple port-to-port path lengths in the pole.
A return of None certifies a dyadic traversing cycle for every t>=2.
"""
from collections import deque
from functools import reduce
from math import gcd
import argparse


def dyadic(x):
    return x>0 and x&(x-1)==0


def exact(A, t):
    # A set bit records an attainable sum. Endpoint positivity ensures the
    # only candidate powers are in [t min A, t max A].
    attained=1
    for _ in range(t):
        nxt=0
        for a in A:nxt|=attained<<a
        attained=nxt
    return any(attained>>(1<<k)&1 for k in range((t*max(A)).bit_length()))


def saturation(A):
    a,b=min(A),max(A)
    B=sorted(x-a for x in A if a<x<b)
    H=b-a
    reps={0:(0,0)}
    q=deque([0])
    while q:
        r=q.popleft()
        x,k=reps[r]
        for u in B:
            v=(r+u)%H
            if v not in reps:
                reps[v]=(x+u,k+1)
                q.append(v)
    assert len(reps)==H
    return max(x for x,k in reps.values()),max(H*k-x for x,k in reps.values())


def gaps(coins, bound):
    reached={0}
    for x in range(bound+1):
        if x in reached:
            reached.update(x+c for c in coins if c and x+c<=bound)
    return set(range(1,bound+1))-reached


def match_power(modulus, residue, target_minimum):
    """Find a power of two >=target_minimum in this residue, or certify none."""
    e=max(0,(target_minimum-1).bit_length())
    current=pow(2,e,modulus)
    seen=set()
    while current not in seen:
        if current==residue%modulus:return 1<<e
        seen.add(current)
        current=2*current%modulus
        e+=1
    return None


def first_witness(A):
    A=sorted(set(A))
    assert A and A[0]>0
    a,b=A[0],A[-1]
    if a==b:return 3
    h=reduce(gcd,(x-a for x in A),0)
    odd=h//(h&-h)
    if odd>1:return odd
    if a%h:return 3
    A=[x//h for x in A]
    a,b=A[0],A[-1]
    if b<2*a:
        p=2
        while True:
            t=max(2,p//a+1)
            if t*b<2*p:return t
            p*=2
    W,U=saturation(A)
    if b>2*a:
        upper=(2*W+U+b-2*a-1)//(b-2*a)
        return next((t for t in range(2,upper) if not exact(A,t)),None)
    threshold=max(2,W,U)
    for t in range(2,threshold):
        if not exact(A,t):return t
    lower=[x-a for x in A]
    upper=[b-x for x in A]
    for s in gaps(lower,W):
        p=match_power(a,s,threshold*a+s)
        if p is not None:return (p-s)//a
    for s in gaps(upper,U):
        p=match_power(b,-s,threshold*b-s)
        if p is not None:return (p+s)//b
    return None


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('lengths',type=int,nargs='+')
    args=parser.parse_args()
    print(first_witness(args.lengths))
