"""Physical menus for the fused region and the exceptional two-visit calculation."""
from itertools import combinations_with_replacement, product


def path_lengths(g,u,v,seen):
    if u==v:
        return {len(seen)-1}
    return set().union(*(path_lengths(g,w,v,seen|{w}) for w in g[u]-seen))


def physical_table():
    g=[{1,4,5},{0,2},{1,3,6},{2,4},{3,0},{0,6,7},{2,5,7},{5,6}]
    for u,v in combinations_with_replacement((0,1,2,3,4,7),2):
        true=path_lengths(g,u,v,{u})
        if u==v:
            assert true=={0}
        elif v==7:
            if u in (0,2):
                assert true==set(range(2,7))
            else:
                assert {3,4,6,7} <= true
        else:
            d=min(v-u,5+u-v)
            assert {d,5-d} <= true
            if u==1 and v in (3,4):
                assert {2,3,5,6,7} <= true


def tiny():
    pmenus=[(1,4),(2,3,5,6,7)]
    mixed=[(2,3,4,5,6),(3,4,6,7)]
    cases=0
    for a in (1,2):
        c=2-a
        for pm in combinations_with_replacement(pmenus,a):
            for mm in combinations_with_replacement(mixed,c):
                lengths={2*a+c + sum(row) for row in product(*(
                    list(pm)+list(mm)+[(1,2)]*(a-1)))}
                winners=sorted(x for x in lengths if x>=4 and x&(x-1)==0)
                print('P menus',pm,'mixed menus',mm,'possible dyadics',winners)
                assert winners
                cases+=1
    print(cases,'small menu systems verified')


if __name__=='__main__':
    physical_table()
    tiny()
