"""Finite controls for occupied_tightness.md §§2 and 5."""
from itertools import combinations, product
from collections import Counter


def rank_test():
    ntest=0
    for n in range(1,8):
        for y in product(range(4),repeat=n):
            c=Counter(y)
            ranks=[sum(t<=a for t in y) for a in y]
            assert sum(ranks)-n*(n+1)//2==sum(m*(m-1)//2 for m in c.values())
            for i,a in enumerate(y):
                assert sum(t>a for t in y[:i]) >= i+1-ranks[i]
            ntest+=1
    print("rank configurations:",ntest)


def sequences(n):
    for k in range(1,n):
        for firsts in combinations(range(n-1),k):
            for lasts in combinations(range(1,n),k):
                if not all(a+1<b for a,b in zip(firsts,lasts)):
                    continue
                if not all(a<b for a,b in zip(firsts[1:],lasts)):
                    continue
                if not all(a>=b for a,b in zip(firsts[2:],lasts)):
                    continue
                yield list(zip(firsts,lasts))


def path(ears,p):
    v=ears[0][0]
    P=[v]
    for i in range(p,len(ears),2):
        a,b=ears[i]
        P.extend(range(v+1,a+1))
        P.append(('ear',i))
        P.append(b)
        v=b
    P.extend(range(v+1,ears[-1][1]+1))
    return P


def check_chain():
    count=Counter()
    for E in sequences(10):
        a,b=E[0][0],E[-1][1]
        tracks=path(E,0),path(E,1)
        assert set(tracks[0][1:-1]).isdisjoint(tracks[1])
        for u,x in combinations(range(a+1,b),2):
            if not (u<E[0][1] and x>E[-1][0]):
                continue
            if len(E)>1 and not(u<=E[1][0] and x>=E[-2][1]):
                continue
            assert sum(u in T for T in tracks)==1
            assert sum(x in T for T in tracks)==1
            P,Q=tracks if u in tracks[0] else tuple(reversed(tracks))
            guard='guard'
            before=['Ys','v']
            after=['y','Yt']
            assert all(ear[1]>u for ear in E)
            if x in P:
                paths=(Q,before+[guard]+P[P.index(u):P.index(x)+1]+['station']+after)
                count['common']+=1
            else:
                paths=(Q[:Q.index(x)+1]+['station']+after,before+[guard]+P[P.index(u):])
                count['different']+=1
            line=paths[0]+paths[1]
            assert len(line)==len(set(line))
            assert {P[0] for P in paths}=={a,'Ys'}
            assert {P[-1] for P in paths}=={b,'Yt'}
            assert 'station' in line and 'guard' in line
            if len(E)>1 and (u==E[1][0] or x==E[-2][1]):
                count['including endpoint tie']+=1
    print("chain layouts:",dict(count))


if __name__=='__main__':
    rank_test()
    check_chain()
    print("all finite order and two-path checks passed")
