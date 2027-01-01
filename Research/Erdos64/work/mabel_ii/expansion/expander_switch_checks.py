"""Controls of the staircase progression and the changed exponent guards.

The first stage uses a supplied progression as in linear_switches.md.
All later selected binary switches are integrated literally as subset sums.
Run python -B expander_switch_checks.py. No graph enumeration is required.
"""
from fractions import Fraction as Q
from math import gcd
from random import Random


def stage_test():
    rng = Random(734121)
    runs = 0
    total = 0
    full_gains = 0
    for D in range(1, 13):
        for h in range(1,D+1):
            for H in range(1,h+1):
                if h%H:
                    continue
                for exp in range(3):
                    R = D*(1 << exp)
                    # Choose one scale at a time without using future menus.
                    # Each accepted group represents all-or-none selection.
                    steps = 100*D
                    B = D
                    while B <= R:
                        samples = [H*rng.randint((B+3*H-1)//(3*H),10*B//H)
                                   for _ in range(400*h)]
                        assert all(B<=3*x and x<=10*B for x in samples)
                        total += len(samples)
                        old = steps
                        while len(samples)>=h:
                            first = {0:0}
                            residue = 0
                            for j in range(1,h+1):
                                residue = (residue+samples[j-1])%h
                                if residue in first:
                                    i=first[residue]
                                    break
                                first[residue]=j
                            group=sum(samples[i:j])
                            assert group%h==0 and group//h <= steps
                            steps += group//h
                            del samples[i:j]
                        assert steps>=old+100*B
                        B*=2
                    assert h*steps>=100*R*h
                    # Adversarial late residue generator subject to the full gcd.
                    reach = {0}
                    used=[]
                    while len(reach)<h//H:
                        offers=[rng.randrange(H,10*R+1,H) for _ in range(4)]
                        offers += [H,2*H]
                        assert gcd(*offers)==H
                        x=max(x for x in offers if any((a+x)%h not in reach for a in reach))
                        reach |= {(a+x)%h for a in reach}
                        used.append(x)
                    assert len(used)<h
                    # Literal weighted subset sums above a shortened valid baseline.
                    bits = ((1<<(h*(100*R+1)))-1)//((1<<h)-1)
                    for x in used:
                        bits |= bits<<x
                    target = ((1<<(H*(4*R//H+1)))-1)//((1<<H)-1)
                    assert ((bits>>(10*R*h)) & target) == target
                    full_gains+=len(used)
                    runs+=1
    print("Progression tests",runs,"medium offers",total,"residue offers",full_gains)


def powers():
    # Check the strict margins in moment_apex and moment_deletion.
    for i in range(1,501):
        tau=Q(1,10*i)
        t=1+tau
        eps=tau**2/100000
        eta=eps/20
        xi=10*eps
        rho=tau**2/100
        beta=Q(1,2)+eps
        a=Q(1,2)-2*eps
        assert a*(1-tau/8)*t>beta
        assert a*(1+xi)>beta
        assert a*(1+eps)<1-beta
        assert a*(2+xi)<1+tau
        assert (1+rho)/t <= 1-tau/2
        assert (1+rho)*(1+2*tau)/t**2 <= 1-tau**2/2 <= 1-eta/2
        assert 1+rho < (2+tau)/2
        assert xi<rho
        assert (2+xi)/t < 2
        zeta=eps/2
        assert (1-beta+zeta)/(1-beta)>1+zeta
        assert 1-beta+zeta < Q(1,2)
    print("Apex and short-rank guards",500)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    stage_test()
    powers()
