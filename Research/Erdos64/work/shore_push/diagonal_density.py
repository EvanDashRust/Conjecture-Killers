"""Exact periodic controls for a monotone matching of displacement at most one."""
from argparse import ArgumentParser


def forbidden(period):
    out={1,period-1}
    seen=set()
    q=4%period
    while q not in seen:
        seen.add(q)
        d=(q-2)%period
        out.update((d,(-d)%period))
        q=2*q%period
    return out


def excessive(period):
    banned=forbidden(period)
    if 0 in banned:
        return None
    adj=[sum(1<<j for j in range(period) if i!=j and (i-j)%period not in banned)
         for i in range(period)]
    need=period//4+1
    def rec(have,left):
        if len(have)>=need:
            return have
        # Greedy classes of mutually incompatible residues bound a remaining clique.
        color=0
        order=[]
        uncolored=left
        while uncolored:
            color+=1
            avail=uncolored
            while avail:
                bit=avail&-avail
                v=bit.bit_length()-1
                order.append((v,color))
                uncolored^=bit
                avail&=~(adj[v]|bit)
        for v,bound in reversed(order):
            if len(have)+bound<need:
                return None
            result=rec(have+[v],left&adj[v])
            if result is not None:
                return result
            left^=1<<v
        return None
    return rec([0],adj[0])


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--limit',type=int,default=96)
    args=parser.parse_args()
    for p in range(4,args.limit+1,4):
        witness=excessive(p)
        if witness:
            s=sorted(witness)
            assert not any((a-b)%p in forbidden(p) for a in s for b in s if a!=b)
            print('period',p,'sum-coordinates',s,'rung density',2*len(s)/p,flush=True)
            break
        print('period',p,'no density above half',flush=True)
