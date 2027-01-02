"""Four-site shifts and paired closures. Enumerate every shadow array."""
from itertools import combinations,product,permutations
from collections import Counter
import json
import networkx as nx
from offsets import ispower

pairs=list(combinations(range(4),2))
triples=[tuple(pairs.index(e) for e in combinations(t,2)) for t in combinations(range(4),3)]
perms=[tuple(pairs.index(tuple(sorted([a[i],a[j]]))) for i,j in pairs)
       for a in permutations(range(4))]
matchings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]


def isblock(row):
    return all(any(k>>(c[i]+c[j])&1 for k,(i,j) in zip(row,combinations(range(3),2)))
               for c in product((0,1),repeat=3))


def parts(row):
    for i,z in enumerate(row):
        for bit in (1,2,4):
            if z&bit:
                yield row[:i]+(z^bit,)+row[i+1:]


def enumerate_masks():
    # Bit 0 tests price, bit 1 price+1 and bit 2 price+2.
    bad={a for a in product(range(8),repeat=3) if isblock(a)}
    min3={tuple(sorted(a)) for a in bad if bad.isdisjoint(parts(a))}
    print("minimal triples",sorted(min3))
    assert len(min3)==6
    all_min={p for row in min3 for p in permutations(row)}
    for t in product(range(8),repeat=3):
        assert (t in bad)==any(all((x&y)==x for x,y in zip(c,t)) for c in all_min)
    bad4={a for a in product(range(8),repeat=6)
          if all((a[i],a[j],a[k]) in bad for i,j,k in triples)}
    mins={a for a in bad4 if bad4.isdisjoint(parts(a))}
    def canonical(a):
        return min(tuple(a[j] for j in p) for p in perms)
    reps=sorted({canonical(a) for a in mins})
    sizes=Counter(sum(v.bit_count() for v in a) for a in reps)
    assert len(bad4)==28717 and len(mins)==429 and len(reps)==30 and min(sizes)==6
    hits=[0]*(1<<18)
    for j,t in enumerate(combinations(range(4),3)):
        for bits in product((0,1),repeat=3):
            d=dict(zip(t,bits))
            mask=sum(1<<(3*i+d[a]+d[b]) for i,(a,b) in enumerate(pairs)
                     if a in d and b in d)
            hits[mask]=1
    # Independent test: mark precisely the 18-bit arrays admitting a
    # satisfying triple by propagating forbidden-edge supersets.
    for i in range(18):
        for j in range(1<<18):
            if j>>i&1 and hits[j^(1<<i)]:
                hits[j]=1
    alt={tuple((mask>>(3*i))&7 for i in range(6))
         for mask in range(1<<18) if not hits[((1<<18)-1)^mask]}
    assert alt==bad4
    assert {tuple(v[i] for i in p) for p in perms for v in reps}==mins
    assert all(sum(z.bit_count() for z in a)!=7 for a in bad4 if a in mins)
    assert all(a[0]==a[5]==7 for a in bad4 if sum(a[1:5])==0)
    assert all(any(a[i]==a[j]==7 for i,j in ((0,5),(1,4),(2,3)))
               for a in bad4 if sum(v.bit_count() for v in a)<=7)
    print("four arrays",len(bad4),"minimal",len(mins),"orbits",len(reps),
          "by number of flags",dict(sorted(sizes.items())))
    print("representatives",["".join(map(str,r)) for r in reps])


def has_power(g):
    return any(ispower(len(c)) for c in nx.simple_cycles(g))


def power12(x):
    return x>0 and x&(x-1)==0


def extensions(g):
    return {p:[tuple(q) for q in nx.all_simple_paths(g,*p)] for p in pairs}


def close(g,pairs_used,shifts):
    # Return None for a loop or duplicate edge, without suppressing it silently.
    mapping={v:v for v in g}
    extra=[]
    w=max(g)
    for (a,b),length in zip(pairs_used,shifts):
        if length==0:
            mapping[b]=a
        elif length==1:
            extra.append((a,b))
        else:
            assert length==2
            w+=1
            extra.extend(((a,w),(w,b)))
    out=nx.Graph()
    for i,j in list(g.edges)+extra:
        a,b=mapping.get(i,i),mapping.get(j,j)
        if a==b or out.has_edge(a,b):
            return None
        out.add_edge(a,b)
    return out


def direct(g,c):
    allp=extensions(g)
    xy=lambda x,y:tuple(sorted([x,y]))
    for idx,chosen in enumerate(matchings):
        demand=[]
        for j,other in enumerate(matchings):
            if j==idx:
                continue
            demand.extend((len(a)+len(b)-2,j) for a in allp[other[0]]
                          for b in allp[other[1]] if set(a).isdisjoint(b))
        for u,v in product(range(3),repeat=2):
            if u==v==2:
                continue
            # A dyadic using only one connector can pass through the locations of
            # an added edge not used, but cannot traverse an identified pair.
            single=False
            for i,(x,y) in enumerate(chosen):
                other=chosen[1-i]
                for q in allp[xy(x,y)]:
                    if (v,u)[i]==0 and set(other)<=set(q):
                        continue
                    if power12(len(q)-1+(u,v)[i]):
                        single=True
            double=any(power12(w+u+v) for w,j in demand)
            H=close(g,chosen,(u,v))
            actual=H is None or has_power(H)
            # Compare the clean case predicted by absence of the full
            # single-connector flags, where suppressed repetitions cannot occur.
            if not any(power12(len(q)-1+r) for p,r in zip(chosen,(u,v)) for q in allp[p]):
                assert actual==double
                c["one_excluded"]+=1
                c["genuine_double"]+=int(H is not None and double)
                c["duplicate_double"]+=int(H is None)
            if H is not None:
                assert actual==(single or double)
            c["all_closures"]+=1


def fixtures():
    for q in nx.graph_atlas_g():
        if not 4<=len(q)<=6 or not nx.is_connected(q) or has_power(q):
            continue
        for i,sites in enumerate(combinations(q,4)):
            order=list(sites)+sorted(set(q)-set(sites))
            yield nx.relabel_nodes(q,{v:j for j,v in enumerate(order)})
    for distances in product(range(1,6), repeat=3):
        r=4
        g=nx.Graph()
        for i,n in enumerate(distances):
            nx.add_path(g,[i,*range(r,r+n-1),i+1])
            r+=n-1
        yield g


if __name__=="__main__":
    enumerate_masks()
    c=Counter()
    for g in fixtures():
        direct(g,c)
        c["graphs"]+=1
    assert c["one_excluded"] and c["genuine_double"] and c["duplicate_double"]
    print("paired physical controls",json.dumps(c,sort_keys=True))
