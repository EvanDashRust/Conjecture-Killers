"""Enumerate the three-ring window around an actual repaired length-two overlap."""
from collections import Counter, defaultdict
from itertools import product
import json
import networkx as nx
from hex_overlap_atoms import cycles, hex_extensions, ring_edges, ring_edges_theta


def chain(widths, upper):
    g=nx.Graph()
    n=0
    def link(a,b,length):
        nonlocal n
        inside=list(range(n,n+length-1))
        n+=length-1
        vertices=[a]+inside+[b]
        nx.add_path(g,vertices)
        return vertices
    rungs=[]
    for w in widths:
        top,low=n,n+1
        n+=2
        rungs.append(link(top,low,w))
    for i,a in enumerate(upper):
        link(rungs[i][0],rungs[i+1][0],a)
        link(rungs[i][-1],rungs[i+1][-1],7-widths[i]-widths[i+1]-a)
    return g,rungs


def menus(g,left,right):
    h=g.copy()
    h.remove_edges_from(list(zip(left,left[1:]))+list(zip(right,right[1:])))
    h.remove_nodes_from(left[1:-1]+right[1:-1])
    result=set()
    for r in (0,-1):
        a=h.copy()
        a.remove_nodes_from([left[-1],right[-1-r]])
        for p in nx.all_simple_paths(a,left[0],right[r]):
            b=h.copy()
            b.remove_nodes_from(p)
            for q in nx.all_simple_paths(b,left[-1],right[-1-r]):
                result.add(len(p)+len(q)-2)
    return result


def ear_repairs(g,j):
    """Use the girth-seven ear lemma; check any new forbidden circuit via a new edge."""
    p,z,q=j[2]
    central=set()
    for c in cycles(g,{7}):
        if z in c:
            central.update(c)
    assert len(central)==11
    outside=set(g)-central-set(j[0]+j[3])
    old=ring_edges_theta(g)
    for pole in (p,q):
        for a in set(g[pole])-{z}:
            if a in j[0] or a in j[3]:
                continue
            stack=[([z],len(g))]
            while stack:
                path,n=stack.pop()
                if len(path)==5:
                    vertices=path+[a]
                    added={tuple(sorted(e)) for e in zip(vertices,vertices[1:])}-old
                    degree=Counter(v for e in added for v in e)
                    if not added or any((g.degree(v) if v in g else 0)+d>3 for v,d in degree.items()):
                        continue
                    h=g.copy()
                    h.add_edges_from(added)
                    valid=True
                    for src,dst in added:
                        f=h.copy()
                        f.remove_edge(src,dst)
                        for alt in nx.all_simple_paths(f,src,dst,cutoff=min(15,len(h)-1)):
                            if len(alt) in {3,4,5,6,8,16}:
                                valid=False
                                break
                        if not valid:
                            break
                    if valid:
                        yield h,vertices+[pole]
                    continue
                u=path[-1]
                for v in sorted(outside|{n}):
                    if v in path:
                        continue
                    if not g.has_edge(u,v) and ((u in g and g.degree(u)==3) or (v in g and g.degree(v)==3)):
                        continue
                    stack.append((path+[v],n+int(v==n)))


def main():
    counts=Counter()
    stride=Counter()
    fail=[]
    for w0,w1,w3 in product((1,2),repeat=3):
        w=(w0,w1,2,w3)
        for top in product(*(range(1,7-a-b) for a,b in zip(w,w[1:]))):
            g,j=chain(w,top)
            if next(cycles(g,{8,16}),None) is not None:
                continue
            counts['raw_windows']+=1
            base=sum(7-a-b for a,b in zip(w,w[1:]))
            for h,repair in ear_repairs(g,j):
                counts['repair_windows']+=1
                gains={d-base for d in menus(h,j[0],j[3])}
                assert 0 in gains
                use=sorted((d for d in gains if d and d%8),key=lambda d:(abs(d),d))
                if use:
                    stride[use[0]]+=1
                elif len(fail)<5:
                    fail.append(dict(widths=w,top=top,ring=repair,gains=sorted(gains),
                                     edges=sorted(h.edges())))
                if not use:
                    counts['no_usable_jump']+=1
    print(json.dumps(dict(counts=dict(counts),preferred_signed_jumps=dict(stride),
                          first_failures=fail),sort_keys=True))


if __name__=='__main__':
    main()
