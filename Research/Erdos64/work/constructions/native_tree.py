"""Native finite treewidth search bundled with native_spectra.c.

Only combinatorial tables are initialized in Python; the C library filters
joins and takes the canonical orbit representative. States are plain bytes.
"""
import ctypes as C
from collections import defaultdict
from itertools import combinations,permutations
from pathlib import Path
from functools import lru_cache
from struct import Struct
from time import perf_counter
import sys

from tree_stripped import star
from tree_search import union_patterns,remap
HERE=Path(__file__).parent
lib=C.CDLL(str(HERE/'native_spectra.dll'))


def ints(items):
    vals=list(items)
    return (C.c_int*len(vals))(*vals)


class Algebra:
    def __init__(self,n,target,long_format=False):
        global lib
        long_format=long_format or target>16
        if n==6:long_format=True
        dll='native_spectra6.dll' if n==6 else ('native_spectra64.dll' if long_format else 'native_spectra.dll')
        if target==64 and n<6:dll='native_spectra_limit64.dll'
        if any(x.startswith('--girth=')for x in sys.argv):
            assert n==6
            dll='native_spectra_girth.dll'
        lib=C.CDLL(str(HERE/dll))
        self.n=n
        vertices=range(n)
        patterns=set()
        for a,b in combinations(vertices,2):
            extra=[v for v in vertices if v not in (a,b)]
            for k in range(len(extra)+1):
                for sub in combinations(extra,k):
                    patterns.add((((a,b),),sum(1<<v for v in sub)))
            for c,d in combinations(extra,2):
                rest=[v for v in extra if v not in (c,d)]
                for k in range(len(rest)+1):
                    for sub in combinations(rest,k):
                        patterns.add((tuple(sorted(((a,b),(c,d)))),sum(1<<v for v in sub)))
                if len(rest)>=2:
                    for e,f in combinations(rest,2):
                        patterns.add((tuple(sorted(((a,b),(c,d),(e,f)))),0))
        ps=self.ps=sorted(patterns)
        ids=self.ids={p:i+1 for i,p in enumerate(ps)}
        perms=list(permutations(vertices))
        self.count=len(perms)
        self.format=Struct('<'+('Q' if long_format else 'I')*(len(ps)+1))
        self.length=self.format.size
        self.scratch=C.create_string_buffer(self.length*len(perms))
        self.output=C.create_string_buffer(self.length)
        moves=ints(ids[remap(p,o)]for o in perms for p in ps)
        orders=ints(v for o in perms for v in o)
        proj=ints(0 if any(x in pair for pair in pairs) else ids[(pairs,mask&~(1<<x))]
                 for x in vertices for pairs,mask in ps)
        unions=ints(-1 if dest=='cycle' else ids.get(dest,0)
                    for a in ps for b in ps for dest in [union_patterns(a,b)])
        direct=ints(ids[(((a,b),),0)] for a,b in combinations(vertices,2))
        lib.configure(n,len(ps),len(perms),target,moves,orders,proj,unions,direct,len(direct))
        for opt in sys.argv:
            if opt.startswith('--girth='):
                g=int(opt.split('=')[1]);assert 3<=g<=8
                lib.extra_lengths(sum(1<<i for i in (3,5,6,7)if i<g))
        self.empty=bytes(self.length)

    @lru_cache(None)
    def star(self,x,ns):
        ds,fs=star(self.n,x,ns)
        vals=[0]*(len(self.ps)+1)
        vals[0]=sum(d<<(2*j) for j,d in enumerate(ds))
        for p,v in fs:
            vals[self.ids[p]]=v
        # For a four-star encode the clipped central degree for unrestricted graphs.
        vals[0]=sum(min(3,d)<<(2*j) for j,d in enumerate(ds))
        return self.format.pack(*vals)

    @lru_cache(None)
    def orientations(self,state):
        lib.all_orders(state,self.scratch)
        raw=self.scratch.raw
        return b''.join(set(raw[j:j+self.length]for j in range(0,len(raw),self.length)))

    def attach(self,s,o,cubic):
        oriented=self.orientations(o)
        cnt=lib.merge_batch(s,oriented,len(oriented)//self.length,int(cubic),self.scratch)
        if cnt:
            raw=self.scratch.raw
            return {raw[i*self.length:(i+1)*self.length]for i in range(cnt)}
        return ()

    def factor(self,s,x,ns,cubic):
        if lib.make_factor(s,self.star(x,ns),x,int(cubic),self.output):
            return self.output.raw

    @lru_cache(None)
    def degrees(self,s):
        d=int.from_bytes(s[:4],'little')
        return tuple((d>>(2*i))&3 for i in range(self.n))


def search(n,target,cubic,cap,seconds,verbose=100,alg=None,record=False,measure=False):
    if alg is None:alg=Algebra(n,target)
    nodes=[alg.empty];seen={alg.empty};factorSet=set();factors=[];fresh=[]
    parents={alg.empty:('empty',)}
    ids={alg.empty:0};derivations=defaultdict(set)
    joins=0; start=perf_counter()
    def add(state,factor,origin):
        if state is None:return
        if state not in seen:
            ids[state]=len(nodes)
            seen.add(state);nodes.append(state)
            if record:parents[state]=origin
        if measure:
            if origin[0]=='join':branch=(ids[origin[2]],ids[origin[3]])
            else:branch=(ids[origin[2]],)
            derivations[ids[state]].add(branch)
        if factor and state not in factorSet:
            factorSet.add(state);factors.append(state);fresh.append(state)
    def join(s,t):
        nonlocal joins
        joins+=1
        if cubic and sum(alg.degrees(s))+sum(alg.degrees(t))>3*n:return
        for u in alg.attach(s,t,cubic):
            add(u,False,('join',0,s,t))
    for i,s in enumerate(nodes):
        ds=alg.degrees(s)
        if i and all(d in (0,3)for d in ds):
            print('COMPLETED',i,len(nodes),flush=True);return
        for x in range(n):
            neighbors=[j for j in range(n)if j!=x and (not cubic or ds[j]<3)]
            lo=max(0,3-ds[x])
            hi=min(lo,len(neighbors)) if cubic else len(neighbors)
            for k in range(lo,hi+1):
                for ns in combinations(neighbors,k):
                    add(alg.factor(s,x,ns,cubic),True,('forget',0,s,x,ns))
        while fresh:
            f=fresh.pop()
            for old in nodes[1:i]:join(old,f)
        if i:
            for f in factors:join(s,f)
        if i%verbose==0 or i+1==len(nodes):
            print(i+1,len(nodes),len(factors),joins,round(perf_counter()-start,2),flush=True)
        if len(nodes)>cap or perf_counter()-start>seconds:
            print('BUDGET LIMITED',flush=True);return
    print('EXHAUSTED',flush=True)
    if measure:
        measured={};stack=set()
        def bound(i):
            if i in measured:return measured[i]
            if i in stack:raise ValueError(('pumpable state',i))
            stack.add(i)
            value=max((sum(bound(j)for j in branch)+(len(branch)==1) for branch in derivations[i]),default=0)
            stack.remove(i);measured[i]=value
            return value
        byterm=defaultdict(int)
        for i,state in enumerate(nodes):
            terminals=sum(d>0 for d in alg.degrees(state))
            byterm[terminals]=max(byterm[terminals],bound(i)+terminals)
        print('maximum order per active terminal count',sorted(byterm.items()),flush=True)
    return (nodes,factors,parents) if record else (nodes,factors)


if __name__=='__main__':
    search(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='cubic',int(sys.argv[4]),int(sys.argv[5]),
           measure='--measure' in sys.argv)
