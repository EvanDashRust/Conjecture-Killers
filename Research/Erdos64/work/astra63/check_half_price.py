"""Abstract retained/deletion packet checks for check_half_mixed.cpp.
The root's children are represented by their actual price and net gain.
Every simple-root occurrence in the programs has price and gain in these domains.
"""
from itertools import combinations_with_replacement,product

P=(0,6,9,12)
onecut=list(product(P,range(13)))
def exposed(x,p):
    price,loss=x
    return max(0,p*price//12-loss)

def check():
    cases=0
    for degree in range(3):
        for children in combinations_with_replacement(onecut,degree):
            a=sum(exposed(x,12) for x in children)
            smallest=0
            if len(children)==2:
                (p,g),(q,h)=children
                smallest=max(0,p*q//12-g-h)
                assert smallest==max(0,exposed((p,g),q)-h)
                assert smallest>=a-12
            for s in onecut:
                p,g=s
                leg=max([0]+[exposed(x,p) for x in children])
                reverse=max([0]+[exposed(s,x[0])-x[1] for x in children])
                assert max(0,leg-g)==reverse
                # This identity holds for every actual root gain t>=smallest.
                lhs=max(0,max(leg,a-12+p)-smallest-g)
                rhs=max(0,reverse-smallest,exposed(s,12)+a-12-smallest)
                assert lhs==rhs
                cases+=1
    print('Price orientation tests',cases)
if __name__=='__main__':
    assert __debug__
    check()
