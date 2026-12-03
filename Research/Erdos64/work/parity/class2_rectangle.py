from nonabelian_intervals import *
from math import gcd
def check(A,B,r,s,q,K,specific):
    T,L=A;V,W=B;base=plus(plus(T,V),range(4+8*r+4*s,5+14*r+14*s))
    a=base;Rs=[]
    for k in range(1,K+1):
        b=a
        for j in range(1,K+1):
            d=gcd(q,k*j)
            for l,u in intervals(b):
                if specific and (1<<(2*(q//d)*l-1).bit_length())<=2*(q//d)*u:return True
                Rs.extend((Fraction(l<<e,d),Fraction(u<<e,d)) for e in range(6))
            b=plus(b,W)
        a=plus(a,L)
    return any(u>=2*l for l,u in union(Rs))
def run():
    rows=typed()
    for q,K,specific in [(3,2,True),(5,3,False),(15,3,False),(9,3,False)]:
        bad=[]
        for r in range(4):
            for s in range(r+1):
                for A,B in combinations_with_replacement(rows,2):
                    if not check(A,B,r,s,q,K,specific):bad.append((r,s,rows[A][0],rows[B][0]))
        print('q,K,specific',q,K,specific,'failed',len(bad),bad[:7],flush=True)
if __name__=='__main__':run()
