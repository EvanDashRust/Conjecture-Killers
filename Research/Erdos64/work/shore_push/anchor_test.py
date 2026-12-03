"""Check a prescribed terminal path in a six-port subdivision."""
from collections import Counter
from odd_toggle import circuits, connected_after_two


def fixture(kernel_edges, doubled, x_index, y_index):
    """Double-subdivide three edges of a labelled bipartite cubic kernel."""
    nv = 1 + max(v for edge in kernel_edges for v in edge)
    edges = set(kernel_edges) - set(doubled)
    xsites = []
    ysites = []
    for i, (u, v) in enumerate(doubled):
        a, b = nv + 2*i, nv + 2*i+1
        edges.update(((u, a), (a, b), (b, v)))
        xsites.append(b)
        ysites.append(a)
    terminals = (xsites.pop(x_index), ysites.pop(y_index))
    mates = [tuple(xsites), tuple(ysites)]
    return (*terminals, mates, edges)


def check(fixture):
    x, y, mates, b_edges = fixture
    xy = tuple(sorted((x,y)))
    actual = {tuple(sorted(edge)) for edge in set(b_edges) | set(mates)}
    assert xy not in actual
    graph = [set() for _ in range(1 + max(v for edge in actual for v in edge))]
    for u,v in actual | {xy}:
        graph[u].add(v)
        graph[v].add(u)
    assert connected_after_two(graph)
    edges, cycles = circuits(graph)
    bit = lambda edge: 1 << edges.index(tuple(sorted(edge)))
    virtual = bit(xy)
    m0, m1 = map(bit,mates)
    physical = [(m,s) for m,s in cycles.items() if not m & virtual]
    pairs = [(a,b) for a,sa in physical if a & m0 and not a & m1
             for b,sb in physical if b & m1 and not b & m0 and not sa & sb]
    assert all(a.bit_count()%2 and b.bit_count()%2 for a,b in pairs)
    paths = {m for m in cycles if m & virtual}
    anch = {m for m in paths if any(all((m ^ d) in paths for d in (a,b,a^b))
                                    for a,b in pairs)}
    bylen = Counter(m.bit_count()-1 for m in paths)
    good = Counter(m.bit_count()-1 for m in anch)
    def walk(m):
        start=x
        result=[x]
        m ^= virtual
        while m:
            for i,(u,v) in enumerate(edges):
                if m>>i & 1 and start in (u,v):
                    start = u+v-start
                    result.append(start)
                    m ^= 1<<i
                    break
            else:
                raise AssertionError(m)
        assert start==y
        return result
    failures={}
    for m in sorted(paths - anch):
        length=m.bit_count()-1
        if length & (length-1)==0:
            failures.setdefault(length,walk(m))
    signatures={}
    for length, path in failures.items():
        mask=virtual | sum(bit(edge) for edge in zip(path,path[1:]))
        signatures[length]=Counter(tuple((mask^d) in paths for d in (a,b,a^b))
                                   for a,b in pairs)
    return sorted(set(m.bit_count() for m,s in physical)),len(pairs),bylen,good,failures,signatures


def six_deficit_bound(b_edges):
    """Verify 3|S|-2e(S)>=6 for every set large enough to contain a cycle."""
    n=1+max(v for edge in b_edges for v in edge)
    neighbors=[0]*n
    for a,b in b_edges:
        neighbors[a]|=1<<b
        neighbors[b]|=1<<a
    edge_count=bytearray(1<<n)
    minimum=3*n
    for s in range(1,1<<n):
        bit=s&-s
        smaller=s^bit
        edge_count[s]=edge_count[smaller]+(neighbors[bit.bit_length()-1]&smaller).bit_count()
        if s.bit_count()>=6:
            minimum=min(minimum,3*s.bit_count()-2*edge_count[s])
    return minimum


if __name__ == '__main__':
    kernel=[(i,7+(i+j)%7) for i in range(7) for j in (0,1,3)]
    tests=[([(0,7),(1,8),(2,9)],2,1), ([(0,7),(0,8),(0,10)],1,2)]
    for index,(chosen,xi,yi) in enumerate(tests):
        case=fixture(kernel,chosen,xi,yi)
        physical,pairs,all_paths,anchored,fail,sig=check(case)
        least=six_deficit_bound(case[-1])
        assert 4 not in physical and 8 in physical
        if index==0:
            assert least==6 and pairs==35
            assert (all_paths[16],anchored[16],sig[16][True,True,False])==(107,99,9)
        else:
            assert least==3 and pairs==52
            assert (all_paths[4],all_paths[8],anchored[4],anchored[8])==(1,4,0,0)
        print('Kernel edges:',chosen,'terminals:',case[:2],'mates:',case[2])
        print('Minimum induced-set deficiency for |S|>=6:',least)
        print('Physical cycle lengths:',physical,'disjoint mate-cycle pairs:',pairs)
        print('Dyadic exponent checks (length, total, anchored):',
              [(l,all_paths[l],anchored[l]) for l in (4,8,16)])
        print('First unanchorable paths:',fail,'single/single/double signatures:',sig)
