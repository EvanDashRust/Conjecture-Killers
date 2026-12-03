"""Independent repeated-fork arithmetic check, by exhaustive subset tests."""
from itertools import combinations_with_replacement, product


def minimum_legal_sums(d, delta):
    b = 2 * d + delta
    powers = [1 << j for j in range(2, (2*b + 4*delta + 8).bit_length())]
    forbidden = {
        s for s in range(2*d, 2*b + 1)
        if any(6*i + 5 <= p-s <= 8*i + 6
               for p in powers for i in range((delta + 1)//2))
    }
    return forbidden


def admit_pair_set(vertices, forbidden):
    return all(x+y not in forbidden for x,y in combinations_with_replacement(vertices,2))


def end_rows(d, b, delta, required, longest):
    """Rows (order lower bound, cost lower bound, minimum, maximum, moves)."""
    small = (
        (3, 0, 1, 2), (7, 2, 2, 6), (7, 2, 3, 6), (7, 4, 2, 6),
        (15, 12, 3, 14), (15, 12, 5, 14), (15, 16, 3, 14)
    )
    signs = {b-v if longest else v-d for v in required}
    for n, cost, lo, hi in small:
        moves = set(range(hi-lo+1))
        if cost <= 2*delta+2 and moves <= signs:
            yield n,cost,lo,hi,moves
    for lo in range(1,b+1):
        for hi in range(max(lo+1,15),b+1):
            if hi-lo not in signs:
                continue
            # Relax the coarse size restrictions on the individual exits.
            # All feasible other-port distances are covered by 1..b.
            minima = [max(7, hi + max(15, v+2*lo-2) - 2*(lo+v))
                      for v in range(1,b+1) if hi >= lo+2*v-2]
            if not minima or min(minima) > 2*delta+2:
                continue
            for i,j in combinations_with_replacement(sorted(signs),2):
                if j > hi-lo or j-i not in (1,2):
                    continue
                yield 27,min(minima),lo,hi,{0,i,j,hi-lo}


def pairs_for_bound(d,b,delta,spectrum,longest):
    answer = set()
    # Longest terminal paths in either end have at least two edges. The
    # triangle and known larger pieces have this property explicitly.
    rows = list(end_rows(d,b,delta,spectrum,longest))
    for first,second in combinations_with_replacement(rows,2):
        n,c,l,h,x = first
        m,e,k,j,y = second
        if c+e > 2*delta+2 or max(0,n+m-5)**4 > (b-3)**5:
            continue
        if not longest and l+k+1>d or longest and h+j+1>b:
            continue
        if all((b-i-a if longest else d+i+a) in spectrum for i,a in product(x,y)):
            answer.add(tuple(sorted((m,n))))
    return answer


def check_primitive_ears():
    # The two surviving menus have the same labelled three-lane skeleton.
    graph = {i:set() for i in range(18)}
    def join(g,u,v):
        g[u].add(v)
        g[v].add(u)
    s,t = 0,1
    for path in ((2,s,3), (4,t,5), (2,6,7,8,9,5),
                 (3,10,11,12,13,5), (3,14,15,16,17,4)):
        for u,v in zip(path,path[1:]):
            join(graph,u,v)
    def path_lengths(g,u,v):
        pending = [(u,{u})]
        while pending:
            at,walk = pending.pop()
            if at==v:
                yield len(walk)-1
            else:
                pending.extend((w,walk|{w}) for w in g[at]-walk)
    spur=7
    for permitted,largest in (({7,8,15,16,17},32), ({7,15,16,17,18},34)):
        candidates=0
        for v in range(2,len(graph)):
            if v==spur or len(graph[v])!=2:
                continue
            for h in range(1,largest-len(graph)+2):
                if h==1 and spur in graph[v]:
                    continue
                g={i:N.copy() for i,N in graph.items()}
                ear=[spur]+list(range(len(graph),len(graph)+h-1))+[v]
                for w in ear[1:-1]:
                    g[w]=set()
                for a,b in zip(ear,ear[1:]):
                    join(g,a,b)
                candidates+=1
                if any(length not in permitted for length in path_lengths(g,s,t)):
                    continue
                # Test every simple cycle in the augmented graph through a fixed
                # ear edge by removing that edge and joining its endpoints.
                a,b=ear[:2]
                g[a].remove(b)
                g[b].remove(a)
                assert any(length+1 in (4,8,16,32)
                           for length in path_lengths(g,a,b)),(permitted,v,h)
        print("All single ears eliminated at site 7:",sorted(permitted),candidates)


def main():
    candidates = []
    no_cut = []
    survivors = []
    for d in range(2,273):
        for delta in range(3,(d+17)//3+1):
            b = 2*d+delta
            if 41*delta < 15*d-117 or b < 17:
                continue
            # The endpoints must pass even in the case without serial pieces.
            stages = (delta+1)//2
            interval_power = lambda x: any((x+6*i+4).bit_length() != (x+8*i+6).bit_length()
                                           for i in range(stages))
            if any(interval_power(x) for x in (2*d,d+b,2*b)):
                continue
            if delta>=d-4:
                no_cut.append((d,delta))
            u = max(0,(22*d-126-46*delta+30)//31)
            compulsory = {d+3*i for i in range(u+1)} | {b-i for i in range(u+1)}
            if any(interval_power(x+y) for x,y in combinations_with_replacement(compulsory,2)):
                continue
            forbidden = minimum_legal_sums(d,delta)
            optional = [x for x in range(d,b+1) if x not in compulsory
                        and admit_pair_set(compulsory|{x},forbidden)]
            candidates.append((d,delta))
            accepted = []
            for mask in range(1<<len(optional)):
                S = compulsory|{x for i,x in enumerate(optional) if mask & (1<<i)}
                if not admit_pair_set(S,forbidden):
                    continue
                if any(admit_pair_set(S|{x},forbidden) for x in set(optional)-S):
                    continue
                left = pairs_for_bound(d,b,delta,S,False)
                if left:
                    both = left & pairs_for_bound(d,b,delta,S,True)
                    if both:
                        accepted.append((sorted(S),sorted(both)))
            if accepted:
                survivors.append((d,delta,accepted))
    print("Primitive candidates:",no_cut)
    print("Serial endpoint-compatible candidates:",len(candidates))
    print("Serial survivors:",survivors)
    check_primitive_ears()


if __name__=="__main__":
    main()
