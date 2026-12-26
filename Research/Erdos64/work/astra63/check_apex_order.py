"""Verify apex search counters, explicit graph records and their path spectra."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
from check_five_profiles import graph,ports,paths

def iso(g,h):
    if len(g)!=len(h):return False
    n=len(g)
    def measure(G,x):
        return len(G[x]),sorted((len(G[y]),len(G[y]&G[x])) for y in G[x])
    opt=[[y for y in range(n) if measure(g,x)==measure(h,y)] for x in range(n)]
    def extend(m):
        if len(m)==n:return True
        x=min((z for z in range(n) if z not in m),key=lambda z:(-len(g[z]&m.keys()),len(opt[z])))
        for y in opt[x]:
            if y not in m.values() and all((a in g[x])==(b in h[y]) for a,b in m.items()):
                if extend({**m,x:y}):return True
        return False
    return extend({})

def decode(values,n):
    assert all(0<=row<1<<n for row in values) and len(values)==n
    g=[{j for j in range(n) if value>>j&1} for value in values]
    assert all(x not in g[x] and all(x in g[y] for y in g[x]) for x in range(n))
    return g

def history(record,cap):
    L,N,*masks=record
    assert L<=N<=cap and N%2==0
    G=decode(masks,N)
    assert all(len(row)==3 for row in G)
    g=decode([row>>1 for row in masks[1:]],N-1)
    assert G[0]=={p+1 for p in ports(g)} and len(ports(g))==3
    for x,y in combinations(range(N-1),2):
        if y in g[x]:
            assert not any(k>2 and k&(k-1)==0 for k in paths(g,x,y))
    ranges=[]
    for x,y in combinations(ports(g),2):
        s={k-1 for k in paths(g,x,y)}
        assert s==set(range(min(s),N-1))
        ranges.append(min(s))
    assert N==L
    return g,tuple(sorted(ranges))

def verify(source):
    lines=Path(source).read_text(encoding='utf8').splitlines()
    totals=[]
    graphs=[]
    pending=[]
    cap=None
    for line in lines:
        if line.startswith('G '):
            pending.append(list(map(int,line.split()[1:])))
        else:
            parts=line.split()
            assert parts[0]=='T' and parts[-1]=='CLOSED'
            K,L,calls,leaves,chords,tripods,rows,hits,depth,n=map(int,parts[1:-1])
            if cap is None:cap=K
            assert K==cap and L==4+len(totals) and L<=n<=cap
            assert calls==1+chords+tripods and hits==len(pending) and leaves+hits<=calls
            assert depth<128 and rows>0
            assert all(g[0]==L for g in pending)
            graphs.extend(history(g,cap) for g in pending)
            totals.append((calls,rows))
            pending.clear()
    assert not pending and len(totals)==cap-3
    G15=decode((4098,13,74,22,40,208,164,352,1664,17664,2816,13312,10241,22528,8704),15)
    known=[graph(3,7),graph(7,380208),graph(7,439472),G15]
    counts=Counter()
    for g,ranges in graphs:
        copies=[k for k,h in enumerate(known) if iso(g,h)]
        assert len(copies)==1
        counts[(len(g),ranges)]+=1
    assert len(counts)==4
    print('apex order cap',cap,'lengths',len(totals),'calls',sum(x for x,y in totals),
          'price rows',sum(y for x,y in totals))
    for key in sorted(counts):print('physical order',key[0],'port distances',key[1],'histories',counts[key])
    print('PASS. Recorded graphs and counters only.')

if __name__=='__main__':
    assert __debug__
    verify(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('apex_order.txt'))
