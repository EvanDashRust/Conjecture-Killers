"""Synthetic tests for the three-port exchange and price identities."""
from random import Random
from collections import defaultdict, Counter
from itertools import permutations, product
rng=Random(40047103)
def split(path):
    out=[path[0]]
    for v in path[1:]:
        out.extend([(v,'in'),(v,'out')])
    return list(zip(out,out[1:]))

def paths(starts,sinks,interior):
    out=[[c] for c in starts]
    for v in interior:
        out[rng.randrange(3)].append(v)
    for s,p in zip(sinks,out):p.append(s)
    return out

def trial(old,new):
    F=set(e for p in old for e in split(p))
    G=set(e for p in new for e in split(p))
    cap=F|G
    res=defaultdict(list)
    for e in G-F:
        res[e[0]].append(e[1])
    for e in F-G:
        res[e[1]].append(e[0])
    owner={}
    for i in [0,1]:
        for u,v in split(old[i]):owner[v]=(i,u)
    q=['b']
    prev={'b':None}
    while q:
        x=q.pop(0)
        if x in owner:break
        for y in sorted(res[x],key=str):
            if y not in prev:
                prev[y]=x
                q.append(y)
    assert x in owner
    pre=[]
    z=x
    while z is not None:
        pre.append(z)
        z=prev[z]
    pre.reverse()
    used=owner[x][0]
    while x!='a':
        i,x=owner[x]
        assert i==used
        pre.append(x)
    assert len(pre)==len(set(pre))
    for e in zip(pre,pre[1:]):
        r=e[::-1]
        if r in F:F.remove(r)
        else:
            assert e in cap and e not in F
            F.add(e)
    assert F.issubset(cap)
    keep=split(old[1-used])
    assert all(e in F for e in keep)
    adj=defaultdict(list)
    for u,v in F:adj[u].append(v)
    assert len(adj['a'])==1 and len(adj['b'])==2
    ends=set()
    visited=set()
    for s in ['a','b']:
        for first in adj[s]:
            t=first
            while True:
                assert t not in visited
                visited.add(t)
                if not adj[t]:
                    assert t[0] in 'ABC' and t[1]=='out'
                    ends.add(t[0])
                    break
                assert len(adj[t])==1
                t=adj[t][0]
    assert len(ends)==3
    return len(pre)-1

def matching(records,Q):
    left=list(range(len(records)))
    made=0
    while len(left)>4*(2*Q+1):
        by1,by2=defaultdict(list),defaultdict(list)
        for i in left:
            a,b,_=records[i]
            by1[a].append(i)
            by2[b].append(i)
        k=next(i for i in left if len(by1[records[i][0]])>=3 and len(by2[records[i][1]])>=3)
        i=next(j for j in by1[records[k][0]] if j!=k)
        j=next(j for j in by2[records[k][1]] if j!=k and j!=i)
        assert records[i][0]+records[j][1]+records[k][2]==2
        for v in [i,j,k]:left.remove(v)
        made+=1
    return made

if __name__=='__main__':
    c,steps=0,0
    for size in range(24):
        for _ in range(500):
            pool=list(range(size))
            old=paths('aab','ABC',pool)
            rng.shuffle(pool)
            sinks=list('ABC')
            rng.shuffle(sinks)
            other=paths('abb',sinks,pool)
            steps+=trial(old,other)
            c+=1
    print('exchanges',c,'residual edges',steps)
    made=0
    for Q in (3,5,7,12,23,40):
        records=[]
        for _ in range(100*Q):
            ax,al,as_,bx,bu,br=[rng.randint(1,(Q-1)//2) for _ in range(6)]
            p=rng.randint(1,200)
            pos=[as_+bx+p,ax+bu+p,al+br+p]
            neg=[as_+bu,al+bx,ax+br+p]
            assert sum(pos)-sum(neg)==2*p
            ds=(as_+bx+1-as_-bu,ax+bu+1-al-bx,al+br+1-ax-br-1)
            assert sum(ds)==2 and all(abs(d)<=Q for d in ds)
            records.append(ds)
        count=matching(records,Q)
        assert count>=30*Q
        made+=count
    print('disjoint triples',made)
