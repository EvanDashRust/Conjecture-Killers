"""Local controls for sparse_label_arms. Run python -B check_sparse_label_arms.py."""

from itertools import permutations, product


def directed_cycle(order):
    return set(zip(order, order[1:]+order[:1]))


def reversal_failures(edges,rev):
    return len(edges-rev)


def check_permutations():
    for k in range(3,7):
        a = directed_cycle(tuple(range(k)))
        choices = [directed_cycle((0,)+p) for p in permutations(range(1,k))]
        rev = [{(j,i) for i,j in p} for p in choices]
        count, margin = 0, 3*k
        for b,b_rev in zip(choices,rev):
            for c,c_rev in zip(choices,rev):
                n = sum((reversal_failures(a,b_rev),
                         reversal_failures(b,c_rev),
                         reversal_failures(a,c_rev)))
                margin=min(margin,n-k)
                assert n >= k
                count+=1
        print("roles",k,"cyclic pairs",count,"minimum surplus",margin)


def check_packet():
    tests = 0
    for p in (1,2,4,8,16):
        for a,b,c,d in product(range(1,10), repeat=4):
            costs = [a+b,2*p+c+b,2*p+d+a,2*p+c+d]
            first = costs[1]+costs[2]+costs[0]
            second = costs[0]+costs[0]+costs[3]
            assert first-second==2*p
            for multiple in range(1,6):
                q=multiple*p
                assert all((D-2*q)%(2*p)==0 for D in (2*p,4*p,8*p,16*p))
            tests+=1
    print("three-switch packets",tests)


def check_bin_surplus():
    tests = 0
    for h in range(1,31):
        for k in (1,2,3,8,50):
            for den in (1,2,3,4,8,16,32,64,127):
                epsden = 16*den
                for D in (16*den*h,32*den*h+1,10**7):
                    assert 2*k*(D-h)*epsden - k*den*(D+2*h*epsden) >= k*D*epsden
                    tests+=1
    print("full slot margin bounds", tests)


if __name__=="__main__":
    check_permutations()
    check_packet()
    check_bin_surplus()
