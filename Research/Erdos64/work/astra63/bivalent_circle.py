"""Physical ring test when each high site along a core cycle sees a bivalent."""
from collections import Counter, defaultdict, deque
from pathlib import Path
import json


prices=(2,6,14,30)
ordinary_dyadics=(4,8,16,32)
tiles=(("o",1),("-i-",2),("-ii-",2))


def forced_pairs(word,circle):
    # 'i' is an actual bivalent on the ring. 'o' is a high ring site whose
    # bivalent neighbor lies off the ring. Two outside tips can coincide only
    # at the unique red vertex in a two-edge link. Disjoint forced pairs are
    # the most permissive coincidence pattern consistent with degree two.
    m=len(word)
    partners={}
    for u,x in enumerate(word):
        if x=="-":
            continue
        for y in "oi":
            for L in prices:
                gap=L-(x=="o")-(y=="o")
                if gap<=0 or (circle and gap>=m):
                    continue
                v=(u+gap)%m if circle else u+gap
                if v>=m or word[v]!=y:
                    continue
                if x!="o" or y!="o" or partners.get(u,v)!=v or partners.get(v,u)!=u:
                    return None
                partners[u]=v
                partners[v]=u
    return [(u,v) for u,v in partners.items() if u<v]


def physical_eight(word,pairs):
    m=len(word)
    g={i:{(i-1)%m,(i+1)%m} for i in range(m)}
    red={i for i,x in enumerate(word) if x=="i"}
    assert {u for pair in pairs for u in pair}=={i for i,x in enumerate(word) if x=="o"}
    for u,v in pairs:
        z=len(g)
        g[z]={u,v}
        g[u].add(z)
        g[v].add(z)
        red.add(z)
    def visit(s,p):
        if len(p) in ordinary_dyadics and s in g[p[-1]]:
            return "C"+str(len(p))
        if len(p)-1 in prices and s in red and p[-1] in red:
            return "path"+str(len(p)-1)
        for u in sorted(g[p[-1]]-set(p)):
            ans=visit(s,p+[u])
            if ans:
                return ans
        return None
    for u in g:
        witness=visit(u,[u])
        if witness:
            return witness
    raise AssertionError(word)


def sharp_control():
    data=json.loads(Path(__file__).with_name("partial3_two_defect_16.json").read_text())
    adjacency=[set() for _ in range(data["vertices"])]
    for u,v in data["edges"]:
        assert u!=v and v not in adjacency[u]
        adjacency[u].add(v)
        adjacency[v].add(u)
    red=[u for u,gamma in enumerate(adjacency) if len(gamma)==2]
    assert red==[0,10] and all(len(gamma)>=2 for gamma in adjacency)
    for removed in range(-1,len(adjacency)):
        start=red[0] if removed!=red[0] else red[1]
        dist={start:0}
        queue=deque([start])
        while queue:
            u=queue.popleft()
            for v in adjacency[u]:
                if v!=removed and v not in dist:
                    dist[v]=dist[u]+1
                    queue.append(v)
        assert len(dist)==len(adjacency)-(removed>=0)
        if removed<0:
            assert dist[red[1]]==16
    def check_neighborhood(s,u,used):
        if len(used) in (4,8,16):
            assert s not in adjacency[u], (s,u,used)
        if len(used)<16:
            for v in adjacency[u]-used:
                if v>s:
                    check_neighborhood(s,v,used|{v})
    for s in range(len(adjacency)):
        check_neighborhood(s,s,{s})
    cycle=data["dyadic_witnesses"]["32"]
    route=[0,96,97,94,2,89,88,79,84,80,83,81,82,78,1,42,41,43,
           40,7,12,16,17,11,20,19,21,9,22,18,10]
    for seq,length in ((cycle+[cycle[0]],32),(route,30)):
        assert len(seq)==length+1 and all(v in adjacency[u] for u,v in zip(seq,seq[1:]))
    assert len(set(cycle))==32 and len(set(route))==31 and [route[0],route[-1]]==red
    print("106-site control: every vertex deletion connected, red distance 16, no C4/C8/C16, physical C32 and red path 30")


def main():
    pre=defaultdict(Counter)
    eight=Counter()
    def extend(word,core,counts):
        if core in (4,8,16,32) and len(word) not in ordinary_dyadics:
            pairs=forced_pairs(word,True)
            if pairs is not None:
                pre[core][(len(word),counts,len(pairs))]+=1
                if core==8:
                    eight[physical_eight(word,pairs)]+=1
                if core==32:
                    assert len(word)==64 and counts==(0,16)
        if core==32:
            return
        for j,(tile,cost) in enumerate(tiles):
            new=word+tile
            if core+cost<=32 and forced_pairs(new,False) is not None:
                extend(new,core+cost,(counts[0]+(j==1),counts[1]+(j==2)))
    extend("",0,(0,0))
    for n in (4,8,16,32):
        print("core",n,"remaining rooted tile words",sorted(pre[n].items()))
    print("eight-cycle core, actual forced-chord witnesses",dict(eight))
    assert not pre[16] and len(pre[8])==2 and not(set(eight)-{"C8","path6"})
    assert sum(pre[32].values())==1
    sharp_control()


if __name__=="__main__":
    main()
