"""Physical end and middle piece screens for the all-orders serial inequality."""
import ctypes as ct
from itertools import combinations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REVIEWER = HERE.parent / "reviewer"
sys.path.insert(0, str(REVIEWER))
from balanced40 import spectrum, pack
from spaced_three_poles import State
from three_profiles import PROBES
from two_defects import graph6


def canonical_profile(d,b):
    orders = ((0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0),(0,2,1,3),(2,0,3,1),
              (1,3,0,2),(3,1,2,0))
    return min((tuple(d[i] for i in order),tuple(b[i] for i in order)) for order in orders)


def middle_row(g,left,right,kind):
    menus = [spectrum(g,u,v) for u in left for v in right]
    d,b = [min(x) for x in menus], [max(x) for x in menus]
    small,large = sorted((d[0]+d[3],d[1]+d[2]))
    cost = max(b[0]+b[3],b[1]+b[2])-2*small-2
    if large>cost+2 or not 1<=cost<=6:
        return None
    distances, maxima = canonical_profile(d,b)
    return dict(kind=kind,n=len(g),cost=cost,m=small,distances=distances,maxima=maxima,
                token=pack(g),left=left,right=right)


def four_ports():
    engine = ct.CDLL(str(REVIEWER / "spaced_multi_poles.dll"))
    callback = ct.CFUNCTYPE(None,ct.c_int,ct.POINTER(ct.c_ulonglong))
    engine.set_emit.argtypes = [callback]
    engine.census.argtypes = [ct.POINTER(State)]
    for n in range(4,23,2):
        outputs={}
        errors=[]
        @callback
        def record(order,masks):
            try:
                g=list(masks[:order])
                ports=[i for i,x in enumerate(g) if x.bit_count()==2]
                assert len(ports)==4
                for v in ports[1:]:
                    l=(ports[0],v)
                    r=tuple(i for i in ports if i not in l)
                    row=middle_row(g,l,r,"four")
                    if row:
                        outputs.setdefault((row['distances'],row['maxima']),row)
            except Exception as exc:
                errors.append(repr(exc))
        engine.set_emit(record)
        state=State(n=n,seed=1,budget=10**10,lengths=sum(1<<k for k in (4,8,16)),
                    minDistance=0,ports=4)
        engine.census(ct.byref(state))
        assert not errors and not state.stopped, errors
        print(json.dumps(dict(kind="four_order",n=n,visits=state.visits,emitted=state.complete,
                              profiles=list(outputs.values()))),flush=True)


def three_ports():
    for name,token in PROBES.items():
        g=graph6(token.encode())
        ports=[i for i,x in enumerate(g) if x.bit_count()==2]
        for z in ports:
            x,y=(i for i in ports if i!=z)
            first=spectrum(g,z,x)
            second=spectrum(g,z,y)
            dx,bx=first[0],first[-1]
            dy,by=second[0],second[-1]
            cost=bx+by-2*(dx+dy)
            if cost<=6:
                print(json.dumps(dict(kind="end",name=name,n=len(g),cost=cost,
                                      distances=[dx,dy],maxima=[bx,by])),flush=True)
            ext=g+[1<<z]
            w=len(g)
            ext[z]|=1<<w
            row=middle_row(ext,(w,x),(w,y),"overlap")
            if row:
                print(json.dumps(row),flush=True)


if __name__=="__main__":
    three_ports()
    four_ports()
