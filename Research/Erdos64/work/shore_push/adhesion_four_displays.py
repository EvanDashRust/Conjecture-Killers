"""Enumerate three physical tree fragments glued across interfaces of at most four edges."""
from functools import lru_cache
from itertools import combinations, product
import json


# 0 = ordinary. For split layer c, 1+2*c means its two inside ports
# are connected; 2+2*c means they lie in different inside components.
def extra(tag):
    return (tag-1)//2 if tag else -1


def gates(tag):
    return tuple((c,i) for c in range(3) for i in range(1+(c==extra(tag))))


def norm(pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))


@lru_cache(None)
def states(tag):
    g=gates(tag)
    paths=[(p,) for p in combinations(g,2)]
    if len(g)==4:
        for i in (1,2,3):
            paths.append(norm([(g[0],g[i]),tuple(x for x in g if x not in (g[0],g[i]))]))
    return tuple(paths)


def partitions(tips):
    if not tips:
        yield ()
        return
    x,*others=tips
    for part in partitions(others):
        yield ((x,),)+part
        for i,b in enumerate(part):
            yield part[:i]+((x,)+b,)+part[i+1:]


@lru_cache(None)
def binary(edgeset):
    if len(edgeset)==2:
        return ((edgeset,),)
    old=binary(edgeset[:-1])
    # Distinct negative interior identifiers within this component only.
    v=-100-len(edgeset)
    return tuple(es[:i]+es[i+1:]+((a,v),(b,v),(edgeset[-1],v))
                 for es in old for i,(a,b) in enumerate(es))


def is_tree_of_parts(groups, external):
    n=len(groups)+len(external)
    parent=list(range(n))
    def root(a):
        while parent[a]!=a:
            a=parent[a]
        return a
    for i,block in enumerate(groups):
        for x in block:
            j=next(k for k,s in enumerate(external) if x in s)
            a,b=root(i),root(len(groups)+j)
            if a==b:
                return False
            parent[a]=b
    return len({root(i) for i in range(n)})==1


@lru_cache(None)
def local_forests(counts, together):
    # Each side is represented by one or two tips; together refers to
    # the components OUTSIDE this central chart (in that direction).
    tips=tuple(2*j+i for j,k in enumerate(counts) for i in range(k))
    ext=[]
    for j,k in enumerate(counts):
        group=tuple(2*j+i for i in range(k))
        ext.extend([group] if together[j] else [(i,) for i in group])
    charts=[]
    for blocks in partitions(tips):
        if min(map(len,blocks))<2 or not is_tree_of_parts(blocks,ext):
            continue
        for pieces in product(*(binary(b) for b in blocks)):
            edges=[]
            for j,es in enumerate(pieces):
                def name(x):
                    return x if x>=0 else x-1000*j
                edges.extend((name(x),name(y)) for x,y in es)
            charts.append(tuple(edges))
    return tuple(charts)


@lru_cache(None)
def local_pairings(edges):
    adj={}
    for a,b in edges:
        adj.setdefault(a,[]).append(b)
        adj.setdefault(b,[]).append(a)
    tips=sorted(x for x in adj if x>=0)
    result={}
    for mask in range(64):
        if any(mask>>x&1 and x not in tips for x in range(6)):
            continue
        pairs=[]
        seen=set()
        def visit(x,p):
            seen.add(x)
            odd=[v for y in adj[x] if y!=p for v in [visit(y,x)] if v is not None]
            if x>=0 and mask>>x&1:
                odd.append(x)
            if len(odd)==2:
                pairs.append(tuple(odd))
                return None
            if len(odd)>2:
                raise AssertionError("trivalent parity failure")
            return odd[0] if odd else None
        if all(visit(x,-10000) is None for x in tips if x not in seen):
            result[mask]=norm(pairs)
    return result


