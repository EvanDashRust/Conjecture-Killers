"""Exact terminal transfers on partial 3-tree regions of a minimum two-pole.

A child meets a parent only on three labeled anchors. A physical simple
path/circuit uses at most one contiguous passage in that child. A passage
records whether it occupies the third anchor internally.
"""
from functools import cache
from itertools import combinations,permutations,product
from collections import Counter
import sys

ENDPOINTS=((1,2),(0,2),(0,1))
LIMIT=int(sys.argv[sys.argv.index('--limit')+1]) if '--limit' in sys.argv else 32
KEEP=(1<<(LIMIT+1))-1
POW=sum(1<<v for v in (4,8,16,32) if v<=LIMIT)


@cache
def add(a,b):
    if a.bit_count()>b.bit_count():return add(b,a)
    ans=0
    while a:
        bit=a&-a
        ans|=b<<(bit.bit_length()-1)
        a-=bit
    return ans&KEEP


def permute(key,p):
    degrees,menus=key
    return tuple(degrees[i] for i in p),tuple(menus[i] for i in p)


def sym(key):
    return min(permute(key,p) for p in permutations(range(3)))


def arcs(bare,children,bag_size=4):
    adj=[[] for _ in range(bag_size)]
    def put(i,j,color,interior,menu):
        if menu:
            adj[i].append((j,color,interior,menu))
            adj[j].append((i,color,interior,menu))
    for i,j in bare:put(i,j,0,0,2)
    for m,(face,(_,menus)) in enumerate(children):
        for k,(u,v) in enumerate(ENDPOINTS):
            avoid,occupy=menus[k]
            put(face[u],face[v],1<<m,0,avoid)
            put(face[u],face[v],1<<m,1<<face[k],occupy)
    return adj


def signature(bare,children,boundary=True,bag_size=4):
    adj=arcs(bare,children,bag_size)
    menus=[[0,0] for _ in range(3)]
    def walk(start,v,sites,colors,active,depth,previous):
        for w,c,extra,lengths in adj[v]:
            if c&colors or extra&sites:continue
            if w==start:
                if depth==0:continue
                # In a two-step circuit prohibit reversing the same bare edge.
                # A child arc cannot repeat because its color is already used.
                if depth==1 and not c and previous==0:continue
                if add(active,lengths)&POW:return True
                continue
            if sites>>w&1:continue
            lengths=add(active,lengths)
            if not lengths:continue
            mask=sites|extra|1<<w
            if boundary and start<3 and start<w<3:
                third=3-start-w
                menus[third][(mask>>third)&1]|=lengths
            if walk(start,w,mask,colors|c,lengths,depth+1,c):return True
        return False
    for start in range(bag_size):
        if walk(start,start,1<<start,0,1,0,-1):return None
    return tuple(tuple(m) for m in menus)


def expand(keys, record=None):
    states={permute(k,p) for k in keys for p in permutations(range(3))}
    faces=[(0,1,3),(0,2,3),(1,2,3)]
    options=sorted((face,key) for face in faces for key in states)
    result=set()
    origins={}
    def visit(children,counts,lo):
        for bits in range(8):
            out=tuple(counts[i]+((bits>>i)&1) for i in range(3))
            if not all(1<=n<=2 for n in out) or counts[3]+bits.bit_count()<3:continue
            bare=tuple((i,3) for i in range(3) if bits>>i&1)
            menus=signature(bare,children)
            if menus is not None:
                key=sym((out,menus))
                result.add(key)
                origins.setdefault(key,(bare,tuple(children)))
                if record is not None:
                    record(key,bare,children)
        for i in range(lo,len(options)):
            face,key=options[i]
            if any(counts[v]+key[0][j]>2 for j,v in enumerate(face[:2])):continue
            # x and the other members of one face have at most two total
            # contacts in the union of the child components on that face.
            if sum(k[0][2] for f,k in children if f==face)+key[0][2]>2:continue
            nc=list(counts)
            for j,v in enumerate(face):nc[v]+=key[0][j]
            child=(*children,options[i])
            if signature((),child,False) is not None:visit(child,nc,i)
    visit((),[0]*4,0)
    return result,origins


def fixedpoint():
    states=set()
    history={}
    while True:
        new,org=expand(states)
        for key in new-states:history[key]=org[key]
        print('clean boundary states',len(new),'by degree',dict(Counter(k[0] for k in new)),flush=True)
        if new==states:return states,history
        assert states<=new
        states=new


def check_root(keys):
    # 0 and 1 name the two terminals. 01 is only an edge of the completion.
    faces=list(combinations(range(4),3))
    oriented=sorted({permute(k,p) for k in keys for p in permutations(range(3))})
    options=[(f,k) for f in faces for k in oriented]
    possible=[(i,j) for i,j in combinations(range(4),2) if (i,j)!=(0,1)]
    visited=0
    def visit(children,counts,lo):
        nonlocal visited
        for bits in range(1<<len(possible)):
            d=counts.copy()
            bare=[]
            for i,(u,v) in enumerate(possible):
                if bits>>i&1:
                    bare.append((u,v))
                    d[u]+=1
                    d[v]+=1
            if d[:2]!=[2,2] or min(d[2:])<3:continue
            visited+=1
            if signature(bare,children,False) is not None:
                print('clean root',bare,children,flush=True)
                return True
        for i in range(lo,len(options)):
            face,key=options[i]
            nc=list(counts)
            for j,v in enumerate(face):nc[v]+=key[0][j]
            if max(nc[:2])>2:continue
            if any(sum(k[0][j] for f,k in children if f==face)+key[0][j]>2
                   for j in range(3)):continue
            child=(*children,options[i])
            if signature((),child,False) is not None and visit(child,nc,i):return True
        return False
    clean=visit((),[0]*4,0)
    print('eligible root completions tested after pruning',visited,'clean root exists',clean,flush=True)
    return clean


if __name__=='__main__':
    states,history=fixedpoint()
    check_root(states)
