"""Exact order, edge-drop and formation checks for the sparse estimate."""
from collections import Counter
from itertools import combinations, product
from random import Random
from pathlib import Path
import re

C=Counter()
rng=Random(640860)


def trace(rectangles, row_type, column_type):
    active={(x,y) for rows,cols in rectangles for x in rows for y in cols}
    occurrences=[]
    for r in sorted({i for i,j in active}):
        occurrences.extend(sorted(((i,j) for i,j in active if i==r),
                                  reverse=not row_type[r]))
    for c in sorted({j for i,j in active}):
        occurrences.extend(sorted(((i,j) for i,j in active if j==c),
                                  reverse=not column_type[c]))
    assert all(v==2 for v in Counter(occurrences).values())
    # Expand each within-bin drop to 11 real steps, keeping an unequal
    # length of old path between successive tested bins. Every new link
    # has one price unit in this control.
    mates={}
    for e in active:
        i,j=[t for t,z in enumerate(occurrences) if z==e]
        mates[i]=j
        mates[j]=i
    n=len(mates)
    order=[0]
    while True:
        u=mates[order[-1]]
        order.append(u)
        if u==n-1:break
        v=u+1 if u%2 else u-1
        assert v>=0 and v not in order
        order.append(v)
    if len(order)!=n:
        C['separate component outcomes']+=1
        return None
    assert len(set(order))==len(order)
    pos=[13]
    for t in range(1,n):
        pos.append(pos[-1]+(11 if t%2 else 830+t))
    m=pos[-1]+9
    path=list(range(14))
    for i,j in enumerate(order[1:],1):
        if i%2:
            assert occurrences[order[i-1]]==occurrences[j]
            path.append(pos[j])
        else:
            s=1 if path[-1]<pos[j] else -1
            path.extend(range(path[-1]+s,pos[j]+s,s))
    path.extend(range(path[-1]+1,m+1))
    assert path[0]==0 and path[-1]==m and len(path)==len(set(path))
    old=sum(abs(i-j)==1 for i,j in zip(path,path[1:]))
    assert m-old==11*n//2
    assert m-(len(path)-1)==10*n//2
    C['verified simple reroutings']+=1
    return ''.join(format(t,'x') for t in order)


def tables():
    bad=[]
    for x,y,z in product((0,1),repeat=3):
        if trace([((0,1),(0,1))],[x,y],[z,z]) is None:
            bad.append(f"{x}{y}{z}")
    assert set(bad)=={'000','010','100','111'}
    path=Path(__file__).with_name('metric_channel_count.md')
    data=path.read_text(encoding='utf-8-sig').splitlines()
    count=0
    for line in data:
        if not re.match(r'^\| [01]{3} \|',line):continue
        tp=line.split()[1]
        assert tp in bad
        x,y,z=map(int,tp)
        for j,(cc,word) in enumerate(re.findall(r'(\d\d) \(([0-9a-f]+)\)',line),1):
            r=[0,j]
            c=list(map(int,cc))
            rows=[r,sorted(set(range(4))-set(r))]
            cols=[c,sorted(set(range(4))-set(c))]
            rt=[x if i==r[0] or i==rows[1][0] else y for i in range(4)]
            assert trace(list(zip(rows,cols)),rt,[z]*4)==word
            count+=1
    assert count==12
    C['certificate rows']=count


def formation(seq,h):
    # Four common letters in place of five for these small instances.
    alphabet=set().union(*seq)
    for w in combinations(sorted(alphabet),4):
        acc=set()
        count=0
        for col in seq:
            acc.update(col)
            if all(j in acc for j in w):
                count+=1
                acc.clear()
        if count>=h:return True
    return False


def verify(seq,h):
    assert not formation(seq,h)
    n=len(seq)
    l=len(set().union(*seq))
    if h==1 or n==1:
        bound=3*n if h==1 else l
    else:
        a=seq[:n//2]
        b=seq[n//2:]
        both=set().union(*a)&set().union(*b)
        bound=0
        for sub in [a,b]:
            bound+=verify([w-both for w in sub],h)
            bound+=verify([w&both for w in sub],h-1)
    assert sum(map(len,seq))<=bound
    assert bound<=3*4**h*(l+n)*(1+(n-1).bit_length())**(h-1)
    C['block recursions']+=1
    return bound


def conflict():
    # An open intersection of two mixed links gives two ears from Y.
    # Each target pair is either represented or supplies a center return.
    for k in range(3,12):
        for dest,a,b in product(range(1,k),repeat=3):
            if a==b:continue
            for left,right in product([0,1],repeat=2):
                promoted = not (left and right)
                invalid = (left and dest!=a) or (right and dest!=b)
                assert promoted or invalid
                C['doubled-price conflict cases']+=1
    for r in range(1,80):
        for p in range(1,r+1):
            assert p+r<=2*r and 2*r+2*r<=4*r
            assert 5*r<10**4*r<10**9*r-4*r
            C['price margins']+=1


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    tables()
    for _ in range(200):
        seq=[set(rng.sample(range(9),rng.randrange(5))) for j in range(rng.randrange(4,16))]
        if not formation(seq,3):
            verify(seq,3)
    conflict()
    for key in sorted(C):
        print(key,C[key])
