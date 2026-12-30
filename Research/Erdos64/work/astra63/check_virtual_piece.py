"""Small arithmetic controls for the virtual terminal test and shared wings."""
from itertools import product


def score_bound():
    charts = 0
    for n in range(1, 450):
        for r in range(0, n//5+1):
            for stopped in range(5*r, n+1):
                if not r and stopped or not n:
                    continue
                k = min(n-stopped,r+1)
                # Scores doubled throughout. At one stopped piece of
                # length six or seven and two singleton flanks count the end gain.
                score = max(6*r+2*stopped, 3*stopped-r)
                if r == 1:
                    score += score % 2
                extra = 2 if (n,r,stopped,k) in ((8,1,6,2),(9,1,7,2)) else 0
                score += 3*(n-stopped-k) + extra
                assert score >= 2*n-2, (n,r,stopped,k)
                assert n < 8 or score > 2*n+2, (n,r,stopped,k)
                assert n < 16 or score > 2*n+4, (n,r,stopped,k)
                # The separate per-piece bound of 5(l+1)/4.
                if r == 1:
                    assert 2*score >= 5*(n-1)
                charts += 1
    print("stopped-piece placement bounds",charts)


def overlap():
    cases = 0
    for q in (16,32,64,128,256,512):
        powers = [1<<i for i in range(2,q.bit_length()-2)]
        for a,b in product(powers,repeat=2):
            for i in range(2,a):
                for j in range(2,b):
                    # The only possible double loss between these two
                    # sites uses a cycle of length twice q-a-b.
                    length = 2*(q-a-b)
                    assert length >= q
                    left = {a, q-a}
                    for d in range(i+j, length, q):
                        right = {(d+b)%length, (d-b+q)%length}
                        assert len(left|right) >= 3
                        cases += 1
                    assert (2*j)%q != 0
    print("shared-forward-site modular crossing checks",cases)


if __name__ == "__main__":
    assert __debug__
    score_bound()
    overlap()
