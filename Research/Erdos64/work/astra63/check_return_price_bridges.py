"""Test the bridge-restoration cut using finite weighted graph models."""
from random import Random
from check_heavy_slot_quotient import nonbridge


def label(n,E):
    c=list(range(n))
    for a,b in E:
        if c[a]!=c[b]:
            old=c[b]
            c=[c[a] if v==old else v for v in c]
    return c


def trial(rng):
    n=rng.randrange(4,20)
    N=2*n
    ring=[(i,i+1) for i in range(n-1) if rng.random()<.8]
    mark=sum(1<<i for i in range(len(ring)) if rng.random()<.5)
    def bridge_indices(E):
        return {i for i in range(len(ring)) if mark>>i&1 and not nonbridge(E,i)}
    short=[]
    for _ in range(rng.randrange(1,n)):
        a,b=rng.sample(range(n),2)
        path=[a]+rng.sample(range(n,N),rng.randrange(1,4))+[b]
        short.append(list(zip(path,path[1:])))
    E=ring.copy()
    B=bridge_indices(E)
    q=len(set(label(n,E)))
    k=0
    while True:
        for ear in short:
            enlarged=E+ear
            cuts=bridge_indices(enlarged)
            current=label(N,E)
            if current[ear[0][0]]!=current[ear[-1][1]] or len(cuts)<len(B):
                E=enlarged
                B=cuts
                k+=1
                break
        else:
            break
    r=mark.bit_count()-len(B)
    assert k<=r+q
    kept=label(N,[e for i,e in enumerate(E) if i not in B])
    for ear in short:
        assert kept[ear[0][0]]==kept[ear[-1][1]]
    extra=[tuple(rng.sample(group,2)) for v in set(kept[:n])
           if len(group:=[u for u in range(n) if kept[u]==v])>1]
    assert bridge_indices(E+extra)==B
    return bool(B), bool(r)

if __name__=="__main__":
    assert __debug__
    rng=Random(12391472)
    checks=[trial(rng) for _ in range(4000)]
    print("systems",len(checks),"with bridges and with eliminations",*(sum(a) for a in zip(*checks)))
