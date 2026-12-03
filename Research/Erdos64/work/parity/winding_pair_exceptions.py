from winding_twist_pair import *
from rung_paths import findcycle
def make(e,s,p,i,r,j):
    # HNF lattice basis (i,0),(r,j); regular translations of the two poles.
    base=[*graph6(LIB['A7']),*[v<<7 for v in graph6(LIB['H15'])]]
    base[s]|=1<<(7+p);base[7+p]|=1<<s;N=len(base)
    def v(t,x,y):return N*((y%j)*i+(x-y//j*r)%i)+t
    g=[0]*(N*i*j)
    for a,row in enumerate(base):
        for b in bits(row):
            if a>=b:continue
            dx=int((a,b)==e);dy=int((a,b)==(12,13))
            for x,y in product(range(i),range(j)):
                m=v(a,x,y);n=v(b,x+dx,y+dy)
                g[m]|=1<<n;g[n]|=1<<m
    return g
if __name__=='__main__':
   import json
   out={}
   for e,s,p in product(CENT,range(3),range(3)):
       fs=classify(5,routes(rooted('A7',e,s),rooted('H15',(5,6),p),5))
       for ij in fs:
           G=make(e,s,p,*ij)
           hit=next((path for l in [4,8,16,32,64] if (path:=findcycle(G,l))),None)
           print(e,s,p,ij,len(hit) if hit else None,flush=True)
           out[str((e,s,p,ij))]=hit
   Path(__file__).with_suffix('.json').write_text(json.dumps(out))
