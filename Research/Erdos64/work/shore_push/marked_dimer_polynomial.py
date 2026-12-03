"""Count exact two-mate lengths modulo two, by matchings and by physical cycles."""
from collections import Counter
from pathlib import Path
import argparse
import json

from mutual_realize import rank


HERE = Path(__file__).resolve().parent


def perfect_matchings(cols, xs, ys):
    """Each enumerated perfect matching is a bit set in the original edge coordinates."""
    edge = {(x,y):1 << k for k,(x,y) in
            enumerate((x,y) for x,c in enumerate(cols) for y in c)}
    def visit(remaining, free, chosen):
        if not remaining:
            yield chosen
            return
        x = min(remaining, key=lambda u: len(free.intersection(cols[u])))
        for y in free.intersection(cols[x]):
            yield from visit(remaining-{x},free-{y},chosen|edge[x,y])
    yield from visit(set(xs),set(ys),0)


def matching_check(cols):
    n = len(cols)-3
    ordinary = set(range(3,len(cols)))
    extended = ordinary | {0,1}
    a = list(perfect_matchings(cols,ordinary,ordinary))
    b = list(perfect_matchings(cols,extended,extended))
    totals = Counter(2*(n+2-(p&q).bit_count()) for p in a for q in b)
    return dict(ordinary_matchings=len(a),extended_matchings=len(b),
                odd_lengths=sorted(l for l,count in totals.items() if count%2))


def physical_check(cols, cap, check_cover=False):
    """Fix the first mate direction. Each simple cycle through both is counted once."""
    m = len(cols)
    adj = [set() for _ in range(2*m)]
    for x,c in enumerate(cols):
        for y in c:
            if x!=2 and y!=2:
                adj[x].add(y+m)
                adj[y+m].add(x)
    adj[m].add(m+1)
    adj[m+1].add(m)
    odd = Counter()
    cycles = Counter()
    conformal = Counter()
    witness = {}
    def walk(u,visited,used_mate,path):
        if len(visited)>=cap:
            if 0 in adj[u] and used_mate:
                record(visited,path)
            return
        for v in adj[u]:
            if v==0 and used_mate:
                record(visited,path)
            if v not in visited:
                walk(v,visited|{v},used_mate or {u,v}=={m,m+1},path+[v])
    def record(visited,path):
        l = len(visited)
        cycles[l] += 1
        left = [x for x in range(3,m) if x not in visited]
        right = {y for y in range(3,m) if m+y not in visited}
        assert len(left)==len(right)
        cols_left = [sum(1<<y for y in cols[x] if y in right) for x in left]
        odd_minor = rank(cols_left)==len(left)
        if odd_minor:
            odd[l] ^= 1
        if check_cover:
            from ordinary_hall_cuts import obstruction
            if odd_minor or obstruction(cols,left,right) is None:
                conformal[l] += 1
                if l & (l-1)==0:
                    witness.setdefault(l,path)
    walk(1,{0,1},False,[0,1])
    result = dict(cycles=dict(sorted(cycles.items())),odd_lengths=sorted(l for l,v in odd.items() if v))
    if check_cover:
        result.update(conformal=dict(sorted(conformal.items())),dyadic_witnesses=witness)
    return result


def moments(cols):
    """First coefficient at 1 by complementary minors, including on large donors."""
    from reciprocal_check import inverse
    ords = set(range(3,len(cols)))
    ext = sorted(ords|{0,1})
    ren = {v:k for k,v in enumerate(ext)}
    back = inverse([[ren[y] for y in cols[x] if y in ren] for x in ext])
    def at(x,y):
        return (back[ren[x]]>>ren[y])&1
    # Unique kernel indicators can be read from rare-port inverse coordinates.
    active_x = {x for x in ords if at(x,0)^at(x,1)}
    active_y = {y for y in ords if at(0,y)^at(1,y)}
    first = sum(at(x,y) for x in active_x for y in cols[x] if y in active_y)%2
    return first


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("--matchings",action="store_true")
    p.add_argument("--physical",type=int)
    p.add_argument("--cover",action="store_true")
    args=p.parse_args()
    cols=json.loads((HERE/args.source).read_text())["cols"]
    result=dict(source=args.source,first_at_one=moments(cols))
    if args.matchings:
        result["by_matchings"]=matching_check(cols)
        n=len(cols)-3
        assert sum((n+2-l//2)%2 for l in result["by_matchings"]["odd_lengths"])%2==result["first_at_one"]
    if args.physical:
        result["by_cycles"]=physical_check(cols,args.physical,args.cover)
        if args.matchings:
            assert [l for l in result["by_matchings"]["odd_lengths"] if l<=args.physical]==result["by_cycles"]["odd_lengths"]
    print(json.dumps(result))
