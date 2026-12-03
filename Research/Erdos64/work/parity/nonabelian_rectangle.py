"""Port-to-twist paths in separate copies along a noncommuting rectangle."""
from itertools import combinations_with_replacement,product
from winding_twist_pair import graph6,LIB,bits,path_list
from functools import lru_cache

def plus(A,B):return frozenset(a+b for a in A for b in B)
def alltypes():
    types={}
    for k in ['A7','H15']:
        g=graph6(LIB[k])
        es=[(u,v) for u,row in enumerate(g) for v in bits(row) if u<v] if k=='A7' else [(5,6)]
        for u,v in es:
            h=g.copy();h[u]^=1<<v;h[v]^=1<<u
            for s in range(3):
                lengths=lambda a: {len(p)-1 for p in path_list(h,set(range(len(h))),s,a)} if s!=a else {0}
                T=plus(lengths(u),lengths(v))
                types.setdefault(T,[]).append((k,u,v,s))
    return types
@lru_cache(None)
def annulus(T):
    # Conductor test: base T eventually covers its full central interval at
    # every repetition. Search an actual half-open double-window for certificates.
    R=frozenset({0})
    for m in range(1,45):
        R=plus(R,T)
        if any(all(i in R for i in range(z,2*z)) for z in range(min(R),max(R)//2+2)):
            return m
    return 0
def run():
    types=alltypes()
    print('types',len(types),[(min(k),max(k))for k in types])
    for r in range(4):
        cases=bad=0;badlist=[]
        for s in range(r+1):
            for A,B in combinations_with_replacement(types,2):
                T=plus(plus(A,B),range(4+8*r+4*s,5+14*r+14*s))
                cases+=1
                if max(T)<2*min(T):bad+=1;badlist.append((min(T),max(T),types[A][0],types[B][0]))
        print('intermediates',r,'cases',cases,'narrow',bad,'example',badlist[:4])
if __name__=='__main__':run()
