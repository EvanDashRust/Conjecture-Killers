"""A physical two-seam charge loss, with explicitly counted extra bivalents."""
from itertools import combinations
from merge_surplus_replay import dfs_linkages
from multiport_even_states import profiles,summary


def ladder(rows):
    g=[]
    def vertex():
        g.append(set())
        return len(g)-1
    def edge(i,j):
        assert i!=j and j not in g[i]
        g[i].add(j)
        g[j].add(i)
    tips=[]
    for i in range(rows):
        a,b,u,v,s=[vertex() for _ in range(5)]
        tips.append((a,b))
        edge(a,u)
        edge(b,v)
        edge(u,s)
        edge(s,v)
        longue=[u,*[vertex() for _ in range(35)],v]
        for j,k in zip(longue,longue[1:]):
            edge(j,k)
        t=vertex()
        edge(longue[1],t)
        edge(t,longue[2])
        if i:
            for j,k in zip(tips[i-1],tips[i]):
                edge(j,k)
    return g,tuple((*tips[0],*tips[-1]))


if __name__=="__main__":
    for rows,want in [(2,334),(4,650)]:
        graph,port=ladder(rows)
        ports,states,cycles=profiles(graph,port)
        assert all(states[U]==dfs_linkages(graph,list(U)) for j in (0,2,4) for U in combinations(ports,j))
        by_count,complete,primitive=summary(states)
        assert sum(by_count.values())==want and primitive
        assert all(k & (k-1) for k in cycles)
        predicted={3,38,39}|{a+b+2*k for a in (4,38,39) for b in (4,38,39) for k in range(1,rows)}
        assert cycles==predicted
        print("rows",rows,"vertices",len(graph),"extra bivalents",sum(len(s)==2 for s in graph)-4,
              "numerators",by_count,"cycle lengths",sorted(cycles))
    print("actual charge change for joining the two pieces",(650-2*334),"/8")
