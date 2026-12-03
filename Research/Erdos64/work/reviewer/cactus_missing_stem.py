"""One genuinely missing side label anywhere on a dumbbell's stem."""
from itertools import combinations_with_replacement,product
import argparse
from cactus_cherry import SIZES,stem,prove


def verify(a,b,verbose=False):
    lengths=range(1,17) # 1..14 actual, 15 and 16 represent any long odd/even length.
    nodes=patterns=0;surv=[]
    for u,v in product(lengths,repeat=2):
        if a==b and u>v:continue
        us=u if u<15 else 0;vs=v if v<15 else 0
        G,L,_=stem(a,us,vs,b)
        odd=bool((a|b|(u+v))&1)
        for p,q in product(range(2) if not us else [0],range(2) if not vs else [0]):
            flags=[];bad=[]
            for tag in L:
                seg,ray,d=tag
                if seg in (0,3):
                    loop=a if seg==0 else b
                    if loop%2==0 and d%2==0:flags.append((tag,True))
                    continue
                length,sidephase=(u,p) if seg==1 else (v,q)
                if length<15:
                    if d%2==0:bad.append(tag)
                else:
                    target=sidephase^(length&1 if ray else 0)
                    if d%2==target:flags.append((tag,True))
            # If a long arm's eligible parity is odd from its leaf, halving loses that arm.
            # Directly rule out every such assignment, as well as each odd-length case.
            imp=odd or p or q
            patterns+=1
            try:nodes+=prove(G,L,flags,None if imp else bad)
            except ValueError as ex:
                surv.append((u,v,p,q,'odd/phase' if imp else 'interior-ineligible'))
                if verbose:print(surv[-1],str(ex)[:120],flush=True)
    print('leaf rings',a,b,'patterns',patterns,'nodes on exclusions',nodes,'survivors',surv,flush=True)
    return nodes,patterns,surv


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('a',type=int);p.add_argument('b',type=int,nargs='?');args=p.parse_args()
    for a,b in combinations_with_replacement(SIZES,2):
        if a==args.a and (args.b is None or b==args.b):verify(a,b)
