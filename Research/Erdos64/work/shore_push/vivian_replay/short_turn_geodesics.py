"""Test gains on a real six-edge geodesic through a short-cycle three-turn patch."""

from collections import Counter
from pathlib import Path
import json
from mixed_short_ports import cycles, graph6, lengths


def distances(g,v):
    dist = {v:0}
    todo = [v]
    for a in todo:
        for b in g[a] - dist.keys():
            dist[b] = dist[a]+1
            todo.append(b)
    return dist


def audit(code, stats, first_fail, marked=None, exception=None):
    initial = graph6(code)
    n = len(initial)
    turns = {v:set() for v in range(n)}
    for c in cycles(initial):
        if len(c) <= 6:
            for j,v in enumerate(c):
                turns[v].add(frozenset([c[j-1],c[(j+1)%len(c)]]))
    for v in range(n):
        eligible = len(turns[v])==3 if marked is None else v==marked
        if not eligible or max(distances(initial,v).values()) > 3:
            continue
        def extend(g,p,left,right):
            if not left and not right:
                if len(g[p[0]])==3 or len(g[p[-1]])==3:
                    return  # p can extend to distance four outside the radius-three patch
                spectrum = lengths(g,p[0],p[-1])
                assert min(spectrum) == 6
                jump = min((k for k in spectrum if k>6),default=6)-6
                stats[jump] += 1
                signature = tuple(sorted(k-6 for k in spectrum))
                stats[signature] += 1
                if jump not in (1,2):
                    if any(len(c) in (4,8,16) for c in cycles(g)):
                        stats['local_dyadic'] += 1
                    else:
                        if 'code' not in first_fail:
                            first_fail.update(code=code,root=v,path=p,spectrum=sorted(spectrum),
                                              edges=[(i,j) for i,a in enumerate(g) for j in a if i<j])
                        stats['live_failure'] += 1
                        if exception:
                            exception([set(a) for a in g],p[:],signature)
                return
            a = p[0] if left else p[-1]
            used = set(p)
            choices = list(g[a]-used)
            if len(g[a])<3:
                choices += [b for b in range(n) if b not in used and b not in g[a] and len(g[b])<3]
                choices.append(len(g))
            for b in choices:
                fresh = b==len(g)
                added = b not in g[a]
                if fresh:
                    g.append(set())
                if added:
                    g[a].add(b)
                    g[b].add(a)
                path = [b,*p] if left else [*p,b]
                if distances(g,path[0])[path[-1]]==len(path)-1:
                    extend(g,path,left-1 if left else 0,right if left else right-1)
                if added:
                    g[a].remove(b)
                    g[b].remove(a)
                if fresh:
                    g.pop()
        extend([set(a) for a in initial],[v],3,3)


def main():
    root = Path(__file__).resolve().parents[1]
    codes = [line['graph'] for line in json.loads((root/'short_turn_completion.json').read_text())]
    stats = Counter()
    fail = {}
    for code in codes:
        audit(code,stats,fail)
    print('seed types',len(codes),'geodesic extensions by least strict gain',
          {key:value for key,value in stats.items() if not isinstance(key,tuple)})
    for key in sorted(k for k in stats if isinstance(k,tuple)):
        print('increment spectrum',key,'multiplicity',stats[key])
    if fail:
        path = Path(__file__).with_name('short_turn_geodesic_countercontrol.json')
        if not path.exists():
            path.write_text(json.dumps(fail,indent=2)+'\n',encoding='utf-8')
        assert json.loads(path.read_text(encoding='utf-8')) == json.loads(json.dumps(fail))
        print('first live countercontrol',json.dumps(fail))


if __name__ == '__main__':
    main()
