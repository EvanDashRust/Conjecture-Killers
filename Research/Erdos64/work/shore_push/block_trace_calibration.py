"""Enumerate all physical paths and cycles for the sharp single-gap examples."""


def calibrate(d, q):
    graph = {}
    def add(x,y):
        graph.setdefault(x, set()).add(y)
        graph.setdefault(y, set()).add(x)
    for j in range(q):
        for branch in range(2):
            path=[('p',j)]+[('c',j,branch,t) for t in range(1,d)]+[('p',j+1)]
            for x,y in zip(path,path[1:]): add(x,y)
    top=[('t',j) for j in range(d*q+3)]
    for x,y in zip(top,top[1:]): add(x,y)
    add(top[0],('p',0))
    add(top[-1],('p',q))
    order={v:i for i,v in enumerate(graph)}
    lengths=set()
    cycles=set()
    for s in graph:
        def dfs(path, used):
            for v in graph[path[-1]]:
                if s==top[0] and v==top[-1] and v not in used:
                    lengths.add(len(path))
                if v==s and len(path)>2 and order[path[1]]<order[path[-1]]:
                    cycles.add(tuple(path))
                if v not in used and (s==top[0] or order[v]>order[s]):
                    dfs(path+[v],used|{v})
        dfs([s],{s})
    cycles={p for p in cycles if order[p[0]]==min(order[v] for v in p)}
    assert lengths=={d*q+2}
    sizes=sorted({len(c) for c in cycles})
    assert sizes==sorted({2*d,2*d*q+4}) and all(k & (k-1) for k in sizes)
    return len(graph),len(cycles),sizes,max(lengths)


if __name__=='__main__':
    for args in ((3,1),(3,3),(5,3),(7,5)):
        print(args,calibrate(*args))
