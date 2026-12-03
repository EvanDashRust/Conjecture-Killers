import argparse
import ctypes as ct
import json
import os
from pathlib import Path
from time import perf_counter

class Census(ct.Structure):
    _fields_=[(k, ct.c_ulonglong) for k in ('visits','complete','budget','lengths','rootForbidden')]+[
        ('adj',ct.c_ulonglong*64),('degree',ct.c_int*64)]+[
        (k,ct.c_int) for k in ('n','seed','triangle','stopped')]+[('witness',ct.c_int*128)]

def test(n,seed,triangle,forbidden,mask,budget):
    start=perf_counter()
    library=os.environ.get('ERDOS_ROOT_CENSUS_VERSION','seed')
    dll=ct.CDLL(str(Path(__file__).with_name('2026-11-28_root_'+library+'.dll')))
    dll.census.argtypes=[ct.POINTER(Census)]
    state=Census(n=n,seed=seed,triangle=triangle,rootForbidden=sum(1<<d for d in forbidden),
                 lengths=sum(1<<d for d in mask), budget=budget)
    dll.census(state)
    return {'n':n,'seed':seed,'triangle':triangle,'rootForbidden':forbidden,
            'forbidden':mask,'visits':state.visits,'complete':state.complete,
            'exhausted':not state.stopped,'seconds':round(perf_counter()-start,3),
            'witness': [divmod(x,64) for x in state.witness if x] if state.complete else None}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('order',type=int)
    p.add_argument('--seed',type=int)
    p.add_argument('--triangle',action='store_true')
    p.add_argument('--all',action='store_true')
    p.add_argument('--even-anchors',action='store_true',help='Use only the smaller rooted-order induction')
    p.add_argument('--known-smaller-root',action='store_true')
    p.add_argument('--mask',type=int,nargs='*',default=[4,8,16,32])
    p.add_argument('--root-forbid',type=int,nargs='*',default=[])
    p.add_argument('--hybrid',action='store_true',help='Use C32 checks for rings of size 33 and larger')
    p.add_argument('--budget',type=int,default=10**12)
    args=p.parse_args()
    if args.even_anchors:
        if args.order>61: raise ValueError('64-bit graph representation')
        cases=[]
        prior=[]
        for size in (6,10,18,34):
            if size<=args.order: cases.append((size,False,prior.copy()))
            prior.append(size)
    elif args.all:
        if args.order>49: raise ValueError('Anchored reduction uses cubic theorem through 48 vertices')
        cases=[]
        prior=[]
        if args.known_smaller_root:
            for seed in (6,10,18,34):
                if seed<=args.order: cases.append((seed, True, prior.copy()))
                prior.append(seed)
        else:
            cases.append((3,False,[]))
        prior=[3]
        for seed in (5,9,17,33):
            if seed<=args.order: cases.append((seed,False,prior.copy()))
            prior.append(seed)
    else:
        cases=[(args.seed or 1,args.triangle,args.root_forbid)]
    for seed,triangle,prior in cases:
        mask=([4,8,16,32] if seed>=33 else [4,8,16]) if args.hybrid else args.mask
        out=test(args.order,seed,triangle,prior,mask,args.budget)
        print(json.dumps(out),flush=True)

if __name__=='__main__':
    main()
