"""A physical-representative verifier for width-three stems, cutoff 16.

Only actual graph edges are traversed. No transfers or input from the
four-anchor arc verifier are used.
"""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations


def sites(mask):
    while mask:
        v = mask & -mask
        yield v.bit_length() - 1
        mask -= v


def identify(graph, piece, face):
    new = list(graph) + [0] * (len(piece)-3)
    mapping = (*face, *range(len(graph), len(new)))
    for i, nei in enumerate(piece):
        a = mapping[i]
        for j in sites(nei & ~((1 << (i+1))-1)):
            b = mapping[j]
            assert not (new[a] >> b) & 1
            new[a] |= 1 << b
            new[b] |= 1 << a
    return tuple(new)


def relabel(graph, order):
    old = (*order, *range(3,len(graph)))
    where = [old.index(i) for i in range(len(old))]
    return tuple(sum(1<<where[j] for j in sites(graph[i])) for i in old)


def add_edges(graph, edges):
    result = list(graph)
    for u,v in edges:
        assert not (result[u]>>v)&1
        result[u] |= 1<<v
        result[v] |= 1<<u
    return tuple(result)


@cache
def dirty(graph, anchors=4):
    # Any newly created simple cycle uses at least one current bag vertex.
    # All child graphs were separately verified to contain no forbidden cycle.
    for length in (4,8,16):
        if length > len(graph):
            continue
        for start in range(anchors):
            target = graph[start]
            def path(v, used, depth):
                if depth == length-1:
                    return (target>>v)&1
                for w in sites(graph[v] & ~used):
                    if path(w, used | (1<<w), depth+1):
                        return True
                return False
            if path(start, (1<<(start+1))-1, 0):
                return True
    return False


@cache
def profile(graph):
    data = []
    for k in range(3):
        s,t = [i for i in range(3) if i != k]
        masks = [0,0]
        def path(v, used, depth):
            if v == t:
                masks[(used>>k)&1] |= 1<<depth
            elif depth < 16:
                for w in sites(graph[v] & ~used):
                    path(w, used | (1<<w), depth+1)
        path(s,1<<s,0)
        data.append((graph[k].bit_count(), *masks))
    return tuple(data)


def canonical(graph):
    sig = profile(graph)
    perm = tuple(sorted(range(3),key=sig.__getitem__))
    return tuple(sig[i] for i in perm), relabel(graph,perm)


def all_face_bundles(reps):
    oriented = {}
    for signature,piece in reps.items():
        for indices in permutations(range(3)):
            key = tuple(signature[i] for i in indices)
            oriented.setdefault(key,relabel(piece,indices))
    ans = [((0,0,0),())]
    unit = []
    for key,piece in sorted(oriented.items()):
        charges = tuple(i[0] for i in key)
        ans.append((charges,(piece,)))
        if charges == (1,1,1):
            unit.append(piece)
    for a,b in combinations_with_replacement(unit,2):
        if not dirty(identify(identify((0,0,0,0),a,(0,1,2)),b,(0,1,2))):
            ans.append(((2,2,2),(a,b)))
    return ans


def step(reps,root=False,record=None):
    all_roots = tuple(combinations(range(4),3))
    faces = all_roots if root else tuple(face for face in all_roots if 3 in face)
    permitted = [p for p in combinations(range(4),2) if p!=(0,1)] if root else [(i,3) for i in range(3)]
    edge_sets = [s for k in range(len(permitted)+1) for s in combinations(permitted,k)]
    options = all_face_bundles(reps)
    output = {}
    counted = 0
    def visit(graph, i, body):
        nonlocal counted
        if i < len(faces):
            face = faces[i]
            for charges,pieces in options:
                if any(graph[q].bit_count()+deg>2 for q,deg in zip(face,charges) if q < (2 if root else 3)):
                    continue
                sewn = graph
                for piece in pieces:
                    sewn = identify(sewn,piece,face)
                if not dirty(sewn):
                    if record is None:
                        visit(sewn,i+1,())
                    else:
                        visit(sewn,i+1,body+tuple(tuple(sorted(profile(p))) for p in pieces))
            return
        for bare in edge_sets:
            finished = add_edges(graph,bare)
            d = [finished[v].bit_count() for v in range(4)]
            passes = (d[0]==d[1]==2 and min(d[2:])>=3) if root else (min(d[:3])>=1 and max(d[:3])<=2 and d[3]>=3)
            if not passes:
                continue
            counted += 1
            if not dirty(finished):
                if root:
                    raise AssertionError(("clean completed physical graph",finished))
                key,rep = canonical(finished)
                if record is not None:
                    record(key,1,body,rep)
                if key not in output or len(rep)<len(output[key]):
                    output[key] = rep
    visit((0,0,0,0),0,())
    if root:
        return counted
    return output


if __name__ == "__main__":
    reps = {}
    counts = []
    while True:
        new = step(reps)
        counts.append(len(new))
        print("physical states", len(new), "largest selected witness", max(map(len,new.values())),flush=True)
        if new.keys() == reps.keys():
            break
        assert reps.keys() <= new.keys()
        reps = new
    assert counts == [1,2,5,9,13,17,18,18]
    tally = Counter(tuple(z[0] for z in key) for key in reps)
    assert tally == {(1,1,1):5,(1,1,2):6,(1,2,2):5,(2,2,2):2}
    root_count=step(reps,True)
    print("eligible physical root completions",root_count,flush=True)
    assert root_count == 465
