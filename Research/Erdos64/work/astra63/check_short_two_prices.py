"""Integer choices in the short two-price test. Standard Python."""
from collections import Counter
from random import Random
if not __debug__:
    raise RuntimeError("enable assertions")
rng = Random(471)
stats = Counter()
for _ in range(32000):
    i = rng.randint(200,50000)
    t = rng.randrange(i//10+1)
    p = rng.choice([75, rng.randint(i,100*i)])
    m = rng.randint(1,min(p//4,i//25))
    a = rng.randint(1,p-2*m)
    q = rng.randint(5,10*i)
    b = rng.randint(1,q-1)
    w = 2*t+a+b
    D = 1 << ((w+i-1).bit_length())
    total = max(0,D-w-11*i//5)
    assert total <= p+q
    u0 = min(p,total)
    v0 = total-u0
    delta = i//50
    def move(y,cap):
        return min(cap,max(1,y+rng.randint(-delta,delta)))
    ap,bp = move(u0,p),move(v0,q)
    u = t+a+bp
    Y = {b,rng.randint(b,min(q-1,b+i//10))}
    Y.update([rng.randint(b,min(q-1,b+i//10)) for _ in range(8)])
    partners = set()
    for y in Y:
        z = t+ap+y
        z += (z-u)%2
        assert (u-z)%2==0
        assert 2*m+4 <= D-u-z <= 4*i
        partners.add(z)
        stats["parity selections"] += 1
    assert 2*len(partners) >= len(Y)
    stats["clamps"] += 1
    stats["clamped to zero"] += total == 0
for k in sorted(stats):
    print(k, stats[k])
print("Finite controls only")
