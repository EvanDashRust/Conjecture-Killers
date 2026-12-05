"""Compare all unresolved rooted K4/K3,3 labelings against literal expanded graphs."""
from collections import Counter, deque
from itertools import combinations, product, permutations

from substitution_banks import oriented_passes, labelings

TOKEN = (None, b"Bw", b"FANTO", b"N???GgIcAOEAIA`OGS?")


def decode(raw):
    n=raw[0]-63
    g=[set()for _ in range(n)]
    pairs=[(u,v)for v in range(1,n)for u in range(v)]
    for k,(u,v) in enumerate(pairs):
        if (raw[1+k//6]-63)>>(5-k%6)&1:
            g[u].add(v)
            g[v].add(u)
    return g


def paths(g,start,finish,maxlen):
    result=set()
    def visit(v,seen,n):
        if v==finish:
            result.add(n)
        elif n<maxlen:
            for w in g[v]-seen:
                visit(w,seen|{w},n+1)
    visit(start,{start},0)
    return result


def physical(atom,root,labels,chosen):
    whole=[]
    attachments={}
    for i,kind in enumerate(labels):
        if i==root:
            continue
        logical=sorted(atom[i])
        base=len(whole)
        if kind==0:
            whole.append(set())
            attachments.update(((i,z),base) for z in logical)
            continue
        internal=decode(TOKEN[kind])
        ports=[j for j,row in enumerate(internal)if len(row)==2]
        if kind in (2,3):
            threshold={2:3,3:5}[kind]
            rare=next((a,b) for a,b in combinations(ports,2)
                      if not paths(internal,a,b,threshold-1))
            used=set(chosen[i])
            logical=[*chosen[i],next(z for z in logical if z not in used)]
            ports=[*rare,next(z for z in ports if z not in rare)]
        attachments.update(((i,z),base+x)for z,x in zip(logical,ports))
        whole.extend([{base+k for k in row}for row in internal])
    for i,row in enumerate(atom):
        for j in row:
            if i>j or root in(i,j):
                continue
            a,b=attachments[i,j],attachments[j,i]
            assert a!=b and b not in whole[a]
            whole[a].add(b)
            whole[b].add(a)
    terms=[attachments[j,root] for j in sorted(atom[root])]
    assert len(set(terms))==3
    assert all(len(row)>= (2 if i in terms else 3)for i,row in enumerate(whole))
    return whole,terms


def dyadic(g):
    limit=1<<(len(g).bit_length()-1)
    def search(s,v,used,n):
        if n>=4 and n&(n-1)==0 and s in g[v]:
            return True
        return n<limit and any(search(s,z,used|{z},n+1) for z in g[v]-used if z>s)
    return any(search(i,i,{i},1)for i in range(len(g)))


def bank(g,ports):
    banks=[paths(g,s,t,14)for s,t in combinations(ports,2)]
    if all({1,2}<=b for b in banks):return 1
    for kind,short,rare,upper in ((2,2,3,6),(3,3,5,14)):
        if any(all(set(range(rare if i==j else short,upper+1))<=b for i,b in enumerate(banks))
               for j in range(3)):return kind
    return tuple(tuple(sorted(b))for b in banks)


def main():
    for atom in ([[j for j in range(4)if j!=i]for i in range(4)],
                 [[j for j in range(6)if i//3!=j//3]for i in range(6)]):
        atom=list(map(set,atom))
        packed=[sum(1<<v for v in row)for row in atom]
        expected=Counter()
        actual=Counter()
        tested=skipped=0
        for root in range(len(atom)):
            for row in labelings(packed,root,0):
                expected.update(oriented_passes(packed,root,row))
                orient=[list(combinations(sorted(atom[i]),2)) if k in(2,3)else [None]
                        for i,k in enumerate(row)]
                for chosen in product(*orient):
                    g,ports=physical(atom,root,row,chosen)
                    tested+=1
                    if dyadic(g):
                        skipped+=1
                        continue
                    actual[bank(g,ports)]+=1
        assert actual==expected,(actual,expected)
        print(f"Order {len(atom)}: {tested} literal rooted graphs, {skipped} contain a dyadic, "
              f"remaining bank counts {sorted(actual.items())}")


if __name__=="__main__":
    main()
