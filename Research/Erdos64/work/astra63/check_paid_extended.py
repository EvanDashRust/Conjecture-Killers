"""Check arithmetic on recorded DFS rows, without claiming a second tree traversal."""
from pathlib import Path

base=Path(__file__).parent


def check(name, ceiling):
    rows={}
    for s in (base/name).read_text(encoding="utf-8-sig").splitlines():
        if not s.strip():
            continue
        words=s.split()
        assert len(words)==12 and words[-1]=="CLOSED"
        c,visits,stops,chords,tripods,paid,frozen,n,d,priced,literal=map(int,words[:-1])
        assert 3<=c<=ceiling and (c & (c-1)) and c not in rows
        assert visits==1+chords+tripods+paid+frozen
        assert 0<=stops<=visits and c<=n<=128 and 0<=d<256
        assert min(chords,tripods,paid,frozen,priced,literal)>=0
        assert c<=12 or literal==0
        rows[c]=(visits,priced,literal)
    return rows


def validate(R, ceiling):
    assert set(R)=={i for i in range(3,ceiling+1) if i & (i-1)}
    print("ceiling", ceiling, "rows", len(R), "calls", sum(x[0] for x in R.values()),
          "price rows", sum(x[1] for x in R.values()), "literal checks", sum(x[2] for x in R.values()))


initial=check("paid_side_search.txt",31)
extra=check("paid_extended.txt",38)
assert not initial.keys() & extra.keys()
validate(initial,31)
validate(initial|extra,38)
validate(check("two_defect_circumference.txt",29),29)
