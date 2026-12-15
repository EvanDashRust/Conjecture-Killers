"""A physical two-seam charge loss, with explicitly counted extra bivalents."""
from itertools import combinations, product
from math import gcd
from merge_surplus_replay import dfs_linkages
from four_port_obstruction import cyc
from multiport_even_states import profiles,summary


def ladder(rows, *, prime_all=False):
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
        short=[s,*[vertex() for _ in range(6 if prime_all else 0)],v]
        for j,k in zip(short,short[1:]):
            edge(j,k)
        longue=[u,*[vertex() for _ in range(75 if prime_all else 35)],v]
        for j,k in zip(longue,longue[1:]):
            edge(j,k)
        t=vertex()
        edge(longue[1],t)
        edge(t,longue[2])
        if i:
            for j,k in zip(tips[i-1],tips[i]):
                if prime_all and i % 2:
                    u,v,t=[vertex() for _ in range(3)]
                    edge(j,u)
                    edge(u,v)
                    edge(v,k)
                    edge(u,t)
                    edge(t,v)
                else:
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

# Every nonempty coordinate projection, including the fully occupied
    # state, has gcd-one differences in this stronger control.
    for rows,want in [(2,670),(4,1326)]:
        graph,port=ladder(rows,prime_all=True)
        ports=tuple(sorted(port))
        states={U:dfs_linkages(graph,list(U)) for j in (0,2,4) for U in combinations(ports,j)}
        by_count,_,_=summary(states)
        assert sum(by_count.values())==want
        for matsets in states.values():
            for mat,vals in matsets.items():
                for j in range(1,len(mat)+1):
                    for projection in combinations(range(len(mat)),j):
                        lengths={sum(v[i] for i in projection) for v in vals}
                        assert gcd(*(length-min(lengths) for length in lengths))==1
        gaps=[(3,4) if i%2 else (1,) for i in range(1,rows)]
        cycles={3,84,85}
        for i,j in combinations(range(rows),2):
            costs={sum(t) for t in product(*(gaps[i:j]*2))}
            cycles.update(a+b+c for a in (10,78,79) for b in (10,78,79) for c in costs)
        assert all(k & (k-1) for k in cycles)
        assert cycles=={len(c) for c in cyc(graph)}
        # Every cycle outside one bar traverses two bars and both rail
        # intervals between them. This independently supplies all cycles.
        print("primitive projections",rows,"vertices",len(graph),"extra bivalents",sum(len(s)==2 for s in graph)-4,
              "numerators",by_count,"cycle lengths",sorted(cycles))
    print("all-projection primitive charge change",1326-2*670,"/8")
