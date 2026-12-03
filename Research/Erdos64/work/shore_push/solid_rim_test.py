"""Exact small solid-ring test of the straddling-chord implication."""
from collections import Counter
from itertools import combinations
from math import gcd
import argparse
import json


def paths(adj, start, end):
    def walk(u, mask, length):
        if u == end:
            yield mask, length
            return
        for v in adj[u]:
            if not (mask>>v)&1:
                yield from walk(v,mask|1<<v,length+1)
    return walk(start,1<<start,0)


def normalized_width(adj, L, R):
    cache = {(a,b):list(paths(adj,a,b)) for a in L for b in R}
    g = 0
    for a,b in combinations(L,2):
        for x,y in combinations(R,2):
            first = None
            for (s,t) in ((x,y),(y,x)):
                for p,j in cache[a,s]:
                    for q,k in cache[b,t]:
                        if p&q:
                            continue
                        if first is None:
                            first = j+k
                        assert not (j+k-first)%2
                        g = gcd(g,(j+k-first)//2)
                        if g==1:
                            return 1
    return g


def candidates(h, target):
    adj = [{(u-1)%h,(u+1)%h} for u in range(h)]
    dyad = {2**i for i in range(2,h.bit_length()) if 2**i<=h}
    if h in dyad:
        return
    # A new forbidden cycle must use the newly added chord. Canonicalize
    # the completed matching by the actual dihedral group of the rim.
    def rec(lo, used, chords):
        if len(chords)==target:
            for sign in (1,-1):
                for off in range(h):
                    im=sorted(tuple(sorted(((sign*x+off)%h,(sign*y+off)%h))) for x,y in chords)
                    if im<chords:
                        return
            yield chords, adj
            return
        for a in range(lo,h):
            if used>>a&1:
                continue
            for b in range(a+3,h,2):
                if b in adj[a] or used>>b&1:
                    continue
                if any(k+1 in dyad for _,k in paths(adj,a,b)):
                    continue
                adj[a].add(b)
                adj[b].add(a)
                yield from rec(a+1,used|(1<<a)|(1<<b),chords+[(a,b)])
                adj[a].remove(b)
                adj[b].remove(a)
    yield from rec(0,0,[])


def run(h, target):
    counts, bad = Counter(), []
    for chords, adj in candidates(h,target):
        counts['dihedral_matchings']+=1
        exits = [u for u in range(h) if len(adj[u])==2]
        for i in range(len(exits)):
            order=exits[i:]+exits[:i]
            unwrap=[(x-order[0])%h for x in order]
            shifted=[tuple(sorted(((u-order[0])%h,(v-order[0])%h))) for u,v in chords]
            for nl in range(4,len(exits)-3):
                L,R=order[:nl],order[nl:]
                if max(abs(sum(1 if u%2 else -1 for u in side)) for side in (L,R))>2:
                    continue
                cuts=[(a,b) for a,b in shifted if 0<a<unwrap[nl-1] and unwrap[nl]<b<unwrap[-1]]
                if not cuts:
                    continue
                counts['solid_straddled']+=1
                # In each arm vary contacts while using the other arm as
                # the second through route. These actual widths give a cheap
                # sufficient gcd test, before the full vertex-mask search.
                g=0
                for a,b in cuts:
                    for l in unwrap[:nl]:
                        for r in unwrap[nl:]:
                            if a<l<r<b:
                                g=gcd(g,(b-a+1)//2-(r-l))
                            elif l<a<b<r:
                                g=gcd(g,(h-b+a+1)//2-(h+l-r))
                if g==1:
                    counts['arm_gcd_one']+=1
                    continue
                g=normalized_width(adj,L,R)
                counts['full_gcd_'+str(g)]+=1
                if g!=1:
                    bad.append(dict(chords=chords,L=L,R=R,gcd=g))
    return dict(h=h,chords=target,counts=counts,bad=bad)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('h',type=int)
    ap.add_argument('chords',type=int)
    args=ap.parse_args()
    print(json.dumps(run(args.h,args.chords)))
