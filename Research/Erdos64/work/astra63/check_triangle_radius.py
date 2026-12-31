"""Small controls for the actual price comparisons in triangle_radius_three.md.

The classified endpoint templates use distinct names precisely where the
written proof separates the objects. The small graph tests on U enumerate
a consequence of the exclusions, not the full original graph.
"""
from itertools import combinations, permutations, product
from collections import Counter
from check_served import graph, paths, comps
stats=Counter()

def singles():
    for n in range(1,7):
        pairs=list(combinations(range(n),2))
        for q in range(1<<len(pairs)):
            g=graph(n,[e for j,e in enumerate(pairs)if q>>j&1])
            if len(list(comps(g,set(range(n)))))!=1:continue
            if any(v in g[u] for u in range(n)for v,_ in paths(g,u,3)):continue
            two=[(u,v)for u in range(n)for v,_ in paths(g,u,2)]
            four=[(u,v)for u in range(n)for v,_ in paths(g,u,4)]
            choices=[range(max(1,3-len(e)),4) for e in g]
            # All heavy contact counts from three on use the same top class.
            for k in product(*choices):
                stats['U graphs with contact counts']+=1
                if any(k[u]+k[v]!=2 for u,v in two):continue
                parent=list(range(n))
                def root(i):
                    while parent[i]!=i:i=parent[i]
                    return i
                for u,v in four:parent[root(u)]=root(v)
                if any(root(u)==root(v)for u,v in two):continue
                if n==1:assert k[0]>=3
                elif n==2:assert min(k)>=2
                else:
                    assert n==3 and all(len(e)==2 for e in g) and sum(k)==3
                stats['surviving U components']+=1

def bank(order):
    X,Y,Z=order
    M='m'
    t=lambda v:'T'+v
    r=lambda v:'R'+v
    graph=set()
    def add(*q):
        assert len(set(q))==len(q)
        graph.update(frozenset((a,b)) for a,b in zip(q,q[1:]))
        return q
    def join(*records):
        ans=list(records[0])
        for route in records[1:]:
            assert ans[-1]==route[0]
            ans+=list(route[1:])
        return ans
    def ring(tag,path):
        assert path[0]==path[-1] and len(path)==9
        assert len(set(path))==8
        assert all(frozenset((a,b)) in graph for a,b in zip(path,path[1:]))
        stats[tag]+=1
    def line(tag,path):
        assert len(path)==15 and len(set(path))==15
        assert path[0].startswith('p') and path[-1].startswith('p')
        assert all(frozenset((a,b)) in graph for a,b in zip(path,path[1:]))
        stats[tag]+=1
    def base():
        graph.clear()
        for v in order:add(M,v,t(v));add(v,r(v))
        for i,j in combinations(order,2):add(t(i),t(j))
    base()
    add(M,'sx',X);add(M,'sy',Y)
    ring('two A',[M,'sx',X,t(X),t(Z),t(Y),Y,'sy',M])
    base()
    add(r(X),r(Y))
    ring('rich adjacent',[X,r(X),r(Y),Y,M,Z,t(Z),t(X),X])
    base()
    add(r(X),'b',r(Y))
    ring('shared neighbor',[X,r(X),'b',r(Y),Y,t(Y),t(Z),t(X),X])
    base()
    add(r(X),'b','c',r(Y))
    ring('adjacent neighbors',[X,r(X),'b','c',r(Y),Y,t(Y),t(X),X])
    base()
    add(r(X),'b','p','c',r(Y))
    ring('shared label',[X,r(X),'b','p','c',r(Y),Y,M,X])
    base()
    add(r(X),'ur','a',M)
    ring('dyad exit to m',[r(X),'ur','a',M,Y,t(Y),t(X),X,r(X)])
    def second(v,side):
        b='b'+v
        p='p'+v
        u=v+side
        return add(p,'s'+u,'A'+u,'B'+v,b,r(v),v,M)
    for i,j in product('01',repeat=2):
        base()
        line('two B',join(second(X,i),second(Y,j)[::-1]))
    def three(v,mode):
        if mode=='D':
            return add(r(v),'r2'+v,'e2'+v,'p'+v)
        return add(r(v),'e'+v,'e2'+v,'p'+v)
    for i,j in product('DI',repeat=2):
        base()
        line('two C',join(three(X,i)[::-1],
                          (r(X),X,t(X),t(Y),t(Z),Z,M),
                          (M,Y,r(Y)),three(Y,j)))
    for k in 'DI':
        base()
        add(M,'mate',X)
        line('ABC',join(add('p'+Y,'b',r(Y)),
                        (r(Y),Y,M),
                        (M,'mate',X,t(X),t(Y),t(Z),Z,r(Z)),
                        three(Z,k)))

def main():
    singles()
    for order in permutations('xyz'):bank(order)
    assert sum(v for k,v in stats.items()if k in ['two A','two B','two C','ABC'])==66
    print(dict(sorted(stats.items())))
    print('U graph and local price controls passed')
if __name__=='__main__':
    main()
