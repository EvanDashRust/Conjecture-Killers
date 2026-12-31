"""Finite controls for one_foot_folds, distinct contacts and shared ends."""
from itertools import combinations, product


def orders():
    checked=0
    exceptional=0
    for q in range(2,6):
        pairs=list(combinations(range(q),2))
        for contacts in product(pairs, repeat=5):
            fail=[]
            for i,(a,b) in enumerate(contacts):
                if (all(hi<=a for lo,hi in contacts[:i]) and
                        all(lo>=b for lo,hi in contacts[i+1:])):
                    fail.append((a,b))
            assert all(r[1]<=s[0] for r,s in zip(fail,fail[1:]))
            assert sum(b-a for a,b in fail)<=q-1
            checked+=1
            exceptional+=len(fail)
    print("two-label tables",checked,"without inversions per record",exceptional)


def passages():
    P=[('P',i) for i in range(10)]
    Q=[('Q',i) for i in range(10)]
    cases=0
    for i,j in combinations(range(len(P)),2):
        u,v=('u',i),('v',j)
        for k,l in combinations(range(len(Q)),2):
            a=P[:i+1]+[u]+Q[l:]
            b=Q[:k+1]+[v]+P[j:]
            assert len(a+b)==len(set(a+b))
            assert {a[0],b[0]}=={P[0],Q[0]} and {a[-1],b[-1]}=={P[-1],Q[-1]}
            assert len(a+b)-2==i+2+9-l+k+2+9-j
            cases+=1
        z=('cut',i)
        c=P[:i+1]+[u,z,v]+P[j:]
        assert len(c)==len(set(c)) and len(c)-1==i+4+9-j
    print("inverted guards",cases,"shared label tests",45)


if __name__=='__main__':
    orders()
    passages()
