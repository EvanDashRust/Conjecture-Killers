"""Irreducible five-site bags with all adhesions of size three.

Check each scaffold before assigning labeled physical child profiles. A
missing scaffold pair allows a split into four-site bags.  No clique edge
is interpreted as a physical edge unless it was selected as bare.
"""
from collections import Counter
from functools import cache
from itertools import combinations,permutations
from three_tree_fragments import fixedpoint,expand,signature,sym,permute,check_root
import sys

PAIRS=tuple(combinations(range(5),2))
FACES=tuple(combinations(range(5),3))
TRI=tuple(sum(1<<PAIRS.index(p) for p in combinations(f,2)) for f in FACES)
FULL=(1<<10)-1


def topologies(root):
    """Bare edges and multiplicities of child faces, up to bag symmetries."""
    group=[p for p in permutations(range(5))
           if (set(p[:2])=={0,1} if root else set(p[:3])=={0,1,2})]
    used=set()
    forced=1 if root else TRI[0]
    limited=2 if root else 3
    for b in range(FULL+1):
        if b&forced:continue
        bare=tuple(pair for i,pair in enumerate(PAIRS) if b>>i&1)
        degrees=tuple(sum(v in p for p in bare) for v in range(5))
        if max(degrees[:limited])>2:continue
        if signature(bare,(),False,5) is None:continue
        options=[(j,f) for j,f in enumerate(FACES) if (root or j) and (b&TRI[j]).bit_count()<=1]
        def emit(faces,lo,scaffold,d,cap):
            if scaffold==FULL and all(d[i]>=1 for i in range(limited)) and all(
                    d[i]+cap[i]>=3 for i in range(limited,5)):
                index=(bare,tuple(faces))
                if index not in used:
                    for p in group:
                        pb=tuple(sorted(tuple(sorted(p[i] for i in q)) for q in bare))
                        pf=tuple(sorted(tuple(sorted(p[i] for i in q)) for q in faces))
                        used.add((pb,pf))
                    yield index
            for a in range(lo,len(options)):
                j,f=options[a]
                copies=faces.count(f)
                if copies>=2 or copies and b&TRI[j]:continue
                if any(d[v]>=2 for v in f if v<limited):continue
                nd=list(d)
                nc=list(cap)
                for v in f:
                    nd[v]+=1
                    nc[v]+=1 if copies==0 else -1
                yield from emit(faces+(f,),a,scaffold|TRI[j],nd,nc)
        yield from emit((),0,b|forced,degrees,[0]*5)


@cache
def compatible(f,k,g,l):
    if len(set(f)&set(g))<2:return True
    return signature((),((f,k),(g,l)),False,5) is not None


@cache
def compatible_bare(bare,f,k):
    return signature(bare,((f,k),),False,5) is not None


def check_five(keys,root=False):
    states=sorted({permute(k,p) for k in keys for p in permutations(range(3))})
    limited=2 if root else 3
    tally=Counter()
    success={}
    for bare,faces in topologies(root):
        tally['scaffolds']+=1
        bd=[sum(v in q for q in bare) for v in range(5)]
        minima=[bd[i]+sum(i in f for f in faces) for i in range(5)]
        options={}
        for f in set(faces):
            within={v for q in bare if set(q)<=set(f) for v in q}
            duplicate=faces.count(f)>1
            options[f]=[k for k in states if all(d==1 or (v not in within and
                       not duplicate and (v>=limited or minima[v]<2)) for v,d in zip(f,k[0]))
                       and compatible_bare(bare,f,k)]
        ordered=sorted(faces,key=lambda f:(len(options[f]),f))
        def assign(children,d,i):
            if i==len(ordered):
                if min(d[limited:])<3 or (root and d[:2]!=[2,2]):return
                tally['feasible assignments']+=1
                menus=signature(bare,children,not root,5)
                if menus is None:return
                key=() if root else sym((tuple(d[:3]),menus))
                success.setdefault(key,(bare,children))
                return
            f=ordered[i]
            for k in options[f]:
                if i and f==ordered[i-1] and children[-1][1]>k:continue
                if any(not compatible(f,k,g,l) for g,l in children):continue
                if any(d[v]+k[0][j]>2 for j,v in enumerate(f) if v<limited):continue
                nc=d.copy()
                for v,value in zip(f,k[0]):nc[v]+=value
                nxt=(*children,(f,k))
                if i+1<len(ordered) and signature(bare,nxt,False,5) is None:continue
                assign(nxt,nc,i+1)
        assign((),bd,0)
    print('five-site', 'root' if root else 'stem',dict(tally),
          'clean states',len(success),'new',len(success.keys()-keys),flush=True)
    return success


if __name__=='__main__':
    if '--shapes' in sys.argv:
        for root in (False,True):
            print('root',root,Counter(len(f) for b,f in topologies(root)))
    else:
        states,_=fixedpoint()
        while True:
            new=expand(states)[0] | set(check_five(states))
            if new==states:break
            states=new
            print('combined profiles',len(states),flush=True)
        check_root(states)
        assert not check_five(states,True)
