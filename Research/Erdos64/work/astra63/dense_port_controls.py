"""Exact finite residue certificate for two aligned rims with two passage choices at every socket."""
from itertools import product


def main():
    m = 127
    powers = {pow(2, i, m) for i in range(7)}
    assert pow(2, 7, m) == 1
    a_set = {0, 11, 33, 65}
    errors = (0, 2, 4)
    forbidden = {(a+t-e) % m for a,t,e in product(a_set,powers,errors)}
    b_set = set(range(m))-forbidden
    assert {(a+b) % m for a,b in product(a_set,b_set)} == set(range(m))
    assert not {(b-a+e) % m for a,b,e in product(a_set,b_set,errors)} & powers
    base = []
    for i in range(m):
        a = min(a for a in a_set if (4*i-a) % m in b_set)
        choices = [l for l in range(513,766,2) if l % m == (2*i-a) % m]
        assert len(choices) == 1
        base.append(choices[0])
    # Include i=j since distinct sockets may be in equal residue classes.
    for i,j,e in product(range(m),range(m),errors):
        assert (2*(j-i)+base[i]+base[j]+e) % m not in powers
    assert all(1024 < 2*l+2 < 2048 for l in base)
    print("modulus",m,"power residues",sorted(powers))
    print("A", sorted(a_set),"B cardinality",len(b_set),"sumset cardinality",m)
    print("rectangle residue tests",m*m*len(errors),"internal cycles checked",len(base))
    print("actual base range", min(base),max(base))


if __name__=="__main__":
    main()
