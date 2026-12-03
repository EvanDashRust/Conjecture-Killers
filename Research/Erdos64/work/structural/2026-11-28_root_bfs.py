from argparse import ArgumentParser
from ctypes import CDLL, POINTER, Structure, c_int, c_ulonglong
from pathlib import Path
from time import perf_counter

class Census(Structure):
    _fields_ = [('visits',c_ulonglong),('assignments',c_ulonglong),('complete',c_ulonglong),
                ('cuts',c_ulonglong*6),('budget',c_ulonglong),('adj',c_ulonglong*64),
                ('degree',c_int*64),('n',c_int),('mask',c_int),('stopped',c_int),
                ('witness',c_int*128)]

def main():
    parser=ArgumentParser()
    parser.add_argument('orders', type=int, nargs='+')
    parser.add_argument('--budget',type=int,default=100_000_000)
    parser.add_argument('--mask',type=int,default=4+8+16+32)
    args=parser.parse_args()
    dll=CDLL(str(Path(__file__).with_suffix('.dll')))
    dll.census.argtypes=[POINTER(Census)]
    for n in args.orders:
        state=Census(n=n, mask=args.mask, budget=args.budget)
        start=perf_counter()
        dll.census(state)
        print(n, 'visits',state.visits, 'completed graphs',state.complete,'exhausted',not state.stopped,
              'seconds',round(perf_counter()-start,3),'pruned',list(state.cuts),flush=True)
        if state.complete:
            print('example', [divmod(x,64) for x in state.witness if x],flush=True)

if __name__=='__main__':
    main()
