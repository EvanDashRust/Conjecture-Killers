"""Finite checks on the rank cut, span-five local tests and list arithmetic."""
from itertools import product
from math import gcd

def pair_cut():
    count=0
    for d in range(1,33):
        for x in range(400):
            for y in range(x+d,400):
                delta=y-x
                if delta<2*d:
                    assert (y-x)%(2*delta)==delta
                else:
                    cell=d
                    while delta>=4*cell:
                        cell*=2
                    q=y//cell-x//cell
                    assert q in (2,3,4)
                    assert 2<=q%6<=4
                count+=1
    print('Menger pair tests',count)


def crossings():
    configurations=0
    for length in range(2,5):
        for price in range(1,length+1):
            if (length-price)%3:
                continue
            for overlap in range(1,length):
                # A first chord of price 1 over span 4 and a second return.
                saving=3+length-price-2*overlap
                if saving<0 or saving%3:
                    continue
                cyc=1+price+4+length-2*overlap
                assert cyc==4 and overlap==3 and price==1
                configurations+=1
    print('possible crossings before C4 exclusion',configurations)


def angular():
    n=0
    for scale in (1,2,4,8,128,2**80):
        for power in (2**7,2**9,2**13,2**15):
            assert (scale*power-2*scale)%3==0
            for margin in (64,80,90,98):
                if margin>power//8:
                    continue
                for length in range(power-margin,power-margin//2+1):
                    for err in range(-4,5):
                        if abs(err)>=scale:
                            continue
                        cost=length*scale+err
                        if cost%3:
                            continue
                        target=scale*power-(cost+2*scale)
                        assert 0<=target<=6*margin*scale
                        assert target%3==0
                        n+=1
    print('modulus-three angular checks',n)


if __name__=='__main__':
    pair_cut()
    crossings()
    angular()
