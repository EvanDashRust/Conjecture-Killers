"""Independent exact matching, signed boundary, and one-/two-stub verification."""
from collections import Counter
from pathlib import Path
import json

from verify_heawood_weights import graph_data, fixed0, permute
from verify_heawood_matching import make_patch, conflict_graph, maximum


def signed_optimum(n,edges,need_cross,matching):
    # For flip set S the gain is sum_v ([marked]-missing_cross)*[v in S]
    # minus each crossing edge cut and twice each mate wholly in S.
    coeff = [(v>=12)-need_cross[v] for v in range(n)]
    factors = [(1<<v,{0:0,1<<v:weight}) for v,weight in enumerate(coeff)]
    for edge_list,cross in [(edges,True),(matching,False)]:
        for a,b in edge_list:
            x,y = 1<<a,1<<b
            table = {0:0,x:-int(cross),y:-int(cross),x|y:0 if cross else -2}
            factors.append((x|y,table))
    choices = []
    # Exact max-sum variable elimination. Store maximizing assignments to
    # reconstruct a literal maximizing subset from the final constant.
    remaining = set(range(n))
    while remaining:
        scopes = {v:0 for v in remaining}
        for mask,_ in factors:
            rest = mask
            while rest:
                bit = rest & -rest
                scopes[bit.bit_length()-1] |= mask
                rest ^= bit
        v = min(remaining,key=lambda w:(scopes[w].bit_count(),w))
        remaining.remove(v)
        bit = 1<<v
        boundary = scopes[v]^bit
        affected = [(mask,table) for mask,table in factors if mask&bit]
        factors = [(mask,table) for mask,table in factors if not mask&bit]
        maximums = {}
        flips = set()
        state = boundary
        while True:
            off = sum(table[mask&state] for mask,table in affected)
            on = sum(table[mask&(state|bit)] for mask,table in affected)
            maximums[state] = max(off,on)
            if on > off:
                flips.add(state)
            if not state:
                break
            state = (state-1)&boundary
        factors.append((boundary,maximums))
        choices.append((bit,boundary,flips))
    score = sum(table[0] for _,table in factors)
    picked = 0
    for bit,boundary,flips in reversed(choices):
        if (picked & boundary) in flips:
            picked |= bit
    # Recheck using literal prescribed signs and original internal edges.
    internal = sum(((picked>>a)^(picked>>b))&1 for a,b in matching)
    internal -= sum(((picked>>a)^(picked>>b))&1 for a,b in edges)
    used = {v for pair in matching for v in pair}
    dangling = sum(int(v>=12 and v not in used)-need_cross[v]
                   for v in range(n) if picked>>v&1)
    assert internal+dangling==score and score>=0
    return score,picked


def check(kernel,color,heavy,fringe=()):
    physical,edges = make_patch(12,kernel,color,heavy)
    for branch,stublength in fringe:
        tip = branch
        for _ in range(stublength-1):
            w = len(physical)
            physical.append(1-physical[tip])
            edges.append((tip,w))
            tip = w
    degrees = Counter(v for e in edges for v in e)
    ports = [(3 if v<12 else 2)-degrees[v] for v in range(len(physical))]
    assert min(ports)>=0 and sum(ports)==6
    pairs,forbidden,at = conflict_graph(12,physical,edges)
    need = (len(physical)-12-sum(ports)+1)//2
    cap = maximum(pairs,forbidden,at)
    rejects = Counter()
    tested = 0
    def visit(options,chosen):
        nonlocal tested
        if len(chosen)>=need:
            matching = tuple(pairs[i] for i in chosen)
            # Reuse literal violating flip subsets from previous selections if
            # they are also witnesses against the new internal mate set.
            deficits = [(v>=12)-ports[v] for v in range(len(physical))]
            for cut,base in rejects:
                internal = sum(1 for a,b in matching if cut>>a&1 and cut>>b&1)
                if base-2*internal > 0:
                    rejects[cut,base] += 1
                    break
            else:
                score,cut = signed_optimum(len(physical),edges,ports,matching)
                tested += 1
                if score==0:
                    return matching
                base = sum(k for v,k in enumerate(deficits) if cut>>v&1)
                base -= sum(((cut>>a)^(cut>>b))&1 for a,b in edges)
                assert base>0
                rejects[cut,base] += 1
        while options and len(chosen)+options.bit_count()>=need:
            bit = options & -options
            options ^= bit
            i = bit.bit_length()-1
            res = visit(options & ~forbidden[i],chosen+(i,))
            if res is not None:
                return res
        return None
    witness = visit((1<<len(pairs))-1,()) if cap>=need else None
    return dict(color=color,heavy=heavy, fringe=fringe, capacity=cap,need=need,
                rejected=sum(rejects.values()), signed_tests=tested, witness=witness,
                violating_subsets=[[s,k,hits] for (s,k),hits in sorted(rejects.items())])


def main():
    here = Path(__file__).parent
    kernel,sym = graph_data((0,1))
    weighted = json.loads((here/"verify_heawood_weights.json").read_text())
    pool = set(map(tuple,weighted["delete_0_1"]["profiles"]))
    results = []
    counts = Counter()
    while pool:
        c,h = min(pool)
        orbit = {(fixed0(permute(c,q),(1<<12)-1),permute(h,p)) for q,p in sym}
        assert orbit<=pool
        pool-=orbit
        row = check(kernel,c,h)
        row["multiplicity"] = len(orbit)
        results.append(row)
        result = ("limited" if row["capacity"]<row["need"] else
                  "signed_failure" if row["witness"] is None else "signed_pass")
        counts[result,"reps"]+=1
        counts[result,"profiles"]+=len(orbit)
    print("Base signed results",dict(sorted(counts.items())),flush=True)
    positives = {(r["color"],r["heavy"]) for r in results if r["witness"] is not None}
    signed = json.loads((here/"signed_ports.json").read_text())
    assert positives == {(r["color"],r["heavy"]) for r in signed if r["realization"]}
    reported = {(r["color"],r["heavy"]):r["caps"]
                for r in json.loads((here/"fano_fringe.json").read_text())}
    fringe_results = []
    for c,h in sorted(positives):
        caps = {}
        for v in (5,6,9,10,11):
            trials = [check(kernel,c,h,((v,length),)) for length in (2,3)]
            fringe_results.extend(trials)
            passed = [r["fringe"][0][1] for r in trials if r["witness"] is not None]
            caps[str(v)] = max([1]+passed)
            assert passed != [3]
        assert caps == reported[c,h]
        print("Single-stub caps",c,h,caps,flush=True)
    joint = check(kernel,4064,1153,((10,3),(11,3)))
    assert joint["witness"] is None
    print("Joint 4064/1153", {k:joint[k] for k in ("need","capacity","rejected","signed_tests","witness")})
    (here/"verify_fano_fringe.json").write_text(json.dumps(
        dict(base=results,fringes=fringe_results,joint=joint),separators=(",",":"))+"\n")


if __name__ == "__main__":
    main()
