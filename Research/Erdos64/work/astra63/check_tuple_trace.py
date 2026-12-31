"""Finite controls for paid_tuple_walks, tuple_trace and thin_tuple_trace.
Only integer and exact rational arithmetic is used. These checks exercise
the word/cost constructions, normalization and label/record trace identity.
They do not prove the spectral interpolation bound.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import permutations, product
from math import gcd
from random import Random

stats=Counter()
rng=Random(3551606)
def up(x):
    return 1<<(x-1).bit_length()

def power_word():
    for q in range(2,9):
        for _ in range(150):
            D=up(q+rng.randrange(20));p=rng.randint(1,40)
            cuts=sorted(rng.sample(range(1,D),q-1))
            prices=[y-x for x,y in zip([0]+cuts,cuts+[D])]
            k=rng.randrange(1,q)
            W=up(2*p*(D+4*p));s=(W//D-1)%(2*p)+1
            t=(W-s*D)//(2*p)
            assert t>=2*s and s*D+2*p*t==W
            word=[]
            for i in range(1,s+1):
                for a in range(q):
                    b=(a+1)%q
                    word.append((a,b,prices[a],False))
                    if b in [0,k]:
                        c=k-b
                        repeat=1+(t-2*s if i==s and b==0 else 0)
                        word.extend([(b,c,p,True),(c,b,p,True)]*repeat)
            # First trip starts at k, so its midpoint is role zero.
            at=k+1
            word=word[at:]+word[:at]
            assert word[0][0]==word[-1][1]==0 and word[0][3] and word[-1][3]
            assert len(word)<=14*q*max(p,max(prices))
            assert sum(row[2]for row in word)==W
            seen=set()
            for z,(a,b,j,special) in enumerate(word):
                assert word[z-1][1]==a
                if special:
                    seen.clear()
                    continue
                if not seen:seen.add(a)
                assert a in seen and b not in seen
                seen.add(b)
            stats['chord words']+=1
            stats['largest generated chord word']=max(stats['largest generated chord word'],len(word))

def thin_words():
    for a,b,c in product(range(1,11),repeat=3):
        g=gcd(a,b,c)
        if up(g)!=g:continue
        for root in (0,1,2):
            # The only non-tree edge is 1--2 of price c.
            def branch(v):
                if v==root:return [root,1 if root==0 else 0,root]
                return [root,v] if root*v==0 else [root,0,v]
            labels={frozenset((0,1)):a,frozenset((0,2)):b,frozenset((1,2)):c}
            words=[]
            for i,j in [(0,1),(0,2),(1,2)]:
                for width in ((1,3)if i==0 else (1,)):
                    w=branch(i)+[j,i,j][:width]+branch(j)[-2::-1]
                    edges=[frozenset(e)for e in zip(w,w[1:])]
                    assert 0 in edges[0] and 0 in edges[-1] and sum(0 not in e for e in edges)<=1
                    words.append(sum(labels[e]for e in edges))
            U=11*max(a,b,c)
            G=gcd(*words)
            assert max(words)<=U and up(G)==G
            coin=[x//G for x in words];m=coin[0]
            seen={0:0};todo=deque([0])
            while todo:
                u=todo.popleft()
                for v in coin:
                    w=(u+v)%m
                    if w not in seen:
                        seen[w]=seen[u]+v;todo.append(w)
            R=up(U*U)//G
            assert len(seen)==m and max(seen.values())<=R
            stats['tripod price lists']+=1

def mm(x,y):
    # Sparse rational matrices represented by dictionaries of rows.
    result={}
    for i,row in x.items():
        r={}
        for j,a in row.items():
            for k,b in y[j].items():
                r[k]=r.get(k,0)+a*b
        result[i]=r
    return result

def check_records(records):
    # Use role names 0,1,2. Check the word
    # 0--1--2--0 and its reverse. True label sets are role-separated.
    visits=[0,1,2,0,2,1]
    n=len(records)
    deg=[Counter(r[i]for r in records)for i in range(3)]
    mats=[];types=[]
    for a,b in zip(visits,visits[1:]+visits[:1]):
        M={x:{i:Q(1,d)for i,t in enumerate(records)if t[a]==x}for x,d in deg[a].items()}
        N={i:{t[b]:1}for i,t in enumerate(records)}
        assert sum(Q(1,deg[a][t[a]])for t in records)==len(deg[a])
        assert all(sum(r.values())==1 for r in M.values())
        step=mm(M,N)
        # Normalized forward and reverse products are transposes exactly.
        for x,dx in deg[a].items():
            for y,dy in deg[b].items():
                m=sum(t[a]==x and t[b]==y for t in records)
                assert step[x].get(y,0)*dx==Q(m,dy)*dy
        mats.extend([M,N]);types.extend([a,3])
    # Each elementary matrix above is a diagonal conjugate of the
    # corresponding normalized factor. Diagonals and traces on closed
    # segments therefore agree exactly.
    l=len(mats);witness={}
    for a in range(l):
        t=mats[a]
        for d in range(1,l+1):
            if d>1:t=mm(t,mats[(a+d-1)%l])
            b=(a+d)%l
            if types[a]==types[b]:
                witness[a,b]={z:r.get(z,0)for z,r in t.items()}
    trace=sum(witness[0,0].values())
    assert trace>=1
    collisions={(a,b):sum(v*witness[b,a][i]for i,v in diag.items())
                for (a,b),diag in witness.items() if a<b}
    expected=Counter();total=0
    # Enumerate only tours with the necessary intermediate equalities.
    def walk(seq,w):
        nonlocal total
        d=len(seq)
        if d==l:
            total+=w
            for a,b in collisions:
                if seq[a]==seq[b]:expected[a,b]+=w
            return
        for y,t in mats[d-1][seq[-1]].items():
            if d==l-1 and seq[0]not in mats[-1][y]:continue
            walk(seq+[y],w*t)
    for start in deg[0]:walk([start],1)
    assert total==trace
    assert all(expected[e]==v for e,v in collisions.items())
    stats['role arrays']+=1;stats['diagonal collision equalities']+=len(collisions)

if __name__=='__main__':
    power_word();thin_words()
    rows=list(product(*([range(2)]*3)))
    for m in range(1,256):
        check_records([x for j,x in enumerate(rows)if m>>j&1])
    check_records([rows[0],rows[0],rows[1],rows[2],rows[7]])
    print(dict(sorted(stats.items())))
    print('price and trace controls passed')
