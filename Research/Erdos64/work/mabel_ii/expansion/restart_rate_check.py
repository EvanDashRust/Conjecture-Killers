"""Exact controls for the depth-dependent restart and uniform exponent ladder."""
from fractions import Fraction as F
from random import Random


def ladder():
    steps = 0
    for m in range(4, 257):
        theta = 1-F(1,4*m)
        gamma, beta, omega = F(3,8*m), F(3,16*m), F(5,32*m)
        b = F(11,12)
        h = 2000*m*m
        assert omega-(gamma+theta-1) == gamma-beta-omega == F(1,32*m)
        nu = beta-omega/b
        assert nu > F(1,64*m)
        assert beta+(h-1)*nu/2 > 2*m+2
        alpha = 1-F(1,2*m)
        a = 2-alpha
        ell = (32*m-1).bit_length()
        assert theta*(1-F(1,1<<ell)) >= alpha+F(1,8*m)
        assert (1+F(1,m))/a == 1+F(1,2*m+1)
        assert (1+F(2,m))*(1-F(1,100*m)) > 1+F(3,2*m)
        assert 1+F(5,4*m) > 1+F(1,m)
        w = (1-F(1,100*m))/a
        for j in range(4*m-2):
            q = F(1,2)+F(j,4)
            assert (1+w*q)-q >= F(49,100)
            steps += 1
        assert q+F(1,4) == m
    print('parameters 4..256; quarter steps', steps)

def audit(seq, extra, rng):
    h = len(seq)
    J = 10**7*(h+1)
    S = 10**10*h*J**(4*h)
    lengths, disps, bases = [], [], []
    for exponent in seq:
        if exponent is None:
            lengths.append(rng.randrange(S//8,S))
            disps.append(0)
            bases.append(0)
            continue
        M = S * J**(4*exponent) * rng.randrange(20,30)//20
        bases.append(M)
        lengths.append(rng.randrange(M,2*M))
        H = M//200
        for k in range(h+1):
            if all(max(d,H) >= J*min(d,H) for d in disps):
                break
            H //= J**4
        else:
            raise AssertionError('no displacement')
        assert H >= M//(400*J**(4*h)) >= 1000*h
        disps.append(H)
    U = S*extra
    seen = set()
    counts = []
    num = den = 1
    for i in reversed(range(h)):
        H, M, cost = disps[i], bases[i], lengths[i]
        B = max(H,U)
        num *= U+cost
        den *= B
        assert num <= den*(10**4*J**20)**(2*h)
        if cost > B:
            assert H
            w, unit = 0, 200
            while M > 2*J*B*unit:
                if 2*J*M < cost*unit:
                    true = M//unit
                    assert true > H
                    hits = [a for a in range(i)
                            if max(disps[a],true)<J*min(disps[a],true)]
                    assert hits and not seen.intersection(hits)
                    assert all(B < disps[a] < cost for a in hits)
                    seen.update(hits)
                    w += 1
                unit *= J**4
            counts.append(w)
            assert cost <= B*10**4*J**(8+4*w)
        U += cost
    assert sum(counts) <= h
    return sum(counts), max(counts,default=0)


def runs():
    rng = Random(63719)
    cases = []
    for h in [4,8,12,16,24,32]:
        seqs = [[h]*h,list(reversed(range(h))),list(range(h))]
        for _ in range(18):
            seqs.append(rng.choices([None]+list(range(h//2)),k=h))
        for seq in seqs:
            for extra in (1,77):
                cases.append(audit(seq,extra,rng))
    print('schedules',len(cases),'occupied scales',sum(x for x,_ in cases),
          'maximum charged to one step',max(y for _,y in cases))
    assert max(y for _,y in cases)>=20


def sliding():
    cases = kept = 0
    for h in (1,2,3,4,7,17):
        colors = 200*(h+1)+1
        size = 5*colors+57
        for step in (1,3,7,14,19,31,37):
            eligible = [x for x in range(size) if x%step==0 or x%7==6]
            classes = [[] for _ in range(colors)]
            for x in eligible:
                classes[x%colors].append(20*x)
            best = max(classes,key=len)
            assert len(best)*colors >= len(eligible)
            assert all(y-x>=colors for x,y in zip(best,best[1:]))
            kept += len(best)
            cases += 1
    print('sliding lists',cases,'simultaneous buffers',kept)


if __name__ == '__main__':
    ladder()
    runs()
    sliding()
