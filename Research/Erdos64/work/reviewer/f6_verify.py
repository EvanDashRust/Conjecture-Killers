"""Rebuild the physical cubic graph and verify that all its external cycles exceed 64."""
import argparse, gzip, hashlib, heapq, json
from pathlib import Path

def verify(folder,certificate,write=False):
    z=json.loads((folder/certificate).read_text());raw=(folder/z['base']).read_bytes().strip()
    vals=[a-63 for a in raw];n=vals[1]*4096+vals[2]*64+vals[3]
    assert vals[0]==63
    stream=(v>>s&1 for v in vals[4:] for s in range(5,-1,-1));a=[[] for _ in range(n)]
    for v in range(n):
        for u in range(v):
            if next(stream):a[u].append(v);a[v].append(u)
    assert all(len(ns)==3 for ns in a)
    if 'indices' in z:mark=[ns[i] for ns,i in zip(a,z['indices'])]
    else:mark=[(v-1)%n for v in range(n)]
    all_seven=set(z.get('sevens',[]))|{v for v in range(n) if v%20 in z.get('periodic_sevens',[])}
    triangle=set(z.get('triangles',[]))
    assert all(t in ns for ns,t in zip(a,mark)) and len(mark)==n
    templ7=[(1,3),(3,4),(4,2),(5,1),(2,6),(3,5),(5,0),(0,6),(6,4)]
    templ15=templ7+[(u+7,v+7) for u,v in templ7]+[(1,8),(2,14),(14,9)]
    templates={7:(templ7,[0,1,2]),15:(templ15,[14,7,0]),3:([(0,1),(1,2),(2,0)],[0,1,2])}
    for size,(es,ports) in templates.items():
        local=[set() for _ in range(size)]
        for u,v in es:local[u].add(v);local[v].add(u)
        assert all(len(x)==(2 if i in ports else 3) for i,x in enumerate(local))
        cycles=set()
        for root in range(size):
            def scan(p):
                if len(p)>2 and root in local[p[-1]]:cycles.add(len(p))
                for u in local[p[-1]]:
                    if u>root and u not in p:scan(p+(u,))
            scan((root,))
        assert cycles.isdisjoint({4,8,16,32,64})
        arms={3:(1,1,1),7:(1,2,2),15:(1,3,3)}[size]
        for i,u in enumerate(ports):
            dist={u:0};stack=[u]
            for v in stack:
                for w in local[v]-dist.keys():
                    dist[w]=dist[v]+1;stack.append(w)
            assert all(dist[w]+1==arms[i]+arms[j] for j,w in enumerate(ports) if j!=i)
    base_cost={}
    actual=[];portmap={};order=0
    for v,ns in enumerate(a):
        size=3 if v in triangle else 7 if v in all_seven else 15
        es,ports=templates[size]
        portmap[v]={w:order+port for w,port in zip([mark[v]]+[w for w in ns if w!=mark[v]],ports)}
        actual += [(order+u,order+w) for u,w in es]
        for w in ns:
            cost=1 if size==3 or w==mark[v] else 2 if size==7 else 3
            e=tuple(sorted((v,w)));base_cost[e]=base_cost.get(e,0)+cost
        order+=size
    for u,v in base_cost:actual.append((portmap[u][v],portmap[v][u]))
    assert order==z['order']
    edges=sorted({tuple(sorted(e)) for e in actual});deg=[0]*order
    for u,v in edges:assert u<v;deg[u]+=1;deg[v]+=1
    assert len(edges)==len(actual) and all(d==3 for d in deg)
    # A shortest cycle is some edge ab plus a shortest a-b path avoiding that edge.
    weights=[[] for _ in range(n)]
    for (u,v),w in base_cost.items():weights[u].append((v,w));weights[v].append((u,w))
    shortest=10**7
    for (u,v),ew in base_cost.items():
        dist={u:0};q=[(0,u)]
        while q:
            dv,x=heapq.heappop(q)
            if dv!=dist[x]:continue
            if dv+ew>=shortest:break
            if x==v:shortest=dv+ew;break
            for y,w in weights[x]:
                if x==u and y==v:continue
                val=dv+w
                if val<dist.get(y,shortest):
                    dist[y]=val;heapq.heappush(q,(val,y))
    assert shortest>64
    data=''.join(f'{u} {v}\n' for u,v in edges).encode('ascii')
    digest=hashlib.sha256(data).hexdigest()
    if write:(folder/f'f6_{order}.edges.gz').write_bytes(gzip.compress(data,mtime=0))
    print('order',order,'edges',len(edges),'minimum external cycle',shortest,'sha256',digest)
    return shortest

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('certificate');ap.add_argument('--write',action='store_true')
    args=ap.parse_args();verify(Path(__file__).resolve().parent,args.certificate,args.write)
