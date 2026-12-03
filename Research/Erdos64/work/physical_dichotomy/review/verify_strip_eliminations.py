"""Independent physical-path and exact binary-search replay of rejected prism words.

No SAT solver or project graph code is used. End-column placeholders appear
only in edge-cut verification, and never in a prospective physical cycle.
"""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length()-1
        m ^= b


def patch(word):
    w = len(word)-1
    assert 1 <= w <= 7
    for r,a,b in word:
        assert all(v in (1,2,3) for v in (r,a,b))
    adj = [0 for _ in range(2*(w+2))]
    base = len(adj)

    def corridor(u,v,length):
        chain = [u]
        for _ in range(length-1):
            chain.append(len(adj))
            adj.append(0)
        chain.append(v)
        for a,b in zip(chain,chain[1:]):
            assert a!=b and not (adj[a]>>b)&1
            adj[a] |= 1<<b
            adj[b] |= 1<<a
        return tuple(zip(chain,chain[1:]))

    rails = {}
    for i,(r,a,b) in enumerate(word):
        if i:
            corridor(2*i,2*i+1,r)
        for side,length in enumerate((a,b)):
            rails[i,side] = corridor(2*i+side,2*(i+1)+side,length)
    placeholders = {0,1,2*(w+1),2*(w+1)+1}
    marked = set(range(base,len(adj)))
    for v,ns in enumerate(adj):
        assert ns.bit_count() == (1 if v in placeholders else 2 if v in marked else 3)
    color = {0:0}
    todo = [0]
    while todo:
        a = todo.pop()
        for b in bits(adj[a]):
            if b not in color:
                color[b] = 1-color[a]
                todo.append(b)
            assert color[a] != color[b]
    assert len(color) == len(adj)
    return w,adj,marked,placeholders,rails,color


