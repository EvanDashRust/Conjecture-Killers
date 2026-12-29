"""Finite corroboration of unit_path_saving and dense_rung_traversal."""
from itertools import permutations
from random import Random
rng = Random(64190)


def exponents():
    # Thousandths of the exponent of b. Log powers are absorbed only on
    # strict comparisons.
    D,U,W,tau,N,K,sample,t = 998,1001,10,990,1020,100,-250,710
    E,cells = 997,3
    assert cells+tau < E < 2*999-1000
    assert tau-2*W > 968 and 968+sample > t
    assert cells+sample+U < E
    assert cells + 2*W - (968+sample) + U < E
    assert U-2*t < 0 and K < tau-2*W
    assert D-tau < W and W+U < N
    turns = 2*W + W + N-tau
    assert turns == 60 and turns+W < 80
    assert U+80 < D+K
    ratio = E-K-U - (cells+sample) - 4*W
    assert ratio > W
    print("residue selection margin in exponent thousandths", ratio-W)


def processes():
    done = moves = extra = 0
    for _ in range(120):
        N = 120
        steps = {}
        history = []
        for it in range(5000):
            d = rng.randrange(1,6)
            w = 2*d
            y = sorted({1+d*t for t in range(rng.randrange(3,8))})
            r = rng.randrange(2*y[-1]+2,96)
            s, values, base = steps.get(w,(1,1,0))
            shifts = [r-2*a for a in y]
            limit = (1 << (w*N))-1
            def gain(h):
                return ((s<<h)&limit&~s).bit_count() + ((s>>h)&~s).bit_count()
            gap = max(shifts,key=gain)
            low = (r-gap)//2
            sign = ((s<<gap)&limit&~s).bit_count() >= ((s>>gap)&~s).bit_count()
            if sign:
                s |= (s<<gap)&limit
                base += low
            else:
                s |= s>>gap
                base += r-low
            values = (values<<low)|(values<<(r-low))
            steps[w] = s,values,base
            assert (s<<base)&~values == 0
            history.append((w,low,r-low))
            block = limit//((1<<w)-1)
            choices = [x for x in range(w) if (s>>x)&block==block]
            moves += 1
            if choices:
                done += 1
                others = [(a,b) for v,a,b in history if v!=w]
                lo = base+choices[0]+sum(a for a,b in others)
                hi = lo+w*(N-1)
                allcosts = values
                for a,b in others:
                    allcosts = (allcosts<<a) | (allcosts<<b)
                while len(others)>=w:
                    seen = {0:0}
                    residue = 0
                    for j,(a,b) in enumerate(others[:w],1):
                        residue = (residue+b-a)%w
                        if residue in seen:
                            break
                        seen[residue] = j
                    else:
                        raise AssertionError
                    i = seen[residue]
                    hi += sum(b-a for a,b in others[i:j])
                    del others[i:j]
                    extra += 1
                assert all((allcosts>>k)&1 for k in range(lo,hi+1,w))
                break
    assert done==120
    print("parallel progression selection, turns, off-process packets", done,moves,extra)


def windows():
    cases = 0
    for w in range(2,220,2):
        evenpart = w&-w
        oddpart = w//evenpart
        for _ in range(75):
            rho = rng.randrange(w)
            ext = next(j for j in range(oddpart) if (rho+2*j-1)%oddpart==0)
            a = (rho+2*ext)%w
            K = rng.randrange(21,100)
            D = rng.randrange(9,301)
            k1 = 2*rng.randrange(w,100*w)
            k2 = k1+2*(w-1)
            start = (K*D*k2+7)//8
            dyadic = 1 << (start-1).bit_length()
            assert K*D*k1 >= 2*dyadic
            k = next(k for k in range(k1,k2+1,2) if (dyadic-k)%w==0)
            assert (dyadic-a*k)%w==0 and K*D*k <= 8*dyadic <= 4*K*D*k
            cases += 1
    print("common windows and corrected tail residues", cases)


def traversal():
    count = used = 0
    for n in range(4,9):
        for perm in permutations(range(n)):
            b = 3 if n>=6 else 4
            bins = {}
            for i,j in enumerate(perm):
                bins.setdefault((i//b,j//b),[]).append(i)
            taken_p = set()
            taken_q = set()
            segments = []
            for (i,j), edges in bins.items():
                if len(edges)<2 or i in taken_p or j in taken_q:
                    continue
                taken_p.add(i)
                taken_q.add(j)
                segments.append((edges[0],edges[-1]))
            out = []
            pos = 0
            for i,j in sorted(segments):
                out += list(range(pos,i+1))
                m,l = perm[i],perm[j]
                step = 1 if m<l else -1
                out += [n+v for v in range(m,l+step,step)]
                pos = j
            out += list(range(pos,n))
            assert out[0]==0 and out[-1]==n-1 and len(out)==len(set(out))
            k = 0
            for a,c in zip(out,out[1:]):
                if (a<n)!=(c<n):
                    assert perm[min(a,c)]==max(a,c)-n
                    k += 1
                else:
                    assert abs(a-c)==1
            assert k==2*len(segments)
            used+=k
            count+=1
    print("connector permutations and actual traversals of rungs",count,used)


if __name__ == "__main__":
    exponents()
    processes()
    windows()
    traversal()
