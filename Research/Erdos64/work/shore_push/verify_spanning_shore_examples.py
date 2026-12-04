"""Independent audit of the complete stored graphs, cycles, and two extraction rules."""
from bisect import bisect_left
from collections import defaultdict, deque
from gzip import open as gzip_open
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def read_graph(name,order):
    adj=[set() for _ in range(order)]
    u=v=0
    with gzip_open(HERE/(name+'.edges.gz'),'rt') as f:
        assert f.readline().startswith('# delta')
        for line in f:
            a,b=map(int,line.split())
            u+=a; v+=b
            assert 0<=u<order and 0<=v<order and u!=v and v not in adj[u]
            adj[u].add(v); adj[v].add(u)
    assert all(len(row)==3 for row in adj)
    seen={0}; todo=[0]
    while todo:
        for y in adj[todo.pop()]:
            if y not in seen: seen.add(y); todo.append(y)
    assert len(seen)==order
    return adj


def two_arm_dyadics(pi):
    # A D-cycle requires a diagonal-coordinate increase D-2 and a positive
    # first-coordinate difference strictly smaller than D-2.
    powers=[1<<k for k in range(2,(2*len(pi)).bit_length())]
    found=set()
    for sign in (1,-1):
        rows=defaultdict(list)
        for x,y in enumerate(pi): rows[x+sign*y].append(x)
        for value,positions in rows.items():
            for d in powers:
                short=d-2
                earlier=rows.get(value-short)
                if earlier is None: continue
                for x in positions:
                    k=bisect_left(earlier,x-short+1)
                    if k<len(earlier) and earlier[k]<x:
                        found.add(d)
                        break
    return powers,sorted(found)


def girth_through(adj,cutoff):
    # A BFS rooted on any shortest cycle detects it within the indicated depths.
    best=cutoff+1
    for root in range(len(adj)):
        depth={root:0}; parent={root:-1}; todo=deque([root])
        while todo:
            v=todo.popleft()
            if 2*depth[v]>=best: continue
            for w in adj[v]:
                if w not in depth:
                    depth[w]=depth[v]+1;parent[w]=v;todo.append(w)
                elif parent[v]!=w and parent[w]!=v:
                    best=min(best,1+depth[w]+depth[v])
    return best if best<=cutoff else f'>{cutoff}'


