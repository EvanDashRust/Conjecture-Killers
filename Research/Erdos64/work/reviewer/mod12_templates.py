"""Force a 4 or 8 mod 12 cycle in a topological model with specified unit edges."""
from itertools import combinations,product,permutations


def circuits(edges):
    adj={v:[] for e in edges for v in e}
    for i,(v,w) in enumerate(edges):adj[v].append((w,i));adj[w].append((v,i))
    ans=set()
    for s in adj:
        def rec(u,vs,es):
            for v,i in adj[u]:
                if v==s and len(es)>=2:ans.add(tuple(sorted((*es,i))))
                elif v>s and v not in vs:rec(v,vs|{v},es+[i])
        rec(s,{s},[])
    return sorted(ans,key=len)


def witness(edges,unit):
    C=circuits(edges);order={i for i in range(len(edges))}-set(unit)
    if any(len(c)%12 in (4,8) and set(c)<=unit for c in C):return
    def solve(w,free):
        if not free:return w
        u=min(free,key=lambda i:sum(len(set(c)&free) for c in C if i in c))
        taboo=set()
        for c in C:
            if u in c and set(c)&free=={u}:
                const=sum(w[i] for i in c if i!=u)
                taboo|={(4-const)%12,(8-const)%12}
        for n in range(12):
            if n not in taboo:
                nxt={**w,u:n};result=solve(nxt,free-{u})
                if result is not None:return result
    return solve(dict.fromkeys(unit,1),order)


def canon(U,auts):return min(tuple(sorted(p[i] for i in U)) for p in auts)


def run(name,edges):
    n=1+max(max(e) for e in edges);m=len(edges);E=[tuple(sorted(e)) for e in edges];aut=[]
    for pi in permutations(range(n)):
        F=[tuple(sorted((pi[u],pi[v]))) for u,v in E]
        if set(E)==set(F):aut.append(tuple(E.index(e) for e in F))
    minimal=[]
    for size in range(2,m+1):
        for U in combinations(range(m),size):
            if U!=canon(U,aut) or any(set(canon(T,aut)) in minimal for s in range(2,size) for T in combinations(U,s)):continue
            if witness(E,set(U)) is None:minimal.append(set(U))
    print(name,[[E[i] for i in sorted(U)] for U in minimal],flush=True)


if __name__=='__main__':
    run('K4',list(combinations(range(4),2)))
    run('K3,3',[(i,j) for i in range(3) for j in range(3,6)])
    run('W4',[(0,i) for i in range(1,5)]+[(1,2),(2,3),(3,4),(1,4)])
    run('prism',[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)])
