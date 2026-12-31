"""Independent finite tests of the rank implication and alternating path."""
from random import Random
from collections import Counter

if not __debug__:
    raise RuntimeError("enable assertions")
rng = Random(604)
stats = Counter()


def rec(h):
    if not h:
        return 0,0,0,1
    statuses = rng.choice([(0,0),(1,0),(0,1),(1,1)])
    keep = (0,1) if statuses==(1,1) else (statuses.index(max(statuses)),)
    branch = [rec(h-1) for j in range(2)]
    all_min = min(branch[j][0]+statuses[1-j] for j in range(2))
    forced = min(branch[j][1]+statuses[1-j] for j in keep)
    ranks = [branch[j][2] for j in keep]
    rank = max(ranks)+int(len(ranks)==2 and ranks[0]==ranks[1])
    leaves = sum(branch[j][3] for j in keep)
    assert all_min<=forced<=rank and leaves>=1<<forced
    stats['fork checks'] += 1
    return all_min,forced,rank,leaves


def lifts(tips):
    path = [(0,tips[0])]
    side = 0
    lengths = {}
    for x in tips:
        path += [(side,y) for y in range(path[-1][1]+1,x+1)]
        lengths[x] = rng.randint(1,12)
        path += [(x,i,'rung') for i in range(lengths[x]-1)]
        side = 1-side
        path.append((side,x))
    assert len(set(path))==len(path)
    assert len(path)-1 == tips[-1]-tips[0]+sum(lengths.values())
    stats['alternating paths'] += 1


for _ in range(2000):
    rec(rng.randrange(1,10))
for n in range(1,14):
    for mask in range(1,1<<n):
        lifts([i for i in range(n) if (mask>>i)&1])
for h in range(512,200000):
    S = 1<<((h//64).bit_length()-1)
    assert h<128*S and 64*S<=h
    assert 20*(h-8*S-6)>=14*h
    stats['count transitions'] += 1
print('local checks only')
for k in sorted(stats):
    print(k,stats[k])