@lru_cache(None)
def forests_for(c,p,l,r):
    tags=(p,l,r)
    cnt=tuple(1+int(extra(x)==c) for x in tags)
    tog=tuple(k==1 or (x%2==0 if j==0 else x%2==1)
              for j,(x,k) in enumerate(zip(tags,cnt)))
    return local_forests(cnt,tog)


@lru_cache(None)
def child_pairs(side,state):
    return tuple(((c,2*side+i),(d,2*side+j)) for (c,i),(d,j) in state)


def parent_matching(edges):
    adj={}
    for x,y in edges:
        adj.setdefault(x,[]).append(y)
        adj.setdefault(y,[]).append(x)
    ports=[x for x in adj if x[1]<2]
    covered=set()
    paths=[]
    for start in ports:
        if start in covered:
            continue
        x,previous=start,None
        while True:
            covered.add(x)
            choices=[y for y in adj[x] if y!=previous]
            if not choices:
                break
            previous,x=x,choices[0]
        paths.append((start,x))
    return norm(paths) if len(covered)==len(adj) else None


def transfer(tags, f):
    p,l,r=tags
    pre=[]
    for es in f:
        possible=local_pairings(es)
        by_mask={}
        for mask,pairs in possible.items():
            by_mask.setdefault(mask & ~3,[]).append(pairs)
        pre.append(by_mask)
    target={x:i for i,x in enumerate(states(p))}
    entries=[]
    for i,a in enumerate(states(l)):
        for j,b in enumerate(states(r)):
            edges=child_pairs(1,a)+child_pairs(2,b)
            masks=[0,0,0]
            for e in edges:
                for c,k in e:
                    masks[c] |= 1<<k
            out=0
            for ps in product(*(row.get(k,()) for row,k in zip(pre,masks))):
                linked=edges+tuple(((c,x),(c,y)) for c,pairs in enumerate(ps) for x,y in pairs)
                state=parent_matching(linked)
                if state in target:
                    out |= 1<<target[state]
            if out:
                entries.append((1<<i,1<<j,out))
    return tuple(entries)


def leaf_profile(tag):
    # With four gates a second strand can join the two split-layer
    # sockets directly while the other two layers meet at the star.
    def feasible(pairs):
        if len(pairs)==1:
            return pairs[0][0][0]!=pairs[0][1][0]
        return any(a[0]==b[0] for a,b in pairs)
    return sum(1<<i for i,pairs in enumerate(states(tag)) if feasible(pairs))


def run():
    rules={}
    charts=0
    for p,l,r in product(range(7), repeat=3):
        if l>r:
            continue
        for f in product(*(forests_for(c,p,l,r) for c in range(3))):
            tr=transfer((p,l,r),f)
            rules.setdefault((p,l,r,tr),f)
            charts+=1
    print("physical ordered representatives",charts,"distinct transitions",len(rules),flush=True)
    history={(p,leaf_profile(p)):None for p in (0,1,3,5)}
    # Keep inclusion-minimal achievable profiles for this universal existence test.
    low=[set() for _ in range(7)]
    for p,m in history:
        low[p].add(m)
    while True:
        updated=False
        for (p,l,r,tr),f in rules.items():
            for a,b in product(tuple(low[l]),tuple(low[r])):
                m=0
                for i,j,v in tr:
                    if a&i and b&j:
                        m |= v
                if any(x&m==x for x in low[p]):
                    continue
                low[p].difference_update([x for x in low[p] if x&m==m])
                low[p].add(m)
                history.setdefault((p,m),((l,a),(r,b),f))
                updated=True
                if m==0 or (p==0 and m!=7):
                    def witness(q):
                        item=history[q]
                        if item is None:
                            return {"tag":q[0],"profile":q[1]}
                        x,y,chart=item
                        return {"tag":q[0],"profile":q[1],"layers":chart,
                                "children":[witness(x),witness(y)]}
                    print("failed full three-port transfer",json.dumps(witness((p,m))),flush=True)
                    return
        print("minimal profiles", [sorted(x) for x in low],flush=True)
        if not updated:
            break


if __name__=="__main__":
    run()
