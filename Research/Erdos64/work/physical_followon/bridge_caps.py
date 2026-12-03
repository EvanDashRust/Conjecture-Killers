"""Find an optimal one-port cap whose entire crossing graph is dyadic-free."""
from itertools import combinations
from pathlib import Path
import json,sys
HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'physical_dichotomy'
sys.path.insert(0,str(OLD/'review'))
from verify_completion import optimal_colorings

def cycles(n,edges,stop=True):
    adj=[[] for _ in range(n)]
    for a,b in edges:adj[a].append(b);adj[b].append(a)
    found=set()
    for a in range(n):
        def visit(v,first,mask):
            for w in adj[v]:
                if w==a and v>first:
                    k=mask.bit_count()
                    found.add(k)
                    if stop and k>=4 and not k&(k-1):return True
                if w>a and not mask>>w&1 and visit(w,first,mask|(1<<w)):return True
            return False
        for b in adj[a]:
            if b>a and visit(b,b,(1<<a)|(1<<b)):return True
    return False if stop else sorted(found)

def candidates(base):
    edges=list(map(tuple,base['T']+base['M'])); color=base['color']; n=len(color)
    for a,b in edges:
        for z in (0,1):
            yield ('split',a,b,z),41,[e for e in edges if e!=(a,b)]+[(a,n),(b,n)],color+[z],n
    for v in range(n):
        near=[b if a==v else a for a,b in edges if v in (a,b)]
        vs=[i for i in range(n) if i!=v]; labels={x:i for i,x in enumerate(vs)}
        for a,b in combinations(near,2):
            if (a,b) in edges or (b,a) in edges:continue
            rem=next(w for w in near if w not in (a,b))
            new=[(labels[i],labels[j]) for i,j in edges if i!=v and j!=v]
            yield ('remove',v,a,b),39,new+[(labels[a],labels[b])],[color[i] for i in vs],labels[rem]

def main():
    base=json.loads((OLD/'completion_results.json').read_text())[-1]['result']
    tested=free=0;optima=[];gaps={}
    for move,n,edges,col,port in candidates(base):
        tested+=1
        adj=[set() for _ in range(n)]
        for a,b in edges:adj[a].add(b);adj[b].add(a)
        assert all(len(x)==3-(v==port) for v,x in enumerate(adj))
        if any(adj[a]&adj[b] for a,b in edges) or any(len(x&y)>1 for x,y in combinations(adj,2)):continue
        T=[(a,b) for a,b in edges if col[a]!=col[b]]
        if cycles(n,T):continue
        free+=1
        opt,_,_=optimal_colorings(n,edges)
        gap=len(edges)-len(T)-opt
        gaps[gap]=gaps.get(gap,0)+1
        if not gap:
            optima.append(dict(move=move,n=n,edges=edges,color=col,port=port,
                               exact_min_mono=opt,crossing_lengths=cycles(n,T,False)))
    out=dict(tested=tested,crossing_free_girth5=free,gaps=gaps,optimal=optima)
    print(tested,free,gaps,'optimal',len(optima),flush=True)
    (HERE/'bridge_caps.json').write_text(json.dumps(out,separators=(',',':'))+'\n')

def all_cuts():
    base=json.loads((OLD/'completion_results.json').read_text())[-1]['result']
    reps=set();checked=0;orders={};possible=[]
    for move,n,edges,_,port in candidates(base):
        key=tuple(sorted(tuple(sorted(e)) for e in edges))
        if key in reps:continue
        reps.add(key)
        adj=[set() for _ in range(n)]
        for a,b in edges:adj[a].add(b);adj[b].add(a)
        if any(adj[a]&adj[b] for a,b in edges) or any(len(x&y)>1 for x,y in combinations(adj,2)):continue
        opt,_,opts=optimal_colorings(n,edges)
        # Relatively short physical cycles give a cheap exact rejection filter.
        masks=set()
        for a in range(n):
            def short(v,used,k):
                if k==8:
                    if a in adj[v]:masks.add(used)
                    return
                for w in adj[v]:
                    if w>a and not used>>w&1:short(w,used|(1<<w),k+1)
            short(a,1<<a,1)
        # Canonically alternate a witnessed simple eight-cycle. Multiple
        # cyclic orders on the same eight sites are handled conservatively.
        filters=[]
        for mask in masks:
            start=(mask&-mask).bit_length()-1
            def order(v,seq):
                if len(seq)==8:return seq if start in adj[v] else None
                for w in adj[v]:
                    if mask>>w&1 and w not in seq:
                        result=order(w,[*seq,w])
                        if result:return result
            seq=order(start,[start]);assert seq
            alternating=sum(1<<v for v in seq[::2])
            filters.append((mask,alternating,mask^alternating))
        for col in opts:
            if col&1:continue
            checked+=1
            if any(col&m in (a,b) for m,a,b in filters):continue
            T=[(a,b) for a,b in edges if (col>>a^col>>b)&1]
            if cycles(n,T):continue
            possible.append(dict(move=move,n=n,edges=edges,color=[col>>v&1 for v in range(n)],
                                 port=port,exact_min_mono=opt,crossing_lengths=cycles(n,T,False)))
            print('first qualifying cap',move,n,checked,flush=True)
            break
        orders[n]=orders.get(n,0)+1
        if possible:break
    out=dict(stop='first qualifying cap or exhaustion',tested_girth5_by_order=orders,
             normalized_colorings_checked=checked,witnesses=possible)
    print(orders,checked,'found',len(possible),flush=True)
    (HERE/'bridge_allcuts.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
if __name__=='__main__':
    if '--all-cuts' in sys.argv:all_cuts()
    else:main()
