"""Finite controls of the closing-length sweep."""
from random import Random
from itertools import product,combinations
rng=Random(620)
tiles=segments=tests=0
for _ in range(7000):
    steps=[rng.randint(1,18) for _ in range(rng.randint(1,60))]
    c=sum(steps);p=c+rng.randrange(1,c+1)
    m=[p]
    for d in steps:m.append(m[-1]-d)
    pos=[x-m[-1] for x in m[:-1]]
    for i,d in enumerate(steps):
        assert pos[i]==sum(steps[i:]) and pos[i]-d==m[i+1]-m[-1]
        tiles+=1
    P=[1<<rng.randrange(8) for d in steps]
    for i,j in combinations(range(len(steps)),2):
        if pos[i]+P[i]==pos[j]+P[j]:
            D=P[i]+P[j]+sum(steps[i:j])
            assert D==2*P[j] and D>=4
            tests+=1
    t=rng.randint(1,2000); a=rng.randint(1,t)
    origins=sorted(set(rng.randrange(t+1) for j in range(20)))
    marks=[]
    # Closed equal-length segments clipped at the right end.
    for x in origins:
        if not marks or x>marks[-1][1]:marks.append([x,min(t,x+a)])
        else: marks[-1][1]=min(t,x+a)
    assert len(marks)<=t//a+1
    assert sum(min(b-z+1,(a*a+t-1)//t+2) for z,b in marks)<= (t//a+1)*((a*a+t-1)//t+2)
    segments+=len(marks)
print("tile charges, union components, matched power identities",tiles,segments,tests)
cases=0
for p in range(4,400):
    s=3*p
    q=1<<(p-1).bit_length()
    for a in range(p+1):
        assert 0<=q-a<=s
        cases+=1
print("single dyadic range checks",cases)
print("PASS elementary price coordinates only")
