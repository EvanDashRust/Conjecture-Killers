from pole_covers import graph6,LIB,bits
from quotient_network import path_list
from itertools import product
from collections import Counter
def sets():
    D={}
    for typ in ('A7','H15'):
        g=graph6(LIB[typ]);V=set(range(len(g)));ports=[i for i,w in enumerate(g) if w.bit_count()==2]
        for u,row in enumerate(g):
            for v in bits(row):
                if v<=u or (typ=='H15' and (u,v)!=(5,6)):continue
                h=g.copy();h[u]^=1<<v;h[v]^=1<<u;loops=path_list(h,V,u,v)
                for s in ports:
                    T=set()
                    for c in loops:
                        for z in c:
                            if s in c and s!=z:continue
                            for p in path_list(g,(V-set(c))|{z},s,z):T.add(len(c)+2*(len(p)-1))
                    D[typ,u,v,s]=T
    return D
if __name__=='__main__':
    D=sets()
    for r in range(10):
        for b in range(r+1):
            fails=Counter()
            for (k,A),(j,B) in product(D.items(),repeat=2):
                if not any(8*r+4*b<=p-(x+y+2)<=14*r+16*b for x in A for y in B for p in (8,16,32,64,128,256,512)):
                    fails[k[0],j[0]]+=1
            if fails: print(r,b,fails)
