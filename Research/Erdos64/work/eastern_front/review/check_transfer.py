"""Check two local ingredients of parity/Clean.md and parity/Transfer.md."""
from itertools import combinations

low = {
    "DAAD": [1], "AAVVA": [1], "VAAVV": [1], "AAXVD": [1],
    "AVXAD": [1], "DAXVV": [1], "DVXAV": [1], "VAAVVAAV": [1, 6],
}
rest = ["AAVVAXVD", "DAXVVAAV", "AAAAAVVAXVD", "DAAAVVAAVVXXVVAAD"]


def triples(n, avoid):
    result = []
    for i in range(1, n-1):
        if result and i < result[-1]+3:
            continue
        if {i, i+2}.isdisjoint(avoid):
            result.append(i)
    return result


def words():
    for word, starts in low.items():
        n = len(word)
        positions = [i+j for i in starts for j in range(3)]
        assert len(set(positions)) == len(positions) == 3*(n//3)
        assert min(positions) >= 1 and max(positions) <= n
        hits = sum(word[i+j-1] == "V" and 1 < i+j < n
                   for i in starts for j in (0, 2))
        assert hits == (word == "AAVVA")
    total = 0
    for word in list(low)+rest:
        assert word.count("X") <= 2
        for i, c in enumerate(word, 1):
            if c == "X":
                assert len(word) % 3 == 2
                assert len(triples(len(word), {i})) == len(word)//3
                total += 1
    for word in rest[:3]:
        S = word if word[0] == "D" else word[::-1]
        assert S[2] == "X" and S.count("X") == 1
        assert len(S) == 8 or (len(S) == 11 and S[-3:] == "AAA")
    print("low paths", len(low), "target requests", total, "promotions", len(rest)-1)


def holes():
    # The text proves this without a cutoff. The test checks indexing.
    tests = protected = 0
    for k in range(1, 34):
        for i, j in combinations(range(1, 3*k+1), 2):
            tests += 1
            if len(triples(3*k, {i, j})) <= k-2:
                assert i % 3 == 0 and j == i+1
        for i, j in combinations(range(1, 3*k+3), 2):
            if j > i+1:
                protected += 1
                assert len(triples(3*k+2, {i, j})) == k
    print("divisible by three, hole pairs", tests)
    print("remainder two, nonadjacent protected pairs", protected)


if __name__ == "__main__":
    words()
    holes()
