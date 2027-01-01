"""Small circular template and helpers for the numerical price obstruction."""
WORD=[[4,0],[16,1],[8,0],[16,1],[8,1],[8,0],[2,1],[8,1],
      [16,1],[2,1],[1,0],[2,1],[4,0],[8,1],[4,1],[8,0],
      [4,0],[16,0],[16,0],[16,0],[2,0],[1,1],[16,1],[8,0],
      [8,1],[2,1],[1,0],[2,1],[2,1],[8,0],[16,0],[1,0],
      [4,0],[16,0],[8,0],[16,0],[8,1],[8,0],[2,1],[8,1],
      [16,0],[2,1],[1,0],[2,1],[4,0],[8,1],[4,1],[8,0],
      [4,0],[16,1],[16,1],[16,1],[2,0],[1,1],[16,0],[8,0],
      [8,1],[2,1],[1,0],[2,1],[2,1],[8,0],[16,1],[1,0]]


def check_word():
    assert len(WORD)==64
    f=[set(),set()]
    g=[set(),set()]
    for i,(p,c) in enumerate(WORD):
        assert p in (1,2,4,8,16) and c in (0,1)
        f[c].add((i+p)%64)
        g[c].add((i-p)%64)
        for j,(q,d) in enumerate(WORD):
            if c!=d:
                continue
            for D in (2,4,8,16,32,64):
                assert not (D>p+q and (i+D-p-q)%64==j)
    for i in range(2):
        assert len(f[i])==len(g[i])==32 and f[i].isdisjoint(g[i])
    assert len(f[0]&f[1])==len(g[0]&g[1])==10
    least=min(len({(x+d)%64 for x in f[i]}-f[j])
              for d in range(64) for i in range(2) for j in range(2) if d or i!=j)
    assert least>=4
    return f,g,least


def refine(rot):
    k=len(rot)
    n=k*64
    slots=[]
    f=[set(),set()]
    g=[set(),set()]
    for i in range(n):
        s=i%k
        u=(i//k+rot[s])%64
        q,c=WORD[u]
        slots.append((q*k,c))
        f[c].add((i+q*k)%n)
        g[c].add((i-q*k)%n)
    assert all(len(f[c])==len(g[c])==n//2 and f[c].isdisjoint(g[c]) for c in [0,1])
    return slots,f,g
