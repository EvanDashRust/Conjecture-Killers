"""Finite checks of loss-aware prefixes and explicit obstructions."""
from collections import Counter
import json
from pathlib import Path

from bank import check
from check_fold import geometries, dist
from fold import Test, cycle, graph, edges


def main():
    data = json.loads(Path(__file__).with_name("positive_bank.json").read_text())
    result = check(data)
    g = graph(data["vertices"], data["receiver"])
    t = Test(g[:10], 7)
    assert not t.solve()
    assert len(t.minimal_core(7)) == 3
    assert result["T"] == result["B"] == 3 and result["E"] == 0
    print("physical fixture", json.dumps(result, sort_keys=True))
    # Any of the finite dyadic-free geodesic arrays can be closed along
    # a sufficiently remote fresh path.
    totals = Counter()
    for n in range(3, 7):
        for host in geometries(n):
            m = len(host)
            # Width one. Use a private triangle at the first exterior link.
            # Lower price 12. All cross lengths lie between 17 and 24.
            path = [0, *range(m, m+11), 5]
            ext = [path, [0, m+11] + path[1:]]
            info = check(dict(vertices=m+12, Q=list(range(6)), bank=ext, receiver=edges(host)))
            totals["bank_tests"] += 1
            totals.update(info["counts"])
    print("width-one controls", json.dumps(totals, sort_keys=True))
    # Force an actual loss outside the replaced interval. Ear 1-to-4
    # visits the tip of 0-to-1.
    # Search priced tails to avoid any accidental C4 or C8.
    found = 0
    for end in range(3, 7):
        for tlen in range(end, 13):
            # The tip is 7. The ear starts at 1, takes this tip and ends at end.
            ear = [1, *range(7, 7+tlen-1), end]
            r = [(i,i+1) for i in range(6)] + [(0,7)] + list(zip(ear,ear[1:]))
            m = 7+tlen-1
            g = graph(m, r)
            if cycle(g) or dist(g, 0, 6) != 6:
                continue
            data = dict(vertices=m+24, Q=list(range(7)),
                        bank=[[0,*range(m,m+11),6], [0,*range(m+11,m+23),6]], receiver=r)
            h = graph(m+24, r + [e for p in data["bank"] for e in zip(p,p[1:])])
            if cycle(h):
                continue
            info = check(data)
            assert info["T"] == 1
            if tlen-(end-1) <= 3:
                found += 1
    assert found
    print("absorbable external-tip visits", found)
    # Negative control: a new attainable 16 through a priced ear.
    bad = {"vertices": 16, "Q": list(range(7)),
           "receiver": [(i,i+1) for i in range(6)]+[(0,7),(7,1)],
           "bank":[[0,*range(8,16),6]]}
    assert check(bad, False)["violations"]
    try:
        check(bad)
    except AssertionError:
        print("negative 16-cycle control rejected")
    else:
        raise AssertionError


if __name__ == "__main__":
    main()
