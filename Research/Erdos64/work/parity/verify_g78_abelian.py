"""Exact finite ingredients of the unrestricted abelian-cover G78 proof."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import json
from pole_covers import graph6,LIB,bits,wiring
from quotient_network import path_list
from verify_h15_certificate import verify_states
from verify_known_networks import verify


def main():
    where=Path(__file__).parent;gg=graph6(LIB['A7']);V=set(range(7));g=[set(bits(x)) for x in gg]
    _,chords=wiring(gg);cert=json.loads((where/'a7_checked_combinations.json').read_text())
    print('rigidity',verify_states(cert,g,chords))
    verify('G78','exoo_g78_correct.g6')
    pole={};ports=[0,1,2];turns=Counter()
    for u,row in enumerate(g):
        for v in row:
            if u>=v:continue
            e=(u,v);h=gg.copy();h[u]^=1<<v;h[v]^=1<<u;loops=path_list(h,V,u,v)
            for s in ports:
                T={}
                for c in loops:
                    for z in c:
                        if s in c and s!=z:continue
                        for p in path_list(gg,(V-set(c))|{z},s,z):
                            assert set(p)&set(c)=={z}
                            T[len(c)+2*(len(p)-1)]=(c,p)
                pole[e,s]=T
            for a,b in combinations(ports,2):
                paths=path_list(gg,V,a,b);ok=False
                # A choice of paths with mutually consistent twist coordinates
                # at every base vertex lies in disjoint sheets of its union.
                for mask in range(1,1<<len(paths)):
                    pot={};S=set();valid=True
                    for j,p in enumerate(paths):
                        if not mask>>j&1:continue
                        z=0;S.add(len(p))
                        for i,x in enumerate(p):
                            if i:z+=int((p[i-1],x)==e)-int((x,p[i-1])==e)
                            if x in pot and pot[x]!=z:valid=False;break
                            pot[x]=z
                        if not valid:break
                    if valid and max(S)-2*min(S)>=-2 and all(y-x<=4 for x,y in zip(sorted(S),sorted(S)[1:])):
                        ok=True;turns[max(S)-2*min(S)]+=1;break
                assert ok
    pairs=Counter()
    for x,y in product(pole,repeat=2):
        Q=sorted({a+b+2 for a in pole[x] for b in pole[y] if a+b+2 in (8,16,32)})
        assert Q;pairs[Q[0]]+=1
    for e in {edge for edge,_ in pole}:
        assert sum(bool(set(range(8,12))&pole[e,s].keys()) for s in ports)>=2
    for r in (0,2,4,5,6):
        for X,Y in product(pole.values(),repeat=2):
            assert any(8*r<=p-(a+b+2)<=14*r for p in (8,16,32,64,128)
                       for a in X for b in Y)
    print('joined coedge and port pairs',dict(pairs),'balanced turns',sum(turns.values()))
    D=json.loads((where/'G78_network.json').read_text());q=D['quotient'];parts=list(map(set,D['parts']))
    G=graph6((where/'exoo_g78_correct.g6').read_text().strip());cycles=[]
    def enumerate_cycles(p):
        if len(p)>2 and p[0] in q[p[-1]] and p[1]<p[-1]:
            scores=[]
            for i,v in enumerate(p):
                A=parts[v]
                def port(w):return next(x for x in A if any(G[x]>>b&1 for b in parts[w]))
                S=set(map(len,path_list(G,A,port(p[i-1]),port(p[(i+1)%len(p)]))))
                assert len(S)==max(S)-min(S)+1 and max(S)-min(S)>=3
                scores.append(max(S)-2*min(S))
            cycles.append((p,scores))
        for v in q[p[-1]]:
            if v>p[0] and v not in p:enumerate_cycles([*p,v])
    for u in range(1,10):enumerate_cycles([u])
    models=Counter();witness={}
    for mask in range(512):
        S={v for v in range(1,10) if mask>>(v-1)&1}
        if any(y in q[x] for x in S for y in S):continue
        score,p=max((sum(-2 if v in S else t for v,t in zip(p,weights)),p) for p,weights in cycles)
        assert score>=0 and set(p)-S
        models[len(S),score]+=1;witness[str(mask)]=p
    print('rings',len(cycles),'independent sets',len(witness),'minimum winning score',min(k[1] for k in models))
    print('by size and best score',dict(sorted(models.items())))
    return witness


if __name__=='__main__':
    assert __debug__
    main()
