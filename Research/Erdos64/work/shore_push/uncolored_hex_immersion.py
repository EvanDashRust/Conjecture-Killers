"""Exhaust all site identifications for the uncolored four-hexagon chart."""
from collections import Counter
from itertools import combinations, product
from math import comb
from rotating_hex import face, patch


def partitions(sites, forbidden):
    def extend(i, blocks):
        if i == len(sites):
            yield blocks
            return
        x = sites[i]
        for j, group in enumerate(blocks):
            if all(y not in forbidden[x] for y in group):
                yield from extend(i+1, blocks[:j]+[group+[x]]+blocks[j+1:])
        yield from extend(i+1, blocks+[[x]])
    return list(extend(0, []))


def has_cycle(graph, length):
    def visit(root, path, used):
        if len(path)==length:
            return root in graph[path[-1]]
        return any(visit(root,path+[v],used|{v})
                   for v in graph[path[-1]]-used if v>root)
    return any(visit(v,[v],{v}) for v in range(len(graph)))


def verify():
    placed=patch({(0,0),(0,1),(1,0),(0,2)})
    adj={s:set(row.values()) for s,row in placed.items()}
    forbidden={}
    for s in adj:
        reach={s}
        for _ in range(4):
            reach|={z for y in reach for z in adj[y]}
        forbidden[s]=reach
    classes=[partitions(sorted(s for s in adj if s[0]==side),forbidden)
             for side in (0,1)]
    assert [len(c) for c in classes]==[7,10]
    spectrum=Counter()
    for left,right in product(*classes):
        blocks=left+right
        rep={s:i for i,group in enumerate(blocks) for s in group}
        image=[set() for _ in blocks]
        for s,neighbors in adj.items():
            image[rep[s]].update(rep[z] for z in neighbors)
        ell=next(length for length in (4,8,16) if has_cycle(image,length))
        spectrum[ell]+=1
    assert spectrum=={4:35,8:34,16:1}
    central=face(0,1)
    center_cubic={i for i,s in enumerate(central) if len(adj[s])==3}
    exterior_cubic={s for s in adj if s not in central and len(adj[s])==3}
    assert center_cubic=={0,1,2,3,4} and exterior_cubic=={(0,1,0)}
    # Rotations and reflections of petals 0,1,3 around the central face.
    patterns={tuple(sorted((bias+sign*j)%6 for j in (0,1,3)))
              for sign in (-1,1) for bias in range(6)}
    assert len(patterns)==12
    inc=[Counter(),Counter(),Counter()]
    for pat in patterns:
        joint,=set((i+1)%6 for i in pat if (i+1)%6 in pat)
        inc[0].update(pat)
        inc[1].update(set(pat)|{(i+1)%6 for i in pat})
        inc[2].update([joint])
    assert [sorted(c.values()) for c in inc]==[[6]*6,[10]*6,[2]*6]
    print('Partitions and shortest dyadics:',[len(c) for c in classes],dict(spectrum))
    print('Templates per fixed petal, incident corner, radial tip:',[c[0] for c in inc])
    def mask_bound(c,r):
        q=2**(r-c)
        z=(r+q)//q
        assert z>=2
        return (c*(z*z//4))//comb(z,2)
    maximum=[max(mask_bound(m-3,m) for m in range(8,34)),
             max(mask_bound(m,m+2) for m in range(4,33))]
    assert maximum==[18,17]
    print('Maximum selected columns at toroidal deficiency six:',maximum)


if __name__=='__main__':
    verify()
