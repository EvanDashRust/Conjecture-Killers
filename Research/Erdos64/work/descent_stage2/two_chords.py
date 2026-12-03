"""For every ordinary dyadic core circuit at each optimum-cut orbit of G44,
test all pairs of internal monochromatic matching chords for an exact dyadic.
Only simple cycles using BOTH chords are eligible for the repair.
"""
from itertools import combinations
from collections import Counter
import json
from crossing_kernel import smooth,HERE
from weighted_series import cycles,dyadic


def repair(circle,one,two):
    index={v:i for i,v in enumerate(circle)}
    ordered=sorted((*one,*two),key=index.get);n=len(circle)
    # Both possible arc perfect matchings on the four split points. If they
    # duplicate the chord matching the union has two components; discard it.
    for shift in (0,1):
        P={}
        for k in (shift,shift+2):
            u,v=ordered[k%4],ordered[(k+1)%4];i,j=index[u],index[v]
            arc=(circle[i:j+1] if i<j else circle[i:]+circle[:j+1]);P[u]=arc;P[v]=arc[::-1]
        mates={a:b for p in (one,two) for a,b in (p,p[::-1])}
        u=ordered[0];p=P[u];v=mates[p[-1]]
        if v==u:continue
        q=P[v];assert mates[q[-1]]==u
        out=p+q
        assert len(out)==len(set(out))
        if dyadic(len(out)):return out


def any_internal(circle,chords):
    # Connected edge sets on a cycle with prescribed chords: for a fixed chord
    # subset, the boundary at each vertex determines all circle edges up to
    # complement. Every 2-regular connected result is one simple cycle.
    n=len(circle);idx={v:i for i,v in enumerate(circle)}
    for mask in range(1,1<<len(chords)):
        if mask.bit_count()%2:continue
        J=[(idx[a],idx[b]) for j,(a,b) in enumerate(chords) if mask>>j&1]
        ends={u for e in J for u in e}
        for flag in (0,1):
            arc=flag;g={}
            def add(a,b):g.setdefault(a,[]).append(b);g.setdefault(b,[]).append(a)
            for a,b in J:add(a,b)
            for i in range(n):
                arc^=int(i in ends)
                if arc:add(i,(i+1)%n)
            if not dyadic(len(g)) or not all(len(x)==2 for x in g.values()):continue
            first=next(iter(g));now=first;last=None;path=[]
            while now not in path:
                path.append(now);then=next(w for w in g[now] if w!=last);last,now=now,then
            if len(path)==len(g):return [circle[v] for v in path]


def main():
    data=json.loads((HERE/'crossing_kernel.json').read_text());E=data['edges'];n=44
    adj=[set() for _ in range(n)]
    for u,v in E:adj[u].add(v);adj[v].add(u)
    results=[]
    for rep in json.loads((HERE/'optimum_cuts_result.json').read_text())['representatives']:
        R,_=smooth(adj,rep);M=[(a,b) for a,b in E if rep[a]==rep[b]];counts=Counter();allcounts=Counter();examples={}
        for C in cycles(R):
            if not dyadic(len(C)):continue
            P=sum((list(r[:-1]) for _,r in C),[]);S=set(P)
            Ch=[(a,b) for a,b in M if a in S and b in S];hit=None
            for e,f in combinations(Ch,2):
                q=repair(P,e,f)
                if q:
                    assert all(v in adj[u] for u,v in zip(q,q[1:]+q[:1]))
                    hit=q;examples.setdefault(len(q),{'core_length':len(C),'crossing_circle':P,'chords':[e,f],'physical':q});break
            counts[len(C),bool(hit)]+=1
            extended=hit or any_internal(P,Ch)
            if extended:assert all(v in adj[u] for u,v in zip(extended,extended[1:]+extended[:1]))
            allcounts[len(C),bool(extended)]+=1
        obj={'counts':{f'{s},{ok}':v for (s,ok),v in sorted(counts.items())},'all_internal_chord_counts':{f'{s},{ok}':v for (s,ok),v in sorted(allcounts.items())},'witnesses':examples};results.append(obj)
        print(obj['counts'],'repair witness lengths',sorted(examples))
        print('allowing arbitrary subsets of internal matching chords',obj['all_internal_chord_counts'])
    (HERE/'chord_repairs.json').write_text(json.dumps(results,indent=1)+'\n')


if __name__=='__main__':main()
