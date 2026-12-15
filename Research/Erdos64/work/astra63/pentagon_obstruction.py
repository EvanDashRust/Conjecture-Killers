"""Find short-prefix controls for the triangle-pairing rule on genuine cubic hosts."""
from collections import Counter
from itertools import combinations
from random import Random
from pentagon_matching_probe import sample, count_matchable
from fourfold_physical_replay import attach, certified_cycle


def pairs(p):
    return [tuple(sorted((a,b))) for a,b in zip(p, p[1:]+p[:1])]


def duplicates(pp):
    return 5*len(pp)-len({e for p in pp for e in pairs(p)})


def uncross(rng,pp):
    score=duplicates(pp)
    for _ in range(500):
        if score==0:
            return pp
        trial=[p[:] for p in pp]
        i,j=rng.sample(range(len(pp)),2)
        u,v=rng.randrange(5),rng.randrange(5)
        if rng.randrange(3)==0:
            trial[i][u],trial[i][v]=trial[i][v],trial[i][u]
        elif trial[i][u] not in trial[j] and trial[j][v] not in trial[i]:
            trial[i][u],trial[j][v]=trial[j][v],trial[i][u]
        else:
            continue
        new=duplicates(trial)
        if new<=score:
            pp,score=trial,new
    return None


def first_cycle(edges,h):
    adj={}
    for v,w in edges:
        adj.setdefault(v,[]).append(w)
        adj.setdefault(w,[]).append(v)
    for s in sorted(adj):
        def go(u,path):
            if len(path)==h:
                return path if path[1]<u and s in adj[u] else None
            for v in sorted(adj[u]):
                if v>s and v not in path:
                    ans=go(v,path+[v])
                    if ans:
                        return ans
            return None
        ans=go(s,[s])
        if ans:
            certified_cycle(ans,edges)
            return ans
    return None


def direct_min_omissions(pp):
    distinct=max(i for p in pp for i in p)+1
    tables=[]
    for p in pp:
        indices=tuple(1<<x for x in p)
        # Independently enumerate vertex-disjoint sets of actual pentagon edges.
        best={}
        for mask in range(1<<5):
            available={i for i in range(5) if mask>>i&1}
            good=[(i,(i+1)%5) for i in available if (i+1)%5 in available]
            matching=0
            for t in range(1,len(good)+1):
                if any(len(set(x for e in edges for x in e))==2*t for edges in combinations(good,t)):
                    matching=t
            key=sum(indices[i] for i in available)
            best[key]=len(available)-2*matching
        tables.append((sum(indices),best))
    ans=(3*distinct,0)
    for subset in range(1,1<<distinct):
        ans=min(ans,(sum(t[subset & key] for key,t in tables),subset))
    return ans


if __name__=='__main__':
    rng=Random(64085)
    for r in (6,9,12):
        for draw in range(200):
            pp=uncross(rng,sample(rng,r))
            if pp is None or count_matchable(pp):
                continue
            _,_,edges,_=attach(pp)
            assert first_cycle(edges,4) is None and first_cycle(edges,8) is None
            print('polygons',r,'draw',draw,'orders',pp)
            print('zero-defect rule fails; minimum omitted corners, selected labels as bits',
                  direct_min_omissions(pp))
            print('physical C16',first_cycle(edges,16))
            break
        else:
            print('no qualifying example in',200,'attempts of size',r)
