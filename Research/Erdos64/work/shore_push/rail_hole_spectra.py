"""Orbit lengths for every matched hole, and physical local crossing witnesses."""
from collections import Counter
from pathlib import Path
import json


def pairing(order,pos):
    seq=order[pos+1:]+order[:pos]
    a=[-1]*len(order)
    for u,v in zip(seq[::2],seq[1::2]):
        a[u]=v
        a[v]=u
    return a


def census(blue):
    n=len(blue)
    red=list(range(n))
    assert sorted(blue)==red and all((v-i)%2==0 for i,v in enumerate(blue))
    spectra=Counter(); both=Counter()
    for pos,h in enumerate(blue):
        r,b=pairing(red,h),pairing(blue,pos)
        seen=bytearray(n)
        seen[h]=1
        lengths=[]
        marked=[]
        for i in red:
            if seen[i]:continue
            cur=i;size=marks=0
            while not seen[cur]:
                v=r[cur]
                w=b[v]
                marks+=int({cur,v}=={0,n-1})+int({v,w}=={blue[0],blue[-1]})
                seen[cur]=seen[v]=1
                cur=w
                size+=4
            assert cur==i and marks in (0,2)
            lengths.append(size)
            if marks:marked.append(size)
        spectra[tuple(sorted(lengths))]+=1
        for L in marked:both[L]+=1
    hits=sum(count for ls,count in spectra.items() if any((L&(L-1))==0 for L in ls))
    return hits,dict(both),spectra


if __name__=='__main__':
    for block,repeat in (([4,1,6,3,8,5,10,7,0,9,2],3),
                         ([2,7,12,1,4,11,6,9,0,5,8,3,10],5)):
        blue=[v+i*len(block) for i in range(repeat) for v in block]
        hit,marks,spec=census(blue)
        print('block',len(block),'n',len(blue),'hits',hit,'marked',marks,'spectra',dict(spec))
        assert hit==0
    m=1026;c=379
    blue=[(c*(i+1)%m)-1 for i in range(m-1)]
    hit,marks,spec=census(blue)
    print('affine roots with dyadics',hit,'of',m-1,'marked dyadics',
          {L:cnt for L,cnt in marks.items() if not L&(L-1)})