def balanced_closures(pi,info):
    """Test every signed run list and starting residue, allowing nonsimple projections."""
    tau=info['base']; ell=len(tau)
    plus=info['plus_modulus']; minus=info['minus_modulus']
    assert min(plus,minus)>16
    assert all(y%ell==tau[x%ell] and (y-x)%plus==0 and (y+x)%minus==0
               for x,y in enumerate(pi))
    inv=[0]*ell
    for i,v in enumerate(tau): inv[v]=i
    def choices(slots,total,word):
        if slots==0:
            if total==0 and sum(word[::2])==sum(word[1::2])==0:
                yield word
            return
        for width in range(1,total-slots+2):
            for signed in (width,-width):
                yield from choices(slots-1,total-width,word+[signed])
    results={}
    for d in (4,8,16):
        jobs=hits=0
        for arms in range(2,d//2+1,2):
            for word in choices(arms,d-arms,[]):
                for start in range(ell):
                    x=start
                    for top,bottom in zip(word[::2],word[1::2]):
                        x=inv[(tau[(x+top)%ell]+bottom)%ell]
                    hits+=int(x==start)
                    jobs+=1
        results[d]=(jobs,hits)
    return results


def terminal_distance(adj,n):
    todo=deque([0]); depth={0:0}
    while todo:
        x=todo.popleft()
        if x==n: return depth[x]
        for y in adj[x]:
            if y<2*n and y not in depth:
                depth[y]=depth[x]+1;todo.append(y)
    raise AssertionError('Shore terminals disconnected')


def differing_neighbors(seq):
    i=0
    while i+1<len(seq):
        p,q=seq[i],seq[i+1]
        if p[0]==q[0]:
            i+=1
            continue
        yield (p[1],q[1]) if p[0]==0 else (q[1],p[1])
        i+=2


def examine(cols,rails,adj):
    if len(cols)<2: return None
    mid,outer,ret=rails
    assert all(b<c for (_,b),(c,_) in zip(sorted(rails),sorted(rails)[1:]))
    used=set();last=-1
    for arm1,arm2 in cols:
        c1,c2=arm1[0],arm2[0]
        assert mid[0]<=min(c1,c2)<=max(c1,c2)<=mid[1] and min(c1,c2)>last and c1!=c2
        last=max(c1,c2)
        for path,(lo,hi) in [(arm1,outer),(arm2,ret)]:
            assert lo<=path[-1]<=hi and len(path)==len(set(path))
            assert all(y in adj[x] for x,y in zip(path,path[1:]))
            for v in path[1:-1]:
                assert all(v<a or v>b for a,b in rails) and v not in used
                used.add(v)
    for side in (0,1):
        assert len({col[side][-1] for col in cols})==len(cols)
    ends=[[col[side][-1] for col in cols] for side in (0,1)]
    var=[sum(abs(x-y) for x,y in zip(z,z[1:])) for z in ends]
    span=[max(z)-min(z) for z in ends]
    central=max(cols[-1][0][0],cols[-1][1][0])-min(cols[0][0][0],cols[0][1][0])
    cost=sum(len(a)+len(b)-2 for a,b in cols)
    return min(max(central,var[s],span[1-s],cost)/len(cols) for s in (0,1)),len(cols)


def extraction_tests(pi,adj):
    n=len(pi);inv=[0]*n
    for i,y in enumerate(pi): inv[y]=i
    tested=[[],[]]
    for mid,opp,mate in ((0,n,pi),(n,0,inv)):
        for split in (n//4,n//2,3*n//4):
            rails=[(mid,mid+n-1),(opp,opp+split-1),(opp+split,opp+n-1)]
            seq=[(int(y>=split),[mid+x,opp+y]) for x,y in enumerate(mate)]
            cols=list(differing_neighbors(seq))
            val=examine(cols,rails,adj)
            if val: tested[0].append(val)
            for side in (0,1):
                ordered=sorted(((c[side],c[1-side]) for c in cols),key=lambda t:t[0][-1])
                for cut in (mid+n//4,mid+n//2,mid+3*n//4):
                    parts=[]
                    for a,b in ordered:
                        if (a[0]<cut)==(b[0]<cut):
                            parts.append((int(a[0]>=cut),(a,b)))
                    new=[]
                    for (a,b),(late,_) in differing_neighbors(parts):
                        # The early interval is a single real old spine edge.
                        assert abs(a[0]-b[0])==1
                        new.append(([a[-1],a[0],b[0],b[-1]],late[::-1]))
                    val=examine(new,[rails[1+side],rails[2-side],(cut,mid+n-1)],adj)
                    if val: tested[1].append(val)
    return [{'tested':len(values),'best_K':round(min(values)[0],3),
             'columns_at_best':min(values)[1]} for values in tested]


def audit(name):
    info=json.loads((HERE/(name+'.json')).read_text())
    n=info['rail_sites']; adj=read_graph(name,4*n)
    cross={(i,j) for i in range(2*n) for j in adj[i] if j>=2*n}
    assert cross=={(0,2*n),(n,3*n)}
    spine=list(range(n))+list(range(2*n-1,n-1,-1))
    assert len(spine)==len(set(spine))==2*n
    assert all(y in adj[x] for x,y in zip(spine,spine[1:]))
    assert all(sum(y<2*n for y in adj[i])==3-int(i in (0,n)) for i in spine)
    assert all({y-2*n for y in adj[i+2*n] if y>=2*n}=={y for y in adj[i] if y<2*n}
               for i in spine)
    pi=[]
    for x in range(n):
        targets=[v-n for v in adj[x] if n<=v<2*n and (x,v)!=(n-1,2*n-1)]
        assert len(targets)==1 and (targets[0]-x)%2==1
        pi.append(targets[0])
    assert sorted(pi)==list(range(n)) and n not in adj[0]
    walk=info['cycle']
    assert len(set(walk))==len(walk)>=4 and len(walk)&(len(walk)-1)==0
    assert all(0<=x<2*n for x in walk)
    rungs=0
    for x,y in zip(walk,walk[1:]+walk[:1]):
        assert y in adj[x] and {x,y}!={n-1,2*n-1}
        rungs+=int((x<n)!=(y<n))
    assert rungs>=4
    lengths,found=two_arm_dyadics(pi)
    assert not found
    inv=[0]*n
    for i,x in enumerate(pi): inv[x]=i
    def bad(p,q):
        def advance(i): return inv[(pi[i]+q)%n]
        return sum((advance(i)+p)%n!=advance((i+p)%n) for i in range(n))
    ell=len(info['base'])
    assert bad(ell,ell)==0
    short=balanced_closures(pi,info)
    dist=terminal_distance(adj,n)
    extra={}
    if name=='lifted_shore_170':
        assert all(hits==0 for _,hits in short.values())
        assert 2*dist+2>16
    extra_target={'lifted_shore_170':32,'reflected_shore_16':1024}.get(name)
    if extra_target:
        certificate=HERE/(name+'_four_'+str(extra_target)+'.json')
        path=json.loads(certificate.read_text())['cycle']
        assert len(path)==len(set(path))==extra_target and all(0<=v<2*n for v in path)
        pairs=list(zip(path,path[1:]+path[:1]))
        assert all(y in adj[x] and {x,y}!={n-1,2*n-1} for x,y in pairs)
        assert sum((x<n)!=(y<n) for x,y in pairs)==4
        extra={'additional_four_arm_length':extra_target}
    stats={'host_vertices':4*n,'host_edges':sum(map(len,adj))//2,'shore_span':2*n-1,
           'whole_host_girth_through_10':girth_through(adj,10),'dyadics_tested_two_arms':lengths,
           'two_arm_hits':found,'cycle_length':len(walk),'cycle_matching_edges':rungs,
           'unit_step_failures':bad(1,1),'period_step_failures':bad(ell,ell),
           'projected_short_tests_and_hits':short,'terminal_distance':dist,
           'direct_and_reordered':extraction_tests(pi,adj)}
    return stats | extra


if __name__=='__main__':
    for name in ('scrambled_shore_34','reflected_shore_16','lifted_shore_170'):
        print(name,json.dumps(audit(name)))