def band_demands(w,adj,marked,placeholders,rails):
    """Delete four actual rail edges, then find the strip-interior component."""
    out = {}
    for lo in range(1,w+1):
        for hi in range(lo,w+1):
            boxes = tuple(rails[i,s] for i,s in ((lo-1,0),(lo-1,1),(hi,0),(hi,1)))
            for cuts in product(*boxes):
                graph = adj.copy()
                assert len(set(cuts)) == 4
                for a,b in cuts:
                    graph[a] ^= 1<<b
                    graph[b] ^= 1<<a
                inside = 0
                frontier = 1<<(2*lo)
                while frontier:
                    members = frontier
                    inside |= members
                    frontier = 0
                    for v in bits(members):
                        frontier |= graph[v]
                    frontier &= ~inside
                S = set(bits(inside))
                assert S.isdisjoint(placeholders)
                assert S-marked == set(range(2*lo,2*(hi+1)))
                assert sum((adj[v]&~inside).bit_count() for v in S) == 4
                H = tuple(sorted(S&marked))
                need = max(0,(len(H)-4+1)//2)
                if need:
                    out[H] = need
    return out


def path_library(adj,marked,forbidden):
    """All simple crossing-only paths between two candidate middle vertices."""
    paths = {}
    mask = sum(1<<i for i in forbidden)
    for start in sorted(marked):
        stack = [(start,1<<start)]
        while stack:
            a,visited = stack.pop()
            if a in marked and start < a:
                paths.setdefault((start,a),set()).add(visited)
            stack.extend((b,visited|1<<b) for b in bits(adj[a]&~(visited|mask)))
    # A visited-vertex mask determines length; paths with the same mask can
    # be merged since the other path needs only avoid those physical vertices.
    return paths


def shortest_dyadic(paths,first,second,orders):
    a,b=first
    pairings = [(paths.get(tuple(sorted((a,c))),{}),paths.get(tuple(sorted((b,d))),{}))
                for c,d in (second,second[::-1])]
    for n in orders:
        for left,right in pairings:
            for lp,pm in left.items():
                if n-lp in right and any(not p&q for p,q in product(pm,right[n-lp])):
                    return n
    return 0


def decide(candidates,incompat,requirements):
    """Branch exactly on including/excluding a candidate monochromatic edge."""
    masks = tuple(sorted(set(requirements)))
    stats = Counter()
    def go(selected,available):
        stats["nodes"] += 1
        tight = None
        priority = None
        for group,limit in masks:
            left = limit-(selected&group).bit_count()
            if left <= 0:
                continue
            options = available&group
            slack = options.bit_count()-left
            if slack < 0:
                stats["budget_failures"] += 1
                return False
            key = (slack,-left)
            if priority is None or key<priority:
                priority,tight = key,options
        if tight is None:
            return True
        j = max(bits(tight),key=lambda i:(incompat[i]&available).bit_count())
        bit = 1<<j
        if go(selected|bit,available&~(bit|incompat[j])):
            return True
        if priority[0]==0:
            # Omitting any remaining edge of this tight budget leaves too few.
            stats["forced"] += 1
            return False
        return go(selected,available&~bit)
    sat = go(0,(1<<len(candidates))-1)
    return sat,stats


def all_partial_matchings(marked,pairs,bad,requirements):
    """Enumerate all disjoint physical mate sets, allowing each site unpaired."""
    ends = [(1<<a)|(1<<b) for a,b in pairs]
    per_site = {v:[j for j,e in enumerate(pairs) if v in e] for v in marked}
    tally = Counter(matchings=0,meeting_budgets=0)
    def enumerate_sets(remaining,chosen):
        if not remaining:
            tally['matchings'] += 1
            if all((chosen&key).bit_count()>=needed for key,needed in requirements):
                tally['meeting_budgets'] += 1
                assert any(chosen&bad[j] for j in bits(chosen))
            return
        low = remaining&-remaining
        enumerate_sets(remaining^low,chosen)
        for j in per_site[low.bit_length()-1]:
            end = ends[j]
            if remaining&end == end:
                enumerate_sets(remaining^end,chosen|(1<<j))
    enumerate_sets(sum(1<<v for v in marked),0)
    return tally


def inspect(word):
    w,adj,H,ends,rails,col = patch(word)
    budgets = band_demands(w,adj,H,ends,rails)
    endmask = sum(1<<v for v in ends)
    pairs = [(u,v) for u,v in combinations(sorted(H),2) if col[u]==col[v]
             and not (adj[u]&adj[v]&~endmask)]
    raw_paths = path_library(adj,H,ends)
    paths = {}
    for pair,physical in raw_paths.items():
        grouped = {}
        for mask in physical:
            grouped.setdefault(mask.bit_count(),[]).append(mask)
        paths[pair] = grouped
    orders = [1<<k for k in range(2,len(adj).bit_length()) if 1<<k <= len(adj)-len(ends)]
    bad = [0]*len(pairs)
    reasons = {}
    histogram = Counter()
    for i,j in combinations(range(len(pairs)),2):
        p,q = pairs[i],pairs[j]
        if set(p).isdisjoint(q):
            n = shortest_dyadic(paths,p,q,orders)
            if not n:
                continue
            reasons[i,j] = n
            histogram[n] += 1
        bad[i] |= 1<<j
        bad[j] |= 1<<i
    requirements = [(sum(1<<i for i,(a,b) in enumerate(pairs) if a in group and b in group),limit)
                    for group,limit in budgets.items()]
    sat,st = decide(pairs,bad,requirements)
    assert not sat,word
    # Is a shorter cycle cutoff already sufficient to exclude this word?
    cutoff = None
    for bound in (0,*orders):
        shorter = bad.copy()
        for (i,j),n in reasons.items():
            if n>bound:
                shorter[i] &= ~(1<<j)
                shorter[j] &= ~(1<<i)
        if not decide(pairs,shorter,requirements)[0]:
            cutoff = bound
            break
    assert cutoff is not None
    census = all_partial_matchings(H,pairs,bad,requirements)
    return dict(width=w,marked=len(H),candidates=len(pairs),bands=len(budgets),
                dyadic_conflicts=sum(histogram.values()),minima=dict(sorted(histogram.items())),
                cutoff=cutoff,**st,**census)


def rectangle(word):
    """Trace actual symbolic vertices, with private labels for each link's interior."""
    w = len(word)-1
    assert all(v in (1,2,3) for row in word for v in row)
    for i in range(w):
        # Directions are in one unrolled strip frame, even across a twisted seam.
        routes = []
        def link(u,v,key,length,forward):
            seq = [u,*(('mid',*key,j) for j in range(1,length)),v]
            routes.append(seq if forward else seq[::-1])
        for x in range(i,w):
            link(('branch',x,0),('branch',x+1,0),('rail',x,0),word[x][1],True)
        link(('branch',w,0),('branch',w,1),('rung',w),word[w][0],True)
        for x in reversed(range(i,w)):
            link(('branch',x,1),('branch',x+1,1),('rail',x,1),word[x][2],False)
        link(('branch',i,0),('branch',i,1),('rung',i),word[i][0],False)
        assert all(x[-1]==y[0] for x,y in zip(routes,routes[1:]+routes[:1]))
        walk = [v for row in routes for v in row[:-1]]
        assert len(walk) == len(set(walk))
        n = len(walk)
        if n>=4 and n&(n-1)==0:
            return i,n
    return None


def check_file(name,expected,may_use_rectangles):
    src = ROOT.parent/name
    words = json.loads(src.read_text())['minimal_rejected']
    assert len(words)==len({tuple(map(tuple,w)) for w in words})==expected
    bywidth = {}
    results = []
    for w in words:
        assert all((sum(a)+b[0])%2==0 for a,b in zip(w,w[1:]))
        direct = rectangle(w) if may_use_rectangles else None
        if direct:
            result = dict(width=len(w)-1,reason='rectangle',left_column=direct[0],length=direct[1])
        else:
            result = dict(reason='matching',**inspect(w))
        summary = bywidth.setdefault(result['width'],Counter())
        summary.update(dict(words=1,dfs_nodes=result.get('nodes',0),bands=result.get('bands',0),
                            dyadic_constraints=result.get('dyadic_conflicts',0),
                            matchings=result.get('matchings',0),
                            meeting_budgets=result.get('meeting_budgets',0)))
        summary[result['reason']] += 1
        results.append(dict(word=w,**result))
    print(f'{name}: all {len(words)} local implications passed.',bywidth,flush=True)
    return dict(words_sha256=sha256(json.dumps(words,separators=(',',':')).encode()).hexdigest(),
                  summary=bywidth,results=results)


def open_word_check(full):
    """Longest linear word using only the explicit forbidden list and square parity."""
    letters = tuple(product((1,2,3),repeat=3))
    forbidden = {tuple(map(tuple,row['word'])) for row in full['results']}
    prefixes = {(),*((a,) for a in letters)}
    prefixes.update(w[:j] for w in forbidden for j in range(1,len(w)))
    # A state keeps the longest current suffix that is a proper forbidden
    # prefix (or a single letter, so adjacent-rectangle parity is retained).
    reachable = {()}
    todo = [()]
    successors = {}
    while todo:
        p = todo.pop()
        moves = []
        for a in letters:
            if p and (sum(p[-1])+a[0])%2:
                continue
            x = (*p,a)
            suffixes = [x[j:] for j in range(len(x))]
            if any(s in forbidden for s in suffixes):
                continue
            q = next(s for s in suffixes if s in prefixes)
            moves.append((a,q))
            if q not in reachable:
                reachable.add(q)
                todo.append(q)
        successors[p] = moves

    # Remove sources successively, counting paths by length. A directed cycle
    # would prevent some reachable state from being removed, disproving any
    # finite length bound.
    degree = dict.fromkeys(reachable,0)
    counts = {p:Counter() for p in reachable}
    counts[()][0] = 1
    for moves in successors.values():
        for _,q in moves:
            degree[q] += 1
    sources = [p for p in degree if degree[p] == 0]
    assert sources == [()]
    total = Counter()
    reached = 0
    while sources:
        p = sources.pop()
        reached += 1
        total.update(counts[p])
        for _,q in successors[p]:
            for n,ways in counts[p].items():
                counts[q][n+1] += ways
            degree[q] -= 1
            if degree[q]==0:
                sources.append(q)
    assert reached == len(reachable)
    assert max(total)==15
    return dict(reachable_states=reached,transitions=sum(len(q) for q in successors.values()),
                longest=max(total),word_counts=dict(sorted(total.items())))


def main():
    report = dict(restricted=check_file('strip_language.json',289,False),
                  unrestricted=check_file('all_prism_language.json',795,True),
                  full=check_file('long_strip_language.json',1107,True))
    report['open_word_bound'] = open_word_check(report['full'])
    print('open-word independent check',report['open_word_bound'])
    (ROOT/'strip_replay.json').write_text(json.dumps(report,separators=(',',':'))+'\n',encoding='utf-8')


if __name__ == '__main__':
    assert __debug__
    main()
