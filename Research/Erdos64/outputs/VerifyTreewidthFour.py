"""Verify the treewidth-four theorem with Python's standard library.

Run: python VerifyTreewidthFour.py 5 32 all
The five boundary positions implement treewidth four. The 'all' option
allows arbitrary degrees and enforces minimum degree three on forgetting
a vertex. The completed check has 6742 states and 15726753 joins.

At a bag B a graph is represented by the degrees on B and every system of
vertex-disjoint nonempty paths with distinct endpoints in B. A path system
records ordered-free pairs of terminal endpoints, its internal vertices
in B, and its possible total lengths through 32. Partial graphs have no
edges entirely in B. At a forget operation add any incident bag edges,
forget the vertex, and replace its now free slot by an isolated placeholder.
The result of a forget is called a factor. Joining factors generates all
bag subtrees by associativity; combine previously disjoint interiors and
identify B, trying every bijection. In a nice decomposition defer each
edge to the first forget of one of its ends, when the other end is still
in the bag. Complete nonempty graphs can finish with a final nonempty bag.
"""
from collections import defaultdict
from functools import cache
from itertools import combinations,permutations
from time import perf_counter
import sys


class Profiles:
    def __init__(self,n,limit,cubic):
        self.n=n;self.limit=limit;self.cubic=cubic;self.mask=(2<<limit)-1
        self.perms=tuple(permutations(range(n)));self.ident=tuple(range(n))
        self.shapes=[]
        for ends in (2,4):
            for vertices in combinations(range(n),ends):
                pairs=(((vertices[0],vertices[1]),),) if ends==2 else tuple(
                    tuple(sorted(((vertices[0],v),tuple(x for x in vertices[1:] if x!=v))))
                    for v in vertices[1:])
                other=[x for x in range(n)if x not in vertices]
                for p in pairs:
                    for t in range(len(other)+1):
                        for s in combinations(other,t):
                            self.shapes.append((p,sum(1<<v for v in s)))
        self.ids={p:i for i,p in enumerate(self.shapes)}
        self.moves={}
        for perm in self.perms:
            inv={v:i for i,v in enumerate(perm)}
            self.moves[perm]=tuple(self.ids[
                tuple(sorted(tuple(sorted((inv[a],inv[b])))for a,b in pairs)),
                sum(1<<inv[u]for u in range(n)if inside>>u&1)
            ]for pairs,inside in self.shapes)
        self.proj=[[None if any(x in e for e in pairs)else self.ids[pairs,m&~(1<<x)]
                    for pairs,m in self.shapes]for x in range(n)]
        self.targets=(4,8,16,32)[:{4:1,8:2,16:3,32:4}[limit]]
        self.closes=defaultdict(list);self.combine=defaultdict(dict)
        for i,a in enumerate(self.shapes):
            for j,b in enumerate(self.shapes):
                c=self.union(a,b)
                if c=='cycle':self.closes[i].append(j)
                elif c is not None:self.combine[i][j]=self.ids[c]

    def union(self,a,b):
        # Traverse the small graph made from the two terminal matchings.
        # Parallel matching edges form a two-edge cycle in this abstract graph.
        pa,ma=a;pb,mb=b
        if ma&mb or any(mb>>v&1 for e in pa for v in e) or any(ma>>v&1 for e in pb for v in e):
            return None
        edges=pa+pb
        adj=defaultdict(list)
        for i,(u,v) in enumerate(edges):
            adj[u].append((v,i));adj[v].append((u,i))
        marked=set();paths=[];inner=ma|mb
        for root in adj:
            if root in marked:continue
            todo=[root];ends=[];part=[]
            while todo:
                v=todo.pop()
                if v in marked:continue
                marked.add(v);part.append(v)
                if len(adj[v])==1:ends.append(v)
                else:inner|=1<<v
                todo.extend(w for w,_ in adj[v]if w not in marked)
            if not ends:
                return 'cycle' if len(part)==len(adj)else None
            paths.append(tuple(sorted(ends)))
        return tuple(sorted(paths)),inner

    @cache
    def orders(self,ds):
        sorted_ds=tuple(sorted(ds))
        return tuple(p for p in self.perms if tuple(ds[v]for v in p)==sorted_ds)

    def canon(self,ds,fs):
        return tuple(sorted(ds)),min(tuple(sorted((self.moves[p][i],v)for i,v in fs.items()))
                                     for p in self.orders(ds))

    @cache
    def complement(self,mask):
        out=0
        for l in range(1,self.limit+1):
            if mask>>l&1:
                for t in self.targets:
                    if l<t:out|=1<<(t-l)
        return out

    @cache
    def codes(self,s):
        ds,fs=s;present=forbid=0
        width=self.limit+1
        for i,lens in fs:
            present|=lens<<(width*i)
            invalid=self.complement(lens)
            for j in self.closes[i]:forbid|=invalid<<(width*j)
        if self.cubic:
            off=len(self.shapes)*width
            for v,d in enumerate(ds):
                present|=((1<<d)-1)<<(off+3*v)
                if d:forbid|=1<<(off+3*v+3-d)
        return present,forbid

    @cache
    def variants(self,s):
        ds,fs=s
        states={(tuple(ds[i]for i in p),tuple(sorted((self.moves[p][i],v)for i,v in fs)))
                for p in self.perms}
        return [(self.codes(t)[0],t)for t in states]

    @cache
    def convolution(self,a,b):
        val=0
        while a:
            low=a&-a;val|=b<<(low.bit_length()-1);a^=low
        return val&self.mask

    def join(self,s,t):
        ds,fs=s;es,gs=t
        new=dict(fs)
        for j,mask in gs:new[j]=new.get(j,0)|mask
        for i,mask in fs:
            destinations=self.combine[i]
            for j,other in gs:
                dest=destinations.get(j)
                if dest is not None:
                    val=self.convolution(mask,other)
                    if val:new[dest]=new.get(dest,0)|val
        return tuple(min(3,x+y)for x,y in zip(ds,es)),new

    @cache
    def star(self,x,ns):
        ds=tuple(min(3,len(ns)) if i==x else int(i in ns) for i in range(self.n))
        fs={self.ids[((tuple(sorted((x,v))),),0)]:2 for v in ns}
        for u,v in combinations(ns,2):fs[self.ids[(((u,v),),1<<x)]]=4
        return ds,tuple(sorted(fs.items()))

    def factors(self,s):
        ds,fs=s
        blocked=self.codes(s)[1]
        for x in range(self.n):
            ns=[j for j in range(self.n)if j!=x and (not self.cubic or ds[j]<3)]
            lo=max(0,3-ds[x]);hi=min(lo,len(ns))if self.cubic else len(ns)
            for k in range(lo,hi+1):
                for neighbors in combinations(ns,k):
                    star=self.star(x,neighbors)
                    if blocked & self.codes(star)[0]:continue
                    after,paths=self.join(s,star)
                    projs=self.proj[x];reduced={}
                    for i,v in paths.items():
                        j=projs[i]
                        if j is not None:reduced[j]=reduced.get(j,0)|v
                    yield self.canon(tuple(d if j!=x else 0 for j,d in enumerate(after)),reduced)


