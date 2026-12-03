"""Exhaust connected three-port graphs with the other two ports at distance at least nine from a chosen port."""
import ctypes as ct
from pathlib import Path
import subprocess
import sys
from time import perf_counter

from two_root_seed import Census

BASE=Path(__file__).parent


class State(ct.Structure):
    _fields_=Census._fields_+[('depth',ct.c_int*64),('minDistance',ct.c_int),('ports',ct.c_int)]


def build():
    src=(BASE/'three_poles.c').read_text()
    src=src.replace('int witness[128];','int witness[128], depth[64], minDistance, ports;')
    src=src.replace('for(int i=0;i<remaining;++i) toggle(s,active,known+i,1);',
                    'for(int i=0;i<remaining;++i){s->depth[known+i]=s->depth[active]+1;toggle(s,active,known+i,1);}')
    src=src.replace('if(active && s->secondRoot<2 && s->degree[active]<=2)',
                    'if(active && s->depth[active]>=s->minDistance && s->secondRoot<s->ports-1 && s->degree[active]<=2)')
    src=src.replace('s->secondRoot==2', 's->secondRoot==s->ports-1')
    src=src.replace('while(active<known && s->degree[active]==target(s,active))',
                    'if(s->ports>1 && s->depth[known-1]<s->minDistance && s->n-known<s->minDistance-s->depth[known-1]+s->ports-2)return;\n    while(active<known && s->degree[active]==target(s,active))')
    helper=BASE/'spaced_multi_poles.c';helper.write_text(src)
    tool=Path(subprocess.check_output(['lean','--print-prefix'],text=True).strip())
    subprocess.run([str(tool/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld','-B'+str(tool/'lib'),
                    '-L'+str(tool/'lib'),str(helper),'-o',str(helper.with_suffix('.dll'))],check=True)


def run(n,d,ports):
    dll=ct.CDLL(str(BASE/'spaced_multi_poles.dll'))
    dll.census.argtypes=[ct.POINTER(State)]
    state=State(n=n,seed=1,budget=10**12,lengths=(1<<4)|(1<<8)|(1<<16)|(1<<32),minDistance=d,ports=ports)
    start=perf_counter();dll.census(state)
    print(n,d,ports,state.visits,state.complete,not state.stopped,round(perf_counter()-start,3),flush=True)


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('orders',nargs='+',type=int)
    parser.add_argument('--distance',type=int,default=9);parser.add_argument('--ports',type=int,default=3)
    args=parser.parse_args()
    if not (BASE/'spaced_multi_poles.dll').exists():build()
    for n in args.orders:run(n,args.distance,args.ports)
