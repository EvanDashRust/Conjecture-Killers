"""Exhaust all pairs of short physical rings through two different turns at a cubic site."""

from collections import Counter
from short_turn_geodesics import audit
from mixed_short_ports import cycles, from_paths


def encode(g):
    bits=''.join(str(int(a in g[b])) for b in range(len(g)) for a in range(b))
    bits += '0' * ((-len(bits)) % 6)
    return chr(63+len(g))+''.join(chr(63+int(bits[i:i+6],2)) for i in range(0,len(bits),6))


def pair_seeds():
    seen=set()
    for t in (3,5,6):
        for u in (3,5,6):
            if u<t:
                continue
            def visit(path,nextnew):
                if len(path)==u:
                    # At v=0 keep the common edge 0--1; force the OTHER turn.
                    if path[-1]==t-1:
                        return
                    g=from_paths([list(range(t))+[0],path+[0]])
                    if max(map(len,g))>3 or len(g[0])!=3:
                        return
                    code=encode(g)
                    if code not in seen and not any(len(c) in (4,8,16) for c in cycles(g)):
                        seen.add(code)
                        yield code
                    return
                for a in range(nextnew+1):
                    if a not in path:
                        yield from visit(path+[a],nextnew+(a==nextnew))
            yield from visit([0,1],t)


def main():
    stats=Counter()
    fail={}
    seeds=list(pair_seeds())
    for code in seeds:
        audit(code,stats,fail,marked=0)
    print('seed records',len(seeds),'geodesic extensions by least positive gain',
          {k:v for k,v in stats.items() if not isinstance(k,tuple)})
    templates=set(k for k in stats if isinstance(k,tuple))
    minima=sorted(k for k in templates if not any(set(j)<set(k) for j in templates))
    print('minimal increment spectra under containment',minima)
    for k in minima:
        print('spectrum',k,'multiplicity',stats[k])
    if fail:
        print('first exception to a baseline +1/+2',fail)


if __name__=='__main__':
    main()
