"""Search for a full leaf/hub run evading all dyadics with exactly two spokes."""

import argparse
import json


def seek(n, budget):
    powers = {1 << j for j in range(2, (2*n).bit_length())}
    allowed = []
    for distance in range(n):
        allowed.append({s for s in range(1, n)
                        if distance + s + 2 not in powers
                        and distance + n - s + 2 not in powers})
    full = (1 << n) - 1
    domains = [full] * n
    domains[0] = 1
    masks = [[sum(1 << ((x+s) % n) for s in a) for x in range(n)] for a in allowed]
    nodes = 0
    def search(domains, assigned):
        nonlocal nodes
        nodes += 1
        if nodes > budget:
            raise TimeoutError
        remaining = [i for i in range(n) if i not in assigned]
        if not remaining:
            return [assigned[i] for i in range(n)]
        i = min(remaining, key=lambda j: domains[j].bit_count())
        values = domains[i]
        while values:
            low = values & -values
            values -= low
            x = low.bit_length()-1
            if i == 1 and x > n//2:
                continue
            ds = domains.copy()
            for j in remaining:
                if j != i:
                    ds[j] &= masks[abs(j-i)][x]
                    if not ds[j]:
                        break
            else:
                answer = search(ds, assigned | {i:x})
                if answer is not None:
                    return answer
        return None
    try:
        witness = search(domains, {})
    except TimeoutError:
        return dict(n=n, status="node cap", nodes=nodes)
    if witness is None:
        return dict(n=n, status="exhausted", nodes=nodes)
    return dict(n=n, status="witness", nodes=nodes, permutation=witness)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cap", type=int, default=100000)
    parser.add_argument("orders", nargs="+", type=int)
    args = parser.parse_args()
    for n in args.orders:
        print(json.dumps(seek(n, args.cap)), flush=True)
