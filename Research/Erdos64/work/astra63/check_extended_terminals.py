"""Check the completed terminal graphs and every table update independently.

Use the receipt made by replay_extended_terminals.py. The graphs are also
used by the separate finite cut search. Python standard library only.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from sys import version_info

here=Path(__file__).resolve().parent


def readgraph(line):
    row=line.split()
    assert row[0]=='G'
    b,edge,q=map(int,row[1:4])
    values=[sum(int(y)<<(64*k) for k,y in enumerate(z.split('-'))) for z in row[4:]]
    n=len(values)
    assert all(0<=x<1<<n for x in values)
    g=[{j for j in range(n) if x>>j&1} for x in values]
    assert (b in g[0])==bool(edge)
    assert {i for i in range(n) if len(g[i])==2}=={0,b,q}
    assert len({0,b,q})==3 and min(map(len,g))==2
    for i in range(n):
        assert i not in g[i] and all(i in g[j] for j in g[i])
    return b,q,g


def ports(g):
    return [i for i,x in enumerate(g) if len(x)==2]


def maskgraph(n,mask):
    g=[set() for _ in range(n)]
    for i,(u,v) in enumerate(combinations(range(n),2)):
        if mask>>i&1:
            g[u].add(v)
            g[v].add(u)
    return g


def paths(g,s,t,deleted=()):
    def visit(p):
        if p[-1]==t:
            yield p
            return
        for y in g[p[-1]]-set(p)-set(deleted):
            yield from visit(p+[y])
    yield from visit([s])


def isomorphic(g,f):
    if len(g)!=len(f):
        return False
    n=len(g)
    def colour(adj,v):
        return (len(adj[v]),sorted(len(adj[w]) for w in adj[v]))
    options=[{y for y in range(n) if colour(g,x)==colour(f,y)} for x in range(n)]
    def extend(match):
        if len(match)==n:
            return True
        x=min((i for i in range(n) if i not in match),
              key=lambda i:(-len(g[i]&match.keys()),len(options[i]),i))
        for y in options[x]-set(match.values()):
            if all((j in g[x])==(k in f[y]) for j,k in match.items()):
                if extend({**match,x:y}):
                    return True
        return False
    return extend({})


def status(g):
    sites=set(range(len(g)))
    for cut in sites:
        q=[min(sites-{cut})]
        for v in q:
            q.extend(g[v]-set(q)-{cut})
        assert len(q)==len(g)-1
    cycles=set()
    for x,y in combinations(sites,2):
        if y in g[x]:
            cycles.update(len(p) for p in paths(g,x,y) if len(p)>2)
    assert not (cycles&{4,8,16})
    ranges=[]
    for x,y in combinations(ports(g),2):
        dist={len(p)-1 for p in paths(g,x,y)}
        assert dist==set(range(min(dist),len(g)))
        ranges.append(min(dist))
    assert len(ranges)==3
    return tuple(sorted(ranges)),tuple(sorted(cycles))


def profile(g,b,q):
    route=list(paths(g,0,b))
    distances={len(p)-1 for p in route}
    assert max(distances)==b
    raw=sum(1<<d for d in distances)
    length,where=min((len(p)-1,p.index(q)) for p in route if q in p)
    ans=set()
    for i,j in product(range(2),repeat=2):
        m=raw<<(i+j)
        if not m&2:
            ans.add((m,length+i+j,where+i))
    return ans


def history():
    lines=(here/'extended_terminals.txt').read_text(encoding='utf-8').splitlines()
    return [readgraph(x) for x in lines if x.startswith('G ')]


def shapes():
    found=[]
    for _,_,g in history():
        if not any(isomorphic(g,f) for f in found):
            found.append(g)
    return found


def verify():
    rows=(here/'extended_terminals.txt').read_text(encoding='utf-8').splitlines()
    assert rows[0]=='[ordinary]'
    mid=rows.index('[subcubic]')
    sp=rows.index('[spare]')
    def closed(data,lo,hi):
        assert len(data)==hi-lo+1
        totals=[]
        for b,line in enumerate(data,lo):
            nums=line.split()
            assert nums[-1]=='CLOSED'
            lower,k,n,leaves,ch,tri,d,m=map(int,nums[:-1])
            assert k==b and lower==2 and n==1+ch+tri
            assert leaves<=n and d<=n and m<=128
            if lo==2:assert m<=28
            totals.append((n,m))
        print("closed maxima",lo,hi,"calls",sum(n for n,m in totals),
              "largest order",max(m for n,m in totals))
    closed(rows[1:mid],20,22)
    closed(rows[mid+1:sp],2,27)

    graphs=history()
    expected=Counter((b,int(b in g[0])) for b,q,g in graphs)
    table={(4,2,1)}
    pos=sp+1
    visits=largest=0
    for b in range(2,17):
        for flag in range(2):
            if flag and b in {3,7,15}:
                continue
            k,f,n,c,leaves,m,e,h,t,size=map(int,rows[pos].split())
            pos+=1
            assert (k,f,c)==(b,flag,expected[b,flag])
            assert n==1+m+e+h+t and leaves<=n and size<=128
            visits+=n
            largest=max(largest,size)
        for k,q,g in graphs:
            if k==b:
                table.update(profile(g,b,q))
        assert rows[pos]=='T %d %d'%(b,len(table))
        pos+=1
    assert rows[pos:pos+len(table)]==['M %d %d %d'%z for z in sorted(table)]
    assert all(row.startswith('G ') for row in rows[pos+len(table):])
    print('three sockets calls',visits,'largest order',largest,
          'completions',len(graphs),'table size',len(table))
    reps=shapes()
    assert len(reps)==6
    old=[maskgraph(n,z) for n,z in
         [(3,7),(7,380208),(7,439472),(8,48641120),(8,91311172)]]
    assert all(sum(isomorphic(g,f) for f in reps)==1 for g in old)
    for g in reps:
        d,c=status(g)
        assert len(g)<15 or (len(g)==15 and d==(3,3,5) and max(map(len,g))==3)
        print('order',len(g),'degrees',sorted(map(len,g)),
              'port distances',d,'cycles',c)
        if len(g)==15:
            print('fifteen-site adjacency',*(sum(1<<j for j in x) for x in g))
    for b,q,g in graphs:
        assert len(g)==b+1
        status(g)
    print('PASS. Checks the records and their spectra, not exhaustiveness.')


if __name__=='__main__':
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    verify()
