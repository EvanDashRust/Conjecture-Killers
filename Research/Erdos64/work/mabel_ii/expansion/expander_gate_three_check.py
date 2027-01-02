"""Decision table for the three initial paths and eligible attachments."""
from itertools import product,combinations


def cases():
    tests=spares=reroutes=0
    arm = [0,0,1,1,2,2]
    opts=list(combinations(range(6),2))
    for gate in product([0,1],repeat=3):
        if not any(gate):
            continue
        valid=[{0,2},{1,2}]
        valid=[pair for pair in valid if any(gate[i] for i in pair)]
        assert valid
        locked={i for i in range(3) if gate[i] and all(i in pair for pair in valid)}
        assert len(locked)<=1
        for A,B in product(opts,repeat=2):
            hits={arm[i] for i in A+B}
            if any(not gate[i] for i in hits):
                continue  # better first-gate count
            tests+=1
            if any(not i in pair for i in hits for pair in valid):
                spares+=1
            else:
                assert hits==locked
                assert any(a!=b for a,b in product(A,B))
                reroutes+=1
    assert spares and reroutes
    return tests,spares,reroutes


if __name__=="__main__":
    print("eligible cases, spare paths, suffix reroutes",*cases())
