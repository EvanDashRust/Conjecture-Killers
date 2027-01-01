"""Build an entire finite subcubic control, enumerate and lift every cycle."""
from collections import Counter
from itertools import combinations,product

import networkx as nx


SMALL=list(range(65,69))
FIXED=[128,130]
LARGE=list(range(313,321))+[385,387]+list(range(395,403))
PRICES=SMALL+FIXED+LARGE
M=3
COLS=4


def dyadic(k):
    return k>0 and not (k&(k-1))


def graph():
    g=nx.Graph()
    def vertex():
        v=len(g)
        g.add_node(v)
        return v
    def join(a,b,n=1):
        assert a!=b and n>0
        row=[a]+[vertex() for _ in range(n-1)]+[b]
        for s,t in zip(row,row[1:]):
            assert not g.has_edge(s,t)
            g.add_edge(s,t)
    def fork(a,b):
        c,d=vertex(),vertex()
        join(a,c)
        join(b,d)
        return c,d
    def steps(a,b,minimum,gain,repeats):
        for _ in range(repeats):
            p,q=vertex(),vertex()
            join(a,p)
            join(p,q,gain)
            join(p,q,2*gain)
            minimum-=1+gain
            a=q
        join(a,b,minimum)
    def names(a,b,prices,d):
        if len(prices)==1:
            join(a,b,prices[0]-6-2*d)
            return
        cut=len(prices)//2
        for vals in (prices[:cut],prices[cut:]):
            names(*fork(a,b),vals,d+1)
    left=[vertex() for _ in range(COLS)]
    right=[vertex() for _ in range(COLS)]
    for i in range(COLS-1):
        join(left[i],left[i+1])
        if i==1:
            steps(right[i],right[i+1],4*M+2,2,M)
        else:
            join(right[i],right[i+1])
    lead=[]
    for i in range(COLS):
        a,b=fork(left[i],right[i])
        lead.append((left[i],a))
        steps(a,b,SMALL[0]-2,1,len(SMALL)-1)
        c,d=fork(a,b)
        steps(c,d,FIXED[0]-4,2,1)
        names(*fork(c,d),LARGE,0)
    assert nx.is_biconnected(g) and set(dict(g.degree).values())=={2,3}
    assert len(set(x for e in lead for x in e))==2*COLS
    return g,lead,left,right


def all_cycles(g):
    # Eliminate degree-two chains *only* as a search index. Record all
    # segments in both directions with their private sites for final checks.
    main={x for x in g if g.degree(x)!=2}
    adj={x:[] for x in main}
    for x in main:
        for y in g[x]:
            w=[x,y]
            while w[-1] not in main:
                nxt=[z for z in g[w[-1]] if z!=w[-2]]
                assert len(nxt)==1
                w.append(nxt[0])
            assert x!=w[-1]
            adj[x].append(w)
            assert nx.is_simple_path(g,w)
    assert sum(len(path)-1 for ways in adj.values() for path in ways)==2*g.number_of_edges()
    compressed=nx.MultiGraph()
    compressed.add_nodes_from(main)
    choices={}
    for x in main:
        for p in adj[x]:
            y=p[-1]
            if x<y:
                compressed.add_edge(x,y)
                choices.setdefault((x,y),[]).append(p)
                choices.setdefault((y,x),[]).append(p[::-1])
    for cycle in nx.simple_cycles(compressed):
        assert len(cycle)>=2
        if len(cycle)==2:
            x,y=cycle
            for a,b in combinations(choices[x,y],2):
                yield a[:-1]+b[:0:-1]
            continue
        packs=[choices[i,j] for i,j in zip(cycle,cycle[1:]+cycle[:1])]
        for chain in product(*packs):
            yield [v for p in chain for v in p[:-1]]


def run():
    g,lead,left,right=graph()
    marker={v:i for i,(u,v) in enumerate(lead)}
    counts=Counter()
    lengths=set()
    witnessed=set()
    for circuit in all_cycles(g):
        size=len(circuit)
        assert len(set(circuit))==size and size>=3 and not dyadic(size)
        # Count each actual lead edge, not just one of the fork sites.
        used=[]
        for j,node in enumerate(circuit):
            if node in marker:
                i=marker[node]
                if left[i] in (circuit[j-1],circuit[(j+1)%size]):
                    used.append(i)
        assert len(used) in [0,2]
        counts[len(used)]+=1
        if used:
            i,j=sorted(used)
            lengths.add((i,j,size))
            # Follow the two sections on this literal cycle.
            lens=[]
            for k in (i,j):
                a=circuit.index(left[k])
                b=circuit.index(right[k])
                direct=(b-a)%size
                if circuit[(a+1)%size]!=lead[k][1]:
                    direct=size-direct
                assert direct in PRICES
                lens.append(direct)
            rail=size-sum(lens)
            witnessed.add((i,j,*lens,rail))
    expected=set()
    for i,j in combinations(range(COLS),2):
        for a,b in product(PRICES,repeat=2):
            ks=range(4*M+1,6*M+2,2) if i<=1<j else [0]
            for k in ks:
                length=a+b+2*(j-i)+k
                assert (i,j,length) in lengths
                expected.add((i,j,a,b,2*(j-i)+k))
    assert expected==witnessed
    assert counts[2]==(2**(len(SMALL)-1)+2+len(LARGE))**2*(2+4*(2**M))
    assert all(any(dyadic(a+b-r) for a,b in product(PRICES,repeat=2))
               for r in range(1,5))
    assert 319+128+65==512 and {319,128,65}<=set(PRICES)
    print("actual order edges degrees",len(g),g.number_of_edges(),
          sorted(Counter(d for v,d in g.degree).items()))
    print("cycles by number of leads",sorted(counts.items()))
    print("independent pair and rail prices",len(witnessed),"different pair totals",len(lengths))
    print("triple target",319+128+65,"traversable triples",counts[3])


if __name__=="__main__":
    run()
