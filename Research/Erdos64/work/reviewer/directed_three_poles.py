"""Dyadic orientations of graphs formed by joining or fusing three ports."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'shore_push'))
from odd_toggle import circuits, connected_after_two
from tangled_patches import code_graph


def join(g,h,ports,links):
    lp=[x for x in range(len(g)) if len(g[x])==2]
    hn=list(range(len(g),len(g)+len(h)))
    for i,p in enumerate(ports):
        if not links[i]:hn[p]=lp[i]
    edges={(x,y) for x,row in enumerate(g) for y in row if x<y}
    for x,row in enumerate(h):
        for y in row:
            if x>=y:continue
            edge=tuple(sorted((hn[x],hn[y])))
            if edge in edges:return
            edges.add(edge)
    edges.update((lp[i],hn[p]) for i,p in enumerate(ports) if links[i])
    names=sorted({v for e in edges for v in e})
    out=[set() for v in names]
    for a,b in edges:
        u,v=names.index(a),names.index(b)
        out[u].add(v)
        out[v].add(u)
    return out


def pass_test(g):
    edges,cycles=circuits(g)
    dy=[m for m in cycles if m.bit_count()&(m.bit_count()-1)==0]
    if not dy:return False,[],[]
    # Encode local opposite endpoint-arrow conditions on successive edges.
    cn=[[] for _ in edges]
    for m in dy:
        sides=[[] for v in g]
        for i,(a,b) in enumerate(edges):
            if m>>i&1:
                sides[a].append((i,0))
                sides[b].append((i,1))
        for pair in sides:
            if not pair:continue
            (i,sign),(j,other)=pair
            cn[i].append((j,sign^other^1))
            cn[j].append((i,sign^other^1))
    val={}
    for i in range(len(edges)):
        if i in val:continue
        val[i]=0;todo=[i]
        for x in todo:
            for y,d in cn[x]:
                exp=val[x]^d
                if y not in val:val[y]=exp;todo.append(y)
                elif val[y]!=exp:return False,[],[]
    return True,Counter(m.bit_count() for m in dy),[e if not val[i] else e[::-1] for i,e in enumerate(edges)]


if __name__=='__main__':
    base=Path(__file__).resolve().parents[1]/'constructions'
    codes=[ln.split()[1] for ln in (base/'blocks.g6').read_text().splitlines() if ln.startswith('3 ')]
    codes.extend((base/'pruned15.g6').read_text().splitlines())
    n=0
    for i,code in enumerate(codes):
        g=code_graph(code)
        for other in codes[i:]:
            h=code_graph(other)
            for order in permutations(p for p,row in enumerate(h) if len(row)==2):
                for bits in product(range(2),repeat=3):
                    a=join(g,h,order,bits)
                    if not a or not connected_after_two(a):continue
                    n+=1
                    yes,dy,direc=pass_test(a)
                    if yes:
                        print(code,other,order,bits,dy,direc)
                        sys.exit()
    print('No consistent graphs among',n,'three-pole fusions.')
