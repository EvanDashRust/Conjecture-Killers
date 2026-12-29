"""Synthetic checks for the entropy, finite two-name and canopy arguments."""
from itertools import combinations, product
from random import Random

RNG = Random(640421)


def powers(start, end):
    n = 1 << max(1, (start-1).bit_length())
    while n <= end:
        yield n
        n *= 2


def intervals():
    # Test the exact reverse-chain rule on short random strings. For these
    # small sizes use powers chosen by width, without asymptotic notation.
    rows = checks = missed = 0
    for _ in range(1600):
        a = RNG.randrange(1, 30)
        w = RNG.randrange(3, 16)
        low, high = [a], [a+w]
        for i in range(RNG.randrange(100, 600)):
            k = RNG.randrange(400)
            l, u = (1, 1) if k else (2, 5)
            if 1 <= k < 3:
                l = RNG.randrange(2, 12)
                u = 2*l+1
            low.append(low[-1]+l)
            high.append(high[-1]+u)
        W = high[-1]-low[-1]
        rows += 1
        last = 0
        doubles = 0
        for p in powers(max(high[0]+1, 5+2*W), low[-1]//2):
            checks += 1
            hit = [i for i, (l, u) in enumerate(zip(low, high)) if l <= p <= u]
            if len(hit)>=4:
                assert hit == list(range(hit[0], hit[-1]+1))
                continue
            i = next(j for j,x in enumerate(high) if x>=p)
            assert i>0 and i+3<len(low) and low[i+3]>p and i>last
            assert high[i+3]-low[i+3]-2>=2*(high[i-1]-low[i-1]-2)
            last=i+3
            doubles += 1
            missed += 1
        assert (w-2)*2**doubles<=W-2
    assert checks and missed
    print("entropy chains, powers, short hits", rows, checks, missed)


def windows():
    # The constants for the 13 disjoint windows, including endpoint slack.
    rows=0
    for t in (1, 2, 3, 11, 79, 123456789, 2**500+3):
        windows=[(2**(24+3*j)*t,2**(25+3*j)*t) for j in range(13)]
        assert windows[-1][1] == 2**61*t
        assert (4096*t-11*t)//12>=300*t
        assert 80*(4097*t+t)+3*t < 2**19*t
        for (_,x),(y,_) in combinations(windows, 2):
            assert x<=y//4
            assert 2*(y-x-2**20*t)>2*t+y
            assert 2**69*t-(1+2**60)*t-2**20*t>20*(2**61+1)*t
            rows+=1
    print("station window pairs",rows)


def reflection():
    # Worst coordinate collisions at 16 supplies and arbitrary even offsets.
    cases=0
    for _ in range(600):
        Q=RNG.randrange(1,15)
        R=RNG.randrange(max(Q+1,12),350)
        # Two choices per coordinate, each name forbidden to at most one supply.
        names=[RNG.sample(range(20),2) for i in range(R+1)]
        low=[[s+RNG.randint(-min(s,Q),Q) for n in rows]
             for s,rows in enumerate(names)]
        available=[{s for s,row in enumerate(names) if a not in row}
                   for a in range(16)]
        S=max(available,key=len)
        assert 8*len(S)>=7*(R+1)
        for z in range((R+1)//2,3*R//2+1):
            s=next(i for i in S if z-i in S)
            u=z-s
            a,b=next((i,j) for i,j in product(range(2),repeat=2)
                     if names[s][i]!=names[u][j])
            required=20*Q+2*z-2*low[s][a]-2*low[u][b]
            assert required%2==0 and 16*Q<=required<=24*Q
            cases+=1
    print("reflected placements", cases)


def metric_moves():
    rows=0
    for _ in range(180):
        n=RNG.randrange(8,65)
        left = [0]
        right = [0]
        adj = [[] for _ in range(n)]
        side=[0]*n
        for j in range(1,n):
            targets=left if j%2 else right
            p=RNG.choice(targets)
            side[j]=1 if j%2 else 2
            targets.append(j)
            d=RNG.randrange(1,50)
            adj[p].append((j,d))
            adj[j].append((p,d))
        D=[[0]*n for _ in range(n)]
        for i in range(n):
            todo=[(i,-1,0)]
            while todo:
                u,p,d=todo.pop()
                D[i][u]=d
                todo.extend((v,u,d+w) for v,w in adj[u] if v!=p)
        radial=D[0]
        for _ in range(150):
            a,c=RNG.sample(left[1:],2)
            b,d=RNG.sample(right[1:],2)
            deficit=radial[a]+radial[c]-D[a][c]
            assert not deficit%2
            f=deficit//2
            first=D[a][c]+D[c][b]-D[a][b]
            second=D[a][d]+D[d][c]-D[a][c]
            assert first==2*(radial[c]-f)>=0
            assert second==2*(radial[d]+f)
            assert first+second==2*(radial[c]+radial[d])
            rows+=1
    print("tree insertions", rows)


def paired_clean():
    # Nonempty longitudinal paths between P3 entries in the exceptional
    # P3 P1 P1 P3 configuration. A unit route can be extended by crossing P1.
    rows=0
    for g in (3,4):
        for a,b in product(range(4),repeat=2):
            for c,d in product(range(2),repeat=2):
                if a+b!=g or c+d!=g-2:
                    continue
                u,v=1+a+c,1+b+d
                assert u+v==2*g
                k=min(u,v)
                if k==1:
                    assert a+c==0 or b+d==0
                    k=2
                assert any(i+j+k==6 for i,j in product((1,2),repeat=2))
                rows+=1
    print("paired-strand configurations",rows)


if __name__=="__main__":
    intervals()
    windows()
    reflection()
    metric_moves()
    paired_clean()
