"""The complete local six-rail inverse surgeries, with root-assigned outgoing rails."""
from itertools import combinations, permutations
from pathlib import Path
from full_bundle import patterns

def ordered_subsets(pool, n):
    for choice in combinations(pool,n):
        for p in permutations(choice):
            if p<=p[::-1]:
                yield p

def paths(edges, a, b):
    adj={}
    for u,v in edges:
        adj.setdefault(u,[]).append(v)
        adj.setdefault(v,[]).append(u)
    lengths=set()
    def visit(u,seen):
        if u==b:
            lengths.add(len(seen)-1)
        else:
            for v in adj.get(u,()):
                if v not in seen:
                    visit(v,seen|{v})
    visit(a,{a})
    return lengths

def records(colors):
    X=[i for i in range(6) if colors>>i&1]
    Y=[i for i in range(6) if i not in X]
    for a in X:
        for b in Y:
            outs={a:6,b:7}
            yield 0,(1<<a)|(1<<b),[(a,b),(a,6),(b,7)],outs
    for pool in (X,Y):
        es=[(a,6+j) for a in pool for j,b in enumerate(pool) if a!=b]
        es.extend((6+i,9+i) for i in range(3))
        yield 1,0,es,dict(zip(pool,range(9,12)))
    for k in range(1,4):
        for l in range(1,4):
            pats=[t for t in patterns(k,l) if {0,k}<={a for a,b in t} and {0,l}<={b for a,b in t}]
            pats=[t for t in pats if t==min(tuple(sorted(((k-a if xc else a),(l-b if yc else b)) for a,b in t))
                                            for xc in range(1+int(k==1)) for yc in range(1+int(l==1)))]
            for xs in ordered_subsets(X,k):
                for ys in ordered_subsets(Y,l):
                    for triad in pats:
                        es=[];ex={}; base=6
                        for part,seq in enumerate((xs,ys)):
                            coords=sorted(z[part] for z in triad)
                            assert coords[0]==0 and coords[-1]==len(seq)
                            root=coords[1]
                            for i,v in enumerate(seq):
                                es.extend(((v,base+i),(v,base+i+1)))
                                ex[v]=base+i+(i>=root)
                            base+=len(seq)+1
                        es.extend((6+i,7+k+j) for i,j in triad)
                        outs={}
                        for v,s in sorted(ex.items()):
                            es.append((s,base))
                            outs[v]=base
                            base+=1
                        yield 2+k+l,0,es,outs

def main():
    rows=[]
    counts={}
    for colors in range(64):
        if colors.bit_count()!=3: continue
        group=list(records(colors));counts[colors]=len(group)
        rows.append(f"{colors} {len(group)}")
        for typ,flips,es,outs in group:
            mask=sum(1<<i for i in outs)
            n=max(max(p) for p in es)+1
            row=[typ,flips,mask,n,len(es)]
            row.extend(v for pair in es for v in pair)
            row.extend(outs.get(i,i) for i in range(6))
            for a,b in combinations(range(6),2):
                forbidden=0
                if a in outs and b in outs:
                    for h in paths(es,a,b):
                        for p in (4,8,16,32):
                            if p>h:
                                forbidden|=1<<(p-h)
                row.append(forbidden)
            rows.append(" ".join(map(str,row)))
    assert len(set(counts.values()))==1
    print("states",len(counts),"jobs per state",next(iter(counts.values())))
    (Path(__file__).parent/"bundle_grammar.txt").write_text("\n".join(rows)+"\n")
if __name__=="__main__":
    main()
