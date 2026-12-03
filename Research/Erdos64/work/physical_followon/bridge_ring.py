"""Generate a cubic hard-cut example; verify the prescribed ring pair exactly."""
from pathlib import Path
from itertools import combinations
import json,sys
HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'physical_dichotomy'
sys.path.insert(0,str(OLD/'review'))
from verify_completion import optimal_colorings
from bridge_caps import cycles

def run():
    base=json.loads((OLD/'completion_results.json').read_text())[-1]['result']
    col=base['color'];T=list(map(tuple,base['T']));M=list(map(tuple,base['M']))
    x,y=M[0];cap=T+M[1:]
    assert optimal_colorings(40,T+M)[0]==10 and optimal_colorings(40,cap)[0]==9
    assert col[x]==col[y] and not cycles(40,T)
    g=[set() for _ in col]
    for a,b in T:g[a].add(b);g[b].add(a)
    def paths(v,seen):
        if v==y:yield len(seen)-1;return
        for u in g[v]-seen:yield from paths(u,seen|{u})
    A=sorted(set(paths(x,{x})))
    N=130; edges=[(v,(v+1)%N) for v in range(N)]
    color=[i%2 for i in range(N)];joins=[]
    for i in range(N//2):
        off=len(color)
        color.extend(c^col[x]^1 for c in col)
        edges.extend((a+off,b+off) for a,b in cap)
        edges.extend(((2*i,off+x),(2*i+1,off+y)))
        joins.append((2*i+1,off+y))
    adj=[set() for _ in color]
    for a,b in edges:
        assert a!=b and b not in adj[a]
        adj[a].add(b);adj[b].add(a)
    assert all(len(x)==3 for x in adj)
    reach=set([0]);todo=[0]
    for v in todo:
        for w in adj[v]-reach:reach.add(w);todo.append(w)
    assert len(reach)==len(color)
    assert all(not (adj[a]&adj[b]) for a,b in edges)
    assert all(len(adj[a]&adj[b])<=1 for a in range(len(adj)) for b in set.union(*(adj[v] for v in adj[a])) if a<b)
    assert sum(color[a]==color[b] for a,b in edges)==10*(N//2)
    both=sorted({N+2+p+q for p in A for q in A})
    assert all(z&(z-1) for z in both)
    print('vertices',len(color),'edges',len(edges),'global minimum defects',N//2*10,
          'designated pairs',len(list(combinations(joins,2))),'two-join lengths',both)
    rec=dict(ring=N,deleted_mate=[x,y],colors=color,edges=edges,designated_mates=joins,
             global_min_defects=N//2*10,crossing_lengths=sorted(set(cycles(40,T,False)+[N])),
             cap_port_paths=A,two_designated_mate_lengths=both)
    # Exchange four cap pairs. Produce literal edges of the winding C256.
    targets=[38,38,30,16]
    def chosen_path(v,seq,length):
        if v==y:return seq if len(seq)-1==length else None
        if len(seq)-1>=length:return None
        for w in sorted(g[v]-set(seq)):
            answer=chosen_path(w,seq+[w],length)
            if answer is not None:return answer
    ringbits=[0]*N
    for v in range(N-1):
        selected=v%2==0 and v//2<len(targets)
        ringbits[v+1]=ringbits[v] if selected else 1-ringbits[v]
    assert ringbits[-1]!=ringbits[0]
    recolor=ringbits.copy();winding=[]
    for i in range(N//2):
        off=len(recolor)
        recolor.extend(c^col[x]^ringbits[2*i]^1 for c in col)
        winding.append(2*i)
        if i<len(targets):
            chosen=chosen_path(x,[x],targets[i]);assert chosen is not None
            winding.extend(off+a for a in chosen)
        winding.append(2*i+1)
    along=list(zip(winding,winding[1:]+winding[:1]))
    assert len(set(winding))==len(winding)==256 and all(b in adj[a] for a,b in along)
    assert sum(color[a]==color[b] for a,b in along)==4
    assert all(recolor[a]!=recolor[b] for a,b in along)
    assert sum(recolor[a]==recolor[b] for a,b in edges)==10*(N//2)
    rec.update(c256=winding,alternative_optimal_colors=recolor)
    (HERE/'bridge_ring_2730.json').write_text(json.dumps(rec,separators=(',',':'))+'\n')
if __name__=='__main__':run()
