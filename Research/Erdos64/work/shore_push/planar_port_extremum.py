"""Facial tests for the numerical distance-31 obstruction at a marked planar pole."""
DYADIC={4,8,16,32,64,128}
LONG=set(range(30,129))-{d-3 for d in DYADIC}
SHORT=set(range(3,129))-{d-2 for d in DYADIC}


def find(face,hits):
    paths={face:()}
    for bank in [LONG]*hits+[SHORT]*(face-hits):
        nxt={}
        for total,w in paths.items():
            for x in sorted(bank):
                if total+x<=128:
                    nxt.setdefault(total+x,w+(x,))
        paths=nxt
    d=min(set(paths)&DYADIC)
    w=paths[d]
    assert len(w)==face and sum(w)+face==d
    assert all(x in LONG for x in w[:hits]) and all(x in SHORT for x in w[hits:])
    return d,w


if __name__=='__main__':
    for l in range(3,10):
        for h in range(min(l,9-l)+1):
            d,w=find(l,h)
            print(l,h,d,w)
