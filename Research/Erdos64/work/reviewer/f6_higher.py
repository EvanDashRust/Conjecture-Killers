"""Find and validate actual simple cycles in the materialized f(6) witness."""
from collections import defaultdict
from pathlib import Path
import gzip,json,sys
from f6_mark import HERE,short_cycles

def run(cert):
    z=json.loads((HERE/cert).read_text());order=z['order']
    raw=gzip.decompress((HERE/f'f6_{order}.edges.gz').read_bytes()).decode()
    edges={tuple(map(int,row.split())) for row in raw.splitlines()}
    n=len(z['indices']) if 'indices' in z else 620
    sevens=set(z.get('sevens',[]))|{v for v in range(n) if v%20 in z.get('periodic_sevens',[])}
    triangles=set(z.get('triangles',[]));block=[]
    for v in range(n):block.extend([v]*(3 if v in triangles else 7 if v in sevens else 15))
    assert len(block)==order
    adj=[set() for _ in range(order)];base=[set() for _ in range(n)];ports={}
    for u,v in edges:
        adj[u].add(v);adj[v].add(u)
        x,y=block[u],block[v]
        if x!=y:
            assert (x,y) not in ports
            base[x].add(y);base[y].add(x);ports[x,y]=u;ports[y,x]=v
    base=[sorted(row) for row in base]
    cycles=short_cycles(base)
    if all((v+1)%n in row for v,row in enumerate(base)):
        cycles.append(tuple(range(n)))
        for u,row in enumerate(base):
            for v in row:
                if u<v and v-u not in (1,n-1):
                    cycles.append(tuple(range(u,v+1)))
                    cycles.append(tuple(range(v,n))+tuple(range(u+1)))
    cycles=sorted(set(cycles),key=lambda c:(len(c),c))
    cache={}
    def options(x,s,t):
        if (x,s,t) not in cache:
            c={}
            def dfs(p):
                v=p[-1]
                if v==t:
                    c.setdefault(len(p),p);return
                for y in sorted(adj[v]):
                    if block[y]==x and y not in p:dfs(p+(y,))
            dfs((s,));cache[x,s,t]=c
        return cache[x,s,t]
    result={}
    for k in range(7,order.bit_length()):
        target=1<<k
        for c in cycles:
            if 15*len(c)<target or 2*len(c)>target:continue
            opts=[options(x,ports[x,c[i-1]],ports[x,c[(i+1)%len(c)]]) for i,x in enumerate(c)]
            lo,hi=sum(min(a) for a in opts),sum(max(a) for a in opts)
            if not lo<=target<=hi:continue
            assert all(len(o)==max(o)-min(o)+1 for o in opts)
            rem=target-lo;p=[]
            for o in opts:
                inc=min(rem,max(o)-min(o));p+=o[min(o)+inc];rem-=inc
            assert rem==0 and len(set(p))==len(p)==target
            assert all(tuple(sorted((u,v))) in edges for u,v in zip(p,p[-1:]+p[:-1]))
            result[target]=p;print(target,'base cycle',len(c),'min',lo,'max',hi,flush=True);break
        assert target in result
    (HERE/f'f6_{order}_higher_cycles.json').write_text(json.dumps(result,separators=(',',':'))+'\n')

if __name__=='__main__':run(sys.argv[1])
