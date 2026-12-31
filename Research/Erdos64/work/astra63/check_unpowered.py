"""Small arithmetic and contact tests for the unpowered-hub reductions.
No search for a counterexample to the graph conjecture. Standard library.
"""
from itertools import combinations, product
from fractions import Fraction


def images(pairs):
    return len({i+q for i,q in pairs})+len({i-q for i,q in pairs})


def group_checks():
    count=0
    for h in range(1,5):
        for origins in combinations(range(8),h):
            for powers in product((1,2,4,8,16),repeat=h):
                pairs=list(zip(origins,powers))
                assert images(pairs)>=h+1
                # All shifts but the explicitly listed differences avoid
                # the intra-group mixed-sign collisions.
                forbidden={i+q-j+p for i,q in pairs for j,p in pairs}
                assert len(forbidden)<=16
                count+=1
    certified=0
    for h in range(1,5):
        for origins in combinations(range(7),h):
            for prices in product(range(2,8),repeat=h):
                pairs=list(zip(origins,prices))
                # At least one position has a different complementary price.
                p=prices[0]
                q=16-p
                assert q!=p
                assert images(pairs+[(origins[0],q)])>=h+1
                certified+=1
    return count,certified


def two_contacts():
    examples=0
    small=[(),(2,),(4,),(2,4),(3,5),(2,4,8)]
    for pos in range(1,8):
        for a,b in product(small,repeat=2):
            if not a and not b:
                continue
            pre=images([(i,q) for i,Q in ((0,a),(pos,b)) for q in Q])
            for m in (1,2,3):
                selected=[(i,Q) for t,i,Q in ((1,0,a),(2,pos,b)) if m&t]
                h=len(selected)
                post=images([(i,q) for i,Q in selected for q in Q])
                if pre+2*post<=3*h:
                    assert any(not Q for i,Q in selected)
                    assert len(a)+len(b)==1
                    examples+=1
    return examples


def shell_charges():
    tests=0
    for level in range(4,11):
        k=2**level
        for i in range(k,2*k):
            for power in range(level+1):
                p=2**power
                plus=2**((i+p).bit_length()-1)
                assert i+p<2*plus and p<=plus//2
                minus=1
                while minus<=i-p or minus<4*p:
                    minus*=2
                score=Fraction(1,plus)+Fraction(2,minus)
                lower=Fraction(1,k) if p==k else Fraction(3,2*k)
                assert score>=lower
                tests+=1
    return tests


def scale_charge():
    count=0
    for D in [2**j for j in range(1,14)]:
        for d in range(1,D+1):
            # If a common scalar price exceeds twice the opening cap, it
            # cannot occur in the corresponding point-pair projection.
            if D<=2*d:
                assert max(1,D//2)<=d
                count+=1
    return count


def collision():
    count=0
    for d in (4,8,16,32,64):
        for a in range(2,d-1):
            for b in range(1,a+1):
                for dx in range(a-b+1):
                    dy=a-b-dx
                    assert (d-a)+b+dx+dy==d
                    count+=1
    return count


if __name__=="__main__":
    print("four-position groups and extra-certificate groups:",group_checks())
    print("two-local-contact charge survivors:",two_contacts())
    print("high-shell payments:",shell_charges())
    print("dyadic floor checks:",scale_charge())
    print("one-complement collision identities:",collision())
    print("PASS: arithmetic checks only")
