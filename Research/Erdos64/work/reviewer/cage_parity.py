"""Exact enumeration of all adjacency supports with zero or singleton syndrome."""
from pathlib import Path
from collections import Counter


def solve(g, syndrome):
    n=len(g)
    coeff=[sum(1<<u for u in ns) | ((syndrome >> i & 1) << n)
           for i,ns in enumerate(g)]
    columns=[]
    j=0
    for i in range(n):
        row=next((t for t in range(j,n) if coeff[t] >> i & 1),None)
        if row is None:
            continue
        coeff[row],coeff[j]=coeff[j],coeff[row]
        for t in range(n):
            if t!=j and coeff[t]>>i&1:
                coeff[t]^=coeff[j]
        columns.append(i)
        j+=1
    if any(x>>n for x in coeff[j:]):
        return
    free=set(range(n))-set(columns)
    for flags in range(1<<len(free)):
        x=sum(1<<i for b,i in enumerate(sorted(free)) if flags>>b&1)
        for c,row in zip(columns,coeff):
            if ((x&row).bit_count()+ (row>>n))%2:
                x |= 1<<c
        assert all(((sum(x>>u&1 for u in ns))%2)==(syndrome>>i&1) for i,ns in enumerate(g))
        yield x


def main():
    for f in Path(__file__).parent.glob("cage*.dr"):
        lines=f.read_text().strip().rstrip(".").splitlines()
        g=[set(map(int,line.rstrip(";").split(","))) for line in lines[1:]]
        n=len(g)
        spectrum=Counter()
        for e in [0]+[1<<i for i in range(n)]:
            for x in solve(g,e):
                if not x:
                    continue
                overlap=sum(sum(x>>u&1 for u in g[v]) for v in range(n) if x>>v&1)//2
                spectrum[(bool(e),overlap)]+=1
        print(f.name, "number by (nonzero syndrome, induced edges):",sorted(spectrum.items()))

if __name__=="__main__":
    main()
