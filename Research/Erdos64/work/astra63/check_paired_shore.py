"""Local congruence check for paired_shore.md, with a sharp physical control.
Standard Python 3.10 or later, assertions enabled.
"""
from itertools import combinations, product


def allowed(rail, word, g):
    # Coordinates on one rail, after putting its first leaf at zero.
    idx=[i for i,x in enumerate(word) if x in (rail,'B')]
    assert idx[0]==0
    slots=[(0,)]
    for i in idx[1:]:
        slots.append([x for x in range(-i-2,i+3) if x and
                      (i+2-abs(x))%g==0 and i+2+abs(x) not in (4,8)])
    for values in product(*slots):
        if len(set(values))<len(idx):continue
        at=dict(zip(idx,values,strict=True))
        for i,j in combinations(idx,2):
            d=abs(at[i]-at[j])
            h=2+j-i
            if d>h or (h-d)%g or h+d in (4,8):break
        else:
            yield at


def paired(word, g):
    count=0
    for p,q in product(allowed('P',word,g),allowed('Q',word,g)):
        # A rung in the word uses the whole subpath between its two tips.
        turns=[(min(i,j),max(i,j),x,y) for i,x in p.items() for j,y in q.items()]
        for (a,b,x,y),(c,d,z,w) in combinations(turns,2):
            if not (b<c or d<a):continue
            h=4+(b-a)+(d-c)
            u=abs(x-z)+abs(y-w)
            assert h<=9 and u<=16
            if h+u in (4,8):break
            if (x-z)*(y-w)<0 and (h<u or (h-u)%g):break
        else:
            count+=1
    return count


def word_test():
    strings=[''.join(w) for k in range(3) for w in product('PQ',repeat=k)]
    words=['B'+s+'B' for s in strings]+['B'+x+'X'+y+'B' for x,y in product(strings,repeat=2)]
    starts=['B'+''.join(w) for w in product('PQ',repeat=3)]
    assert len(words)==56 and len(starts)==8
    for g in range(3,18):
        assert not any(paired(w,g) for w in starts)
        good={w:k for w in words if (k:=paired(w,g))}
        expected={'BB':2}
        if g==3:expected['BXB']=2
        assert good==expected
        print('g',g,'initial extensions 0, leaf words',sorted(good.items()))


def connected(g, blocked=(), erased=()):
    live=set(range(len(g)))-set(blocked)
    todo=[min(live)]
    for v in todo:
        for w in g[v]&live:
            if (min(v,w),max(v,w)) not in erased and w not in todo:todo.append(w)
    return len(todo)==len(live)


def example():
    # Completely specified bipartite graph. The claimed properties below
    # are tested directly; no external graph catalogue is needed.
    jump=[17,27,-13,-59,-35,35,-11,13,-53,53,-27,21,57,11,-21,-57,59,-17]
    n=126
    g=[{(x-1)%n,(x+1)%n,(x+jump[x%len(jump)])%n} for x in range(n)]
    assert all(len(N)==3 and all(x in g[y] and (x+y)%2 for y in N)
               for x,N in enumerate(g))
    def short(start,v,used):
        if len(used)>=3 and start in g[v]:return True
        return len(used)<8 and any(short(start,w,used|{w}) for w in g[v]-used)
    assert not any(short(x,x,{x}) for x in range(n))
    # At most two deleted edges. If at most one is a rim edge the
    # Hamilton cycle already suffices.
    rim=[(i,i+1) for i in range(n-1)]+[(0,n-1)]
    for e,f in combinations(rim,2):
        assert connected(g,erased={e,f})
    for x,y in ((0,17),(1,28)):
        g[x].remove(y);g[y].remove(x)
    assert all(connected(g,blocked={x}) for x in range(n))
    assert {i for i in range(n) if len(g[i])==2}=={0,1,17,28}
    P=(0,1)
    A=(17,16,75,74,73,100,99,26,27,28)
    B=(17,16,75,74,73,72,89,88,87,30,29,28)
    for path in (P,A,B):
        assert len(path)==len(set(path))
        assert all(v in g[u] for u,v in zip(path,path[1:]))
    assert not set(P)&(set(A)|set(B))
    assert len(B)-len(A)==2
    print('bipartite control, physical orders',n,'paired totals',len(A),len(B))


if __name__=='__main__':
    assert __debug__
    word_test()
    example()
    print('PASS. Local words and explicit example.')
