"""Every distant contact of a 2-seam repair face with a neighboring heptagon."""

from collections import Counter
from itertools import product
from mixed_hex_ring import cycle_space_hist
from mixed_short_ports import cycles,from_paths


def cases():
    # p=0, q=1, z=2. Poles join the ordinary arms A,B and the short 2-arm.
    # The extra 5-edge path from z to a1=3 is the part of repair F off A,B.
    a,b,ear=[0,3,4,5,6,1],[0,7,8,9,10,1],[2,11,12,13,14,3]
    core=[[0,2,1],a,b,ear]
    for face,arm in [('A',a),('B',b)]:
        for d,t in product((1,2),repeat=2):
            for i in range(1,5-d):
                D=arm[i:i+d+1]
                if face=='A' and 3 in D:
                    continue  # the nonremote case was dealt with by trimming
                for j in range(1,5-t):
                    U=ear[j:j+t+1]
                    for reverse in (False,True):
                        oriented=U[::-1] if reverse else U
                        for g in range(1,7-d-t):
                            h=7-d-t-g
                            new=D+list(range(15,15+g-1))+oriented+list(range(15+g-1,15+g+h-2))+[D[0]]
                            assert len(new)==8 and len(set(new))==7
                            yield (face,d,t,i,j,reverse,g),from_paths(core+[new])


def main():
    counts=Counter()
    by_type=Counter()
    for case,g in cases():
        direct=Counter(len(c) for c in cycles(g))
        assert direct==cycle_space_hist(g)
        bad=sorted(set(direct)&{3,4,5,6,8,16,32})
        assert bad,case
        counts[bad[0]]+=1
        by_type[case[:3]]+=1
    print('remote configurations',sum(counts.values()),'least forbidden length',dict(sorted(counts.items())))
    print('counts by face, old seam length, repair contact length',dict(sorted(by_type.items())))


if __name__=='__main__':
    main()