def verify(n,limit,cubic,measure=False):
    p=Profiles(n,limit,cubic)
    empty=((0,)*n,())
    states=[empty];seen={empty};factors=[];done=set()
    t=perf_counter();total=0;valid=0
    derivations=defaultdict(set);ids={empty:0}
    def add(s):
        if s not in seen:
            ids[s]=len(states);seen.add(s);states.append(s)
    def join(s,f):
        nonlocal total,valid
        total+=1
        blocked=p.codes(s)[1]
        for present,t in p.variants(f):
            if not (blocked & present):
                valid+=1
                ds,fs=p.join(s,t)
                after=p.canon(ds,fs)
                add(after)
                if measure:derivations[ids[after]].add((ids[s],ids[f]))
    for i,s in enumerate(states):
        if i and all(d in (0,3) for d in s[0]):
            raise AssertionError(('completed graph',i,s))
        for f in p.factors(s):
            add(f)
            if measure:derivations[ids[f]].add((ids[s],))
            if f not in done:
                done.add(f);factors.append(f)
                for old in states[1:i]:join(old,f)
        if i:
            for f in factors:join(s,f)
        if i%200==0 or i+1==len(states):
            print(i+1,len(states),len(factors),total,valid,round(perf_counter()-t,2),flush=True)
    print('CLOSURE COMPLETE',len(states),len(factors),total,flush=True)
    if measure:
        measured={};stack=set()
        def bound(i):
            if i in measured:return measured[i]
            if i in stack:raise ValueError(('PUMPABLE STATE',i))
            stack.add(i)
            value=max((sum(bound(j) for j in branch)+(len(branch)==1)
                       for branch in derivations[i]),default=0)
            stack.remove(i);measured[i]=value
            return value
        try:
            by_term=defaultdict(int)
            for i,s in enumerate(states):
                nonisolated=sum(d>0 for d in s[0])
                by_term[nonisolated]=max(by_term[nonisolated],bound(i)+nonisolated)
            print('maximum real order by active-terminal count',sorted(by_term.items()),flush=True)
        except ValueError as ex:print(ex,flush=True)
    return len(states),len(factors)


if __name__=='__main__':
    print(verify(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='cubic','--measure' in sys.argv))
