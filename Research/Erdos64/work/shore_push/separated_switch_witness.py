"""Two signed gains cancel on a permutation without repeated signed displacements."""

from hashlib import sha256


def check():
    p,g=2017,5
    n=p-1
    mate=[pow(g,i,p)-1 for i in range(n)]
    assert sorted(mate)==list(range(n))
    # For each horizontal difference, every signed vertical difference is unique.
    for h in range(1,n):
        assert len({(mate[i+h]-mate[i])%p for i in range(n-h)})==n-h
    assert [(i,mate[i]) for i in (0,226,211,218,230,233)]==[
        (0,0),(226,280),(211,639),(218,586),(230,145),(233,96)]
    assert 226+280+2==508
    assert 2+abs(639-586)-(218-211)==48
    assert 2+(233-230)-abs(145-96)==-44
    # Upper-only detour in the outbound path and lower-only detour on the return.
    segments=[(0,211,0),(639,586,n),(218,226,0),(280,145,n),
              (230,233,0),(96,0,n)]
    walk=[]
    for a,b,off in segments:
        step=1 if b>=a else -1
        walk.extend(off+i for i in range(a,b+step,step))
    assert len(walk)==len(set(walk))==512
    for u,v in zip(walk,walk[1:]+walk[:1]):
        i,j=sorted((u,v))
        assert (i//n==j//n and j==i+1) or (i<n<=j and j-n==mate[i])
    print('508 + 48 - 44 =',len(walk))
    print('simple physical cycle SHA-256',sha256(','.join(map(str,walk)).encode()).hexdigest())


if __name__=='__main__':
    check()
