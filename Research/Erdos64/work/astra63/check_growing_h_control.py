"""Finite modular checks only."""
S={7,10,11,12,13,14,15}
assert {(a-b)%16 for a in S for b in S}==set(range(16))
assert 0 not in {(a+b)%16 for a in S for b in S}
for R in (128,256,512,1024):
    B={(s*R//16+j)%R for s in S for j in range(-3*R//128,3*R//128+1)}
    assert not B&{(-b)%R for b in B}
    minimum=R
    for i in range(R):
        C={a for a in range(R) if (a+i)%R in B and (a-i)%R in B}
        run=best=0
        for a in range(2*R):
            run=run+1 if a%R in C else 0
            best=max(best,run)
        assert best>=R//64
        minimum=min(minimum,best)
    print('modulus',3*R,'thickened set',len(B),'minimum cyclic run',minimum)
print('PASS arithmetic example only')
