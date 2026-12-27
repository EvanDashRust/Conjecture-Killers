"""Check the two finite-word endpoint statements in EndpointDeficit.md.

The dynamic program keeps the maximum number of disjoint triples using
a prefix, extending by a final allowed triple or by no final triple.
Removing a subinterval from either end recomputes the optimum exactly.
"""
def maxima(n):
    tables = [[0]]
    for i in range(1, n + 1):
        opt = []
        for mask in range(1 << i):
            best = tables[i - 1][mask >> 1]
            if i >= 3 and mask & 5 == 5:
                best = max(best, 1 + tables[i - 3][mask >> 3])
            opt.append(best)
        tables.append(opt)
    return tables


def check(n):
    opt = maxima(n)
    tested, offers, loss_cases = 0, [0, 0, 0], [0, 0, 0]
    for i in range(1, n + 1):
        left = 1 << (i - 1)
        for mask, m in enumerate(opt[i]):
            z = i - mask.bit_count()
            beta = 3*m + 2 - i + 2*z
            if beta < 0:
                raise ValueError(i, mask, "piece bound failed")
            tested += 1
            if i % 3 == 0:
                b = max(0, 2 - beta)
                cap = 0
                if mask & 1 and opt[i - 1][mask >> 1] == m:
                    cap = 1
                if mask & left and opt[i - 1][mask ^ left] == m:
                    cap = 1
                if mask & left and mask & 1 and opt[i - 2][(mask ^ left) >> 1] == m:
                    cap = 2
                if b > cap:
                    raise ValueError(i, mask, "free end bound failed")
                offers[b] += 1
            else:
                def check_loss(trim, missing):
                    lost = m - trim + missing
                    if beta < lost:
                        raise ValueError(i, mask, "endpoint loss bound failed")
                    loss_cases[lost] += 1

                check_loss(opt[i - 1][mask >> 1], int(mask & 1 == 0))
                check_loss(opt[i - 1][mask & (left-1)], int(mask & left == 0))
                if i % 3 == 2:
                    check_loss(opt[i - 2][(mask & (left-1)) >> 1],
                               int(mask & 1 == 0) + int(mask & left == 0))
    print(f"orders 1 to {n}, {tested} words")
    print("remainder zero, offers required 0/1/2", *offers)
    print("positive remainders, endpoint loss 0/1/2", *loss_cases)


if __name__ == "__main__":
    check(18)
