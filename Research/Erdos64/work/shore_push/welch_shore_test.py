"""Construct and audit the signed-difference obstruction at a small prime."""
from itertools import combinations
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def example():
    p,g=257,12
    n=p-1; h=n//2; d=1<<(n.bit_length()-1); gap=d//2-3
    assert {pow(g,i,p) for i in range(n)}==set(range(1,p))
    multiplier=pow(1+pow(g,gap,p),-1,p)
    if multiplier in (1,(-g)%p): multiplier=(-multiplier)%p
    pi=[multiplier*pow(g,i,p)%p-1 for i in range(n)]
    edges=set()
    for block in (0,2*n):
        for rail in (0,n):
            edges.update((block+rail+i,block+rail+i+1) for i in range(n-1))
        edges.update((block+i,block+n+y) for i,y in enumerate(pi))
        edges.add((block+n-1,block+2*n-1))
    edges.update(((0,2*n),(n,3*n)))
    # Go across the first top interval, one bottom edge, the second top
    # interval, then the other bottom edge. The four transitions are rungs.
    cycle=(list(range(gap+1))+[n+pi[gap],n+pi[h]]
           +list(range(h,h+gap+1))+[n+pi[h+gap],n+pi[0]])
    inverse=[pi.index(j) for j in range(n)]
    packed=[]; used=set(); good=0
    for origin in range(1,p):
        x=origin; trial=[]; labels=set()
        for rail,step in [('y',1),('x',1),('y',1),('x',-1),
                          ('y',-1),('x',1),('y',-1),('x',-1)]:
            if x==0 or x in labels: break
            labels.add(x)
            start=x-1 if rail=='y' else inverse[x-1]
            end=start+step
            if not 0<=end<n: break
            offset=n if rail=='y' else 0
            trial.extend([start+offset,end+offset])
            x=end+1 if rail=='y' else pi[end]+1
        else:
            assert x==origin
            good+=1
            if used.isdisjoint(trial):
                packed.append(trial);used.update(trial)
    return {'prime':p,'primitive_root':g,'multiplier':multiplier,'vertices':4*n,
            'edges':sorted(edges),'cycle':cycle,'packed16':packed,'good_origins':good}


def verify(spec):
    count=spec['vertices'];n=count//4
    edges={tuple(e) for e in spec['edges']}; deg=[0]*count
    assert len(edges)==len(spec['edges'])
    for u,v in edges:
        assert 0<=u<v<count;deg[u]+=1;deg[v]+=1
    assert set(deg)=={3}
    pi=[None]*n
    for u,v in edges:
        if u<n<=v<2*n and (u,v)!=(n-1,2*n-1):
            assert pi[u] is None
            pi[u]=v-n
    assert sorted(pi)==list(range(n))
    assert {e for e in edges if e[0]<2*n<=e[1]}=={(0,2*n),(n,3*n)}
    assert all((i,i+1) in edges and (n+i,n+i+1) in edges for i in range(n-1))
    diffs={(j-i,pi[j]-pi[i]) for i,j in combinations(range(n),2)}
    assert len(diffs)==n*(n-1)//2
    walk=spec['cycle'];assert len(set(walk))==len(walk)==n
    pairs=list(zip(walk,walk[1:]+walk[:1]))
    assert all(tuple(sorted((u,v))) in edges for u,v in pairs)
    assert sum((u<n)!=(v<n) for u,v in pairs)==4
    assert any(abs(pi[i+1]-pi[i])==1 for i in range(n-1))
    used=set()
    for cycle in spec['packed16']:
        assert len(cycle)==len(set(cycle))==16 and used.isdisjoint(cycle)
        used.update(cycle)
        pairs=list(zip(cycle,cycle[1:]+cycle[:1]))
        assert all(tuple(sorted((u,v))) in edges for u,v in pairs)
        assert sum((u<n)!=(v<n) for u,v in pairs)==8
    # Audit both types of composed link at signed intermediate gaps up to seven.
    inv=[pi.index(y) for y in range(n)]
    for order,allowed in [(pi,0),(inv,1)]:
        for d in range(-7,8):
            if d==0: continue
            links={order[i]:order[i+d] for i in range(n) if 0<=i+d<n}
            seen={}
            for a,b in links.items():
                for u in range(1,8):
                    if a+u in links:
                        v=links[a+u]-b
                        if abs(v)<=7: seen[u,v]=seen.get((u,v),0)+1
            assert max(seen.values(),default=0)<=allowed
    return len(diffs),len(walk),spec['good_origins'],len(spec['packed16'])


if __name__=='__main__':
    file=HERE/'welch_shore_257.json'
    file.write_text(json.dumps(example(),separators=(',',':'))+'\n',encoding='ascii')
    print('signed differences, four-arm length, valid 16-cycle origins, disjoint 16-cycles:',
          verify(json.loads(file.read_text())))
