"""Verify the finite exceptions in the mixed 5/6/7 polygon proof."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from unrestricted_seam_replay import path_lengths

# name, actual price menu of the P-like turn, excess ring order, diagonal distance excess
turns=[('51',(1,4),0,0),('52',(2,3),0,1),('61',(1,5),1,0),
       ('62',(2,4),1,1),('63',(3,),1,2),('71',(1,6),2,0),
       ('72',(2,5),2,1),('73',(3,4),2,2),('F51',(1,4,5,6),0,0),
       ('F52',(2,3,5,6,7),0,0),('F61',(1,5,6),0,0),
       ('F62',(2,4,6,7),0,0),('F63',(3,5,6,7,8),0,0)]


def hex_table():
    g=[{(i-1)%6,(i+1)%6} for i in range(6)]+[{0,7,8},{3,6,8},{6,7}]
    g[0].add(6)
    g[3].add(7)
    for u,v in combinations((1,2,4,5,8),2):
        costs=tuple(sorted(path_lengths(g,u,v,{u})))
        if v==8:
            assert costs==tuple(range(3,9))
        else:
            d=min(v-u,6+u-v)
            assert costs==next(m for name,m,*_ in turns if name=='F6'+str(d))


def cases(h):
    reports=Counter()
    for a in range(h+1):
        c=h-a
        for pp in combinations_with_replacement(turns,a):
            bad=sum(delta>0 for _,_,_,delta in pp)
            if bad>2:
                continue
            names=[q[0] for q in pp]
            for f6 in range(c+1):
                menus=[q[1] for q in pp]+[(3,4,6,7)]*(c-f6)+[tuple(range(3,9))]*f6
                x=set(range(3*a+c,4*a+c+1))
                for m in menus:
                    x={v+w for v in x for w in m}
                if h>=4:
                    assert len(x)==max(x)-min(x)+1
                if any(v>=4 and v&(v-1)==0 for v in x):
                    continue
                if bad==0:
                    assert names==['71']*3 and not c
                    reports['fully consecutive pure triple']+=1
                elif bad==1 and 'F63' not in names:
                    assert not h&(h-1)
                    assert f6==0 and all(n in ('51','52','63') for n in names)
                    reports['single bad permitted-path suffix']+=1
                # For the middle closure of two missed power suffixes.
                if (not h&(h-1)==0 and f6==0 and set(names)<={'51','52','61','62','63'}
                    and sum(n.startswith('6') for n in names)<=1):
                    raise AssertionError(('middle failed',h,names,c))
    return dict(reports)


if __name__=='__main__':
    hex_table()
    for h in (2,3,4,5):
        print('h',h,cases(h))
