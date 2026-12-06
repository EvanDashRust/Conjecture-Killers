"""Exhaust the reachable endpoint states, pessimistically allowing any matching of tip labels."""
from collections import deque
from itertools import permutations


def main():
    # -1 and +1 are the optional left- and right-dirty labels; nonnegative
    # indices into each triple are the actual distinguishable arm choices.
    types=[(None,None),(0,None),(None,2),(0,2)]
    queue=deque()
    for left,right in types:
        clean=frozenset(set(range(3))-{left,right})
        queue.append((clean,right is not None))
    seen=set();checks=0
    while queue:
        state=queue.popleft()
        if state in seen:continue
        seen.add(state)
        old,half=state
        assert len(old)>=2 or (len(old)==1 and half)
        for left,right in types:
            for forbid in permutations(range(3)):
                allowed={s for s in range(3) if any(forbid[p]!=s for p in old)}
                ends=allowed-{left,right}
                if half and left is not None:ends.add(left)
                queue.append((frozenset(ends),right in allowed))
                checks+=1
    print(len(seen),'reachable endpoint states;',checks,'transitions; all have a completed route')


if __name__=='__main__':
    main()
