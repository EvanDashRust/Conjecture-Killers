"""Verify the finite interval seeds for physically joining parity-obstructing prisms."""
from functools import reduce
from itertools import combinations
from operator import or_
from prism_ports import build,paths


def add_menu(bits,menu):
    return reduce(or_,(bits<<v for v in menu))


def runs(bits):
    i=0
    while bits:
        if bits&1:
            start=i
            while bits&1:
                bits>>=1
                i+=1
            yield start,i-1
        else:
            i+=1
            bits>>=1


def main():
    adj,ports=build()
    menus={tuple(paths(adj,*pair)) for pair in combinations(ports,2)}
    assert len(menus)==19
    assert max(b-a for s in menus for a,b in zip(s,s[1:]))<=7
    critical=[s for s in menus if s[-1]-2*s[0]==3]
    assert len(critical)==2 and all((s[0],s[-1])==(5,13) for s in critical)
    assert all(s[0]==4 and s[-1]==12 for s in menus if s[-1]-2*s[0]==4)
    assert min(s[-1]-2*s[0] for s in menus)==3
    current=fringe={1}
    powers=sum(1<<i for i in (4,8,16,32,64,128,256))
    for k in range(1,7):
        current={add_menu(mask,s) for mask in current for s in menus}
        fringe={add_menu(mask,s) for mask in fringe for s in critical}
        if 3<=k<=6:
            assert all((mask<<c)&powers for mask in current for c in range(3*k+1))
        if k==5:
            assert all(any(b-2*a>=13 and b-a>=6 for a,b in runs(mask)) for mask in current)
            assert all(all(mask>>i&1 for i in range(25,64)) for mask in fringe)
        print(k,len(current),len(fringe))


if __name__=='__main__':
    main()
