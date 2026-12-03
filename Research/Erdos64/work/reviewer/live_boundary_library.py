"""Exact three-interface compositions with one seed and any catalogued ≤6-pole."""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations,product
import json
from time import perf_counter

from live_boundary_joins import BASE,PAIR,POW,SMALL,canonical,code_graph,combine,has_cycle,orbits


def right_data(graph):
    n=len(graph);ps=[[[] for v in graph] for u in graph]
    for start in range(n):
        def walk(v,used,depth):
            if v>start:ps[start][v].append((used,1<<depth))
            for w in graph[v]:
                if not used>>w&1:walk(w,used|1<<w,depth+1)
        walk(start,1<<start,0)
    @lru_cache(maxsize=None)
    def pair(i,j,k):
        clean=through=0
        for used,bit in ps[i][j]:
            if used>>k&1:through|=bit
            else:clean|=bit
        return clean,through
    return pair


def index(bound=16):
    lhs=[];eligible=[0]*4;blocked=[[0]*bound for _ in range(6)]
    by_profile={}
    for g6 in SMALL:
        graph=code_graph(g6)
        for x,ds,profile in orbits(graph):
            for offsets in product((0,1),repeat=3):
                info=(g6,x,offsets)
                key=(ds.count(2),profile,offsets)
                if key in by_profile:
                    lhs[by_profile[key]].append(info);continue
                label=len(lhs);by_profile[key]=label;lhs.append([info]);bit=1<<label
                for lo in range(ds.count(2)+1):eligible[lo]|=bit
                for h,(i,j,k) in enumerate(PAIR):
                    clean,through=profile[h];both=clean|through
                    for length in range(1,bound):
                        shift=length+offsets[i]+offsets[j]
                        if both<<shift&POW:blocked[2*h][length]|=bit
                        if (both if offsets[k] else clean)<<shift&POW:blocked[2*h+1][length]|=bit
    @lru_cache(maxsize=None)
    def forbidden(h,mask):
        result=0
        while mask:
            bit=mask&-mask;mask^=bit;result|=blocked[h][bit.bit_length()-1]
        return result
    return lhs,eligible,forbidden


def run(extra=None):
    lhs,eligible,forbidden=index(46 if extra else 16);t=perf_counter();record={};counts=Counter()
    print('left signature/orientation types',len(lhs),'raw',sum(map(len,lhs)),flush=True)
    base=BASE.parent/'constructions';templates={g6:code_graph(g6) for g6 in SMALL}
    files=[extra] if extra else sorted(base.glob('blocks*.g6'))
    for file in files:
        source=file.read_text()
        if extra:
            lines=[]
            for token in json.loads(source):
                graph=code_graph(token);kind=sum(len(row)==2 for row in graph)
                if len(graph)>15:lines.append(f'{kind} {token}')
        else:lines=source.splitlines()
        for line in lines:
            kind,token=line.split();kind=int(kind)
            if kind<4:continue
            g=code_graph(token);profiles=right_data(g);counts['right']+=1
            for y in combinations(range(len(g)),3):
                right=sum(len(g[w])==2 for w in y);minimum=kind-right
                if minimum>3:continue
                valid=eligible[minimum];counts['triples']+=1
                for h,(i,j,k) in enumerate(PAIR):
                    a,b=profiles(y[i],y[j],y[k]);valid &=~forbidden(2*h,a)&~forbidden(2*h+1,b)
                    if not valid:break
                while valid:
                    bit=valid&-valid;valid^=bit
                    for code,x,offsets in lhs[bit.bit_length()-1]:
                        counts['passed']+=1
                        joined=combine(templates[code],g,x,y,[(i,i,o) for i,o in enumerate(offsets)])
                        deg=[len(row) for row in joined];d=deg.count(2)
                        if min(deg)<2 or d>3:continue
                        can=canonical(joined)
                        if can in record:continue
                        mask=[sum(1<<u for u in row) for row in joined]
                        assert not any(has_cycle(mask,1<<p) for p in range(2,len(mask).bit_length()))
                        record[can]=dict(left=code,right=token,x=x,y=y,offsets=offsets,deg2=d,order=len(g)+len(templates[code])-offsets.count(0))
        print(file.name,counts,len(record),round(perf_counter()-t,2),flush=True)
    (BASE/('live_boundary_'+extra.stem+'.json' if extra else 'live_boundary_library.json')).write_text(json.dumps(record,indent=2)+'\n')
    print('orders',Counter((v['deg2'],v['order']) for v in record.values()),flush=True)


if __name__=='__main__':
    import sys
    from pathlib import Path
    run(Path(sys.argv[1]) if len(sys.argv)>1 else None)
