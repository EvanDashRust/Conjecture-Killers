"""Test four-contact cycle price assignments by all six arc choices."""
from itertools import combinations, product


def solve(n, v):
    prices = []
    for a,b in combinations(v,2):
        prices.append({b-a,n-(b-a)})
    sols = set()
    for p,q,r,s,t,u in product(*prices):
        if p+u == q+t == r+s:
            x0 = p+q-s
            x = (x0,2*p-x0,2*q-x0,2*r-x0)
            assert [a+b for a,b in combinations(x,2)] == [2*a for a in (p,q,r,s,t,u)]
            sols.add(x)
    return sols


def predict(n, v):
    if n % 2:
        return set()
    answer = set()
    for a in v:
        d = [(b-a)%n for b in v]
        if n//2 in d and any(0 < x < n//2 for x in d) and any(x > n//2 for x in d):
            answer.add(tuple(2*min(x,n-x) for x in d))
    return answer


def main():
    tests = count = valid = 0
    for n in range(4, 36):
        for tri in combinations(range(1,n),3):
            points = (0,) + tri
            a,b = solve(n, points),predict(n, points)
            assert a == b, (n,points,a,b)
            tests += 1
            count += len(a)
            valid += bool(a)
    print("rooted four-contact sets",tests)
    print("admitting assignments",valid)
    print("distinct assignments",count)


if __name__ == "__main__":
    main()
