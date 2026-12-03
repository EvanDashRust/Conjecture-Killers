"""Labelled two-cell overlaps allowed by subcubicity and short dyadics."""
from itertools import combinations, permutations, product
from uncolored_hex_immersion import has_cycle


def overlaps(side):
    names=tuple(range(4*side,4*side+4))
    for k in range(5):
        for selected in combinations(names,k):
            for image in permutations(names,k):
                label={s:s+8 for s in names}
                label.update(zip(selected,image))
                yield label


def main():
    middles={(i,i+4) for i in (1,2,3)}
    cell=middles|{(0,i+4) for i in (1,2,3)}|{(i,4) for i in (1,2,3)}
    count=0
    for left,right in product(overlaps(0),overlaps(1)):
        label=left|right
        shared={i for i in label if label[i]<8}
        other={(label[a],label[b]) for a,b in cell}
        if not shared or cell==other:
            continue
        adj=[set() for _ in range(16)]
        for u,v in cell|other:
            adj[u].add(v)
            adj[v].add(u)
        if any(len(x)>3 for x in adj):
            continue
        if any(has_cycle(adj,n) for n in (4,8,16)):
            continue
        common=cell&other
        assert len(shared)==2 and len(common)==1
        assert common <= middles and common <= {(label[a],label[b]) for a,b in middles}
        count+=1
    assert count==9
    print('Allowed proper overlaps of labelled cells:',count)
    # With d=6: n <= 18 + 3*sum(outside-to-cluster degrees) + r - 10*c.
    # If the upper bound on n is nonnegative and r<=17 then c<=18.
    maximum=(0,0,0)
    for r in range(18):
        for c in range(1,19):
            for three in range(r+1):
                for two in range(r-three+1):
                    if (three and c<3) or (two and c<2):
                        continue
                    if 3*three+two>c*(c-1):
                        continue
                    e=r+2*three+two
                    maximum=max(maximum,(18+3*e+r-10*c,r,c))
    assert maximum==(108,17,8)
    print('Six-port upper bound (order, outside sites, cactus components):',maximum)


if __name__=='__main__':
    main()
