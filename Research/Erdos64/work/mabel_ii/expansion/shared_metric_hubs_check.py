"""Run python -B shared_metric_hubs_check.py. Pure standard library."""
from itertools import product
from random import Random


def grid():
    count = 0
    for r,D in product((1,2,7,200,10000),(1,2,10,100,10000)):
        R = 10**9*r
        G = 10**4 * D*r*R
        last = G//4
        n = 1+(last-10*R)//(5*r)
        assert n>D*(R+4*r+2)
        assert 10*R-r >= 9*R and last+r <= G//3
        assert 2*(G//3+2*r)<G
        count += 1
    return count


def placement():
    # Exhaust length types on a shortened list with one guaranteed
    # ordinary exit in the last two steps when all required steps are small.
    Q = 6
    r,b,R,G = 1,10**4,10**9,10**14
    S,L = R,100*Q*G
    counts = [0,0,0]
    for word in product(product((S,L),repeat=2),repeat=Q):
        for reverse,project,err in product((False,True),(0,1),(-2*r,2*r)):
            lengths = list(word[::-1] if reverse else word)
            if lengths[0][0]==S and lengths[0][1]==L:
                lengths = [(v,u) for u,v in lengths]
            coord = [[0,0]]
            for pair in lengths:
                coord.append([x+y for x,y in zip(coord[-1],pair)])
            crop = b+1200*r
            # Ordered anchors at indices 0,...,Q in the current reading.
            def near(j,i):
                return coord[j][i]+10*R
            def ordinary(offset):
                assert 5*r < offset <= 2*Q*G
            def check_end(p,i):
                ordinary(p-crop)
                assert p < coord[-1][i]-5*r
            if lengths[0]==(S,S):
                found = next(((j,i) for j,v in enumerate(lengths)
                              for i in (0,1) if v[i]==L),None)
                if found:
                    j,i = found
                    star = near(j,i)
                else:
                    i = project
                    star = coord[4][i]+200*r
                check_end(star,i)
                a1 = star-crop
                a2 = coord[1][i]+err-crop
                b2 = coord[1][1-i]-err-crop
                # Two ordinary choices or a mixed choice using anchor 1.
                ordinary(a2)
                ordinary(b2)
                assert a1-a2>=R-4*r
                assert min(a1,a2+b2,a1-a2+b2)>6*r
                counts[0] += 1
                continue
            assert lengths[0][0]==L
            check_end(near(0,0),0)
            y = next((j for j,v in enumerate(lengths) if v[1]==L),None)
            x = next((j for j,v in enumerate(lengths) if j and v[0]==L),None)
            if y is not None or (x is None and project==1):
                star = near(y,1) if y is not None else coord[4][1]+200*r
                check_end(star,1)
                counts[1] += 1
                continue
            assert lengths[0][1]==S
            singleton = coord[1][0]+err
            back = coord[1][0]-10*R
            fwd = near(x,0) if x is not None else coord[4][0]+200*r
            ordinary(singleton-back)
            ordinary(fwd-singleton)
            assert near(0,0)<back<singleton<fwd<coord[-1][0]
            check_end(coord[1][1]-err,1)
            counts[2] += 1
    return counts


def singleton_lifts():
    rng = Random(51619)
    fresh = 0
    ordin = 0
    # Five singleton hubs 0...4. At hub 1 split the former segment
    # from 0 to 2. The offer at the far end of segment 3 goes to 1.
    initial = [0,1,1,2,2,3,3,4]
    for trial in range(180):
        dest = [rng.choice([i for i in range(5) if i!=x]) for x in initial]
        dest[-1] = 1
        ways = 0
        for bits in product((False,True),repeat=8):
            assigned = [b if t else a for a,b,t in zip(initial,dest,bits)]
            if sorted(assigned)!=initial:
                continue
            left = set(range(4))
            path = [0]
            at = 0
            while left:
                choices = [j for j,v in enumerate(assigned) if j//2 in left and v==at]
                if len(choices)!=1:
                    break
                j, = choices
                u = j//2
                left.remove(u)
                lo,hi = 50*u,50*(u+1)
                seg = list(range(lo+8,hi-7))
                if bits[2*u]:
                    seg = [assigned[2*u]*50,("L",u)]+seg
                else:
                    seg = list(range(lo,lo+8))+seg
                if bits[2*u+1]:
                    seg += [("R",u),assigned[2*u+1]*50]
                else:
                    seg += list(range(hi-7,hi+1))
                if j%2:
                    seg.reverse()
                assert seg[0]==path[-1]
                path += seg[1:]
                at = assigned[j^1]
            if left:
                continue
            assert path[-1]==200 and len(set(path))==len(path)
            assert len(path)-1 == 200-6*sum(bits)
            ways += 1
            fresh += int(bits[-1])
            ordin += int(any(bits))
        assert ways>=2 and ways%2==0
    assert fresh>0
    return fresh,ordin


if __name__=="__main__":
    print("Long-step donor tests",grid())
    print("End layouts: mixed, ordinary, split",placement())
    print("Physical lifts to extra singleton and all strict shortenings",singleton_lifts())
