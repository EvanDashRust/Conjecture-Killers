"""For a physically skipped dyadic in a fixed pair's attainable interval,
minimize a one-circuit, at-most-two-arc crossing jump. Test whether a
substitute pair attaining the same power is already in the exchanged region.
"""
from collections import Counter,defaultdict
from itertools import combinations
from functools import lru_cache
import json
from blocks import HERE,dyadic
from review.verify_completion import cycles,ordered_witness


def main():
    data=json.loads((HERE/'completion_results.json').read_text())[-1]['result']
    E=data['T']+data['M'];nt=len(data['T'])
    bits=[1<<a|1<<b for a,b in E]
    adj=[[] for _ in range(data['n'])]
    for i,(a,b) in enumerate(E):
        adj[a].append((b,1<<i));adj[b].append((a,1<<i))
    pairs=defaultdict(lambda:defaultdict(list));cross=set();phys=defaultdict(list)
    @lru_cache(maxsize=150000)
    def sites(m):
        if not m:return 0
        b=m&-m
        return bits[b.bit_length()-1]|sites(m^b)
    @lru_cache(maxsize=100000)
    def odd(m):
        if not m:return 0
        b=m&-m
        return bits[b.bit_length()-1]^odd(m^b)
    for c in cycles(adj):
        mates=c>>nt;n=c.bit_count()
        if not mates:cross.add(c)
        if mates.bit_count()==2:
            pairs[mates][n].append(c)
            if dyadic(n):phys[n].append((sites(c),c))
    out=[]
    for m,ls in pairs.items():
        for target in (8,16,32):
            if target in ls or not min(ls)<target<max(ls):continue
            gaps=sorted((b-a,a,b) for a in ls for b in ls if a<target<b)
            best=None;hist=Counter();examples={};seen=0;metrics=[]
            for diff,a,b in gaps:
                if best is not None and diff>best:break
                for p in ls[a]:
                    for q in ls[b]:
                        D=p^q
                        if D not in cross or odd(p&~q).bit_count() not in (2,4):continue
                        best=diff;seen+=1
                        W=sites(D);Z=sites(p)|sites(q)
                        winD=next((c for v,c in phys[target] if v&~W==0),0)
                        winZ=next((c for v,c in phys[target] if v&~Z==0),0)
                        anyD=next((c for n,allcs in sorted(phys.items()) if n<=target for v,c in allcs if v&~W==0),0)
                        anyZ=next((c for n,allcs in sorted(phys.items()) if n<=Z.bit_count() for v,c in allcs if v&~Z==0),0)
                        label=('in_exchange' if winD else 'in_union' if winZ else 'outside_union',
                               'some_dyadic_on_exchange' if anyD else 'none_on_exchange',
                               'some_dyadic_in_union' if anyZ else 'none_in_union')
                        key=','.join(label);hist[key]+=1
                        def measure(z):
                            boundary=sum(bool(z>>x&1)!=bool(z>>y&1) for x,y in data['T'])
                            mates=sum(bool(z>>x&1)!=bool(z>>y&1) for x,y in data['M'])
                            inner=sum(bool(z>>x&1) and bool(z>>y&1) for x,y in data['M'])
                            edges=sum(bool(z>>x&1) and bool(z>>y&1) for x,y in data['T'])
                            return [z.bit_count(),boundary,mates,boundary-mates,inner,edges-z.bit_count()+1]
                        metrics.append(dict(label=key,exchange=measure(W),union=measure(Z),union_vertices=Z))
                        if key not in examples:
                            examples[key]=dict(old=ordered_witness(p,E),new=ordered_witness(q,E),
                                exchanged=ordered_witness(D,E),inside_target=ordered_witness(winZ,E) if winZ else None,
                                any_inside_union=ordered_witness(anyZ,E) if anyZ else None,
                                escape=ordered_witness(phys[target][0][1],E),exchange_edges=D)
            assert best is not None
            out.append(dict(mates=[i for i in range(10) if m>>i&1],target=target,min_jump=best,
                       count=seen,classifications=hist,examples=examples,metrics=metrics))
    print('skipped powers',[(v['mates'],v['target'],v['min_jump'],dict(v['classifications'])) for v in out],flush=True)
    (HERE/'jump_obstruction.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':main()
