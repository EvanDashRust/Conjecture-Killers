"""Enumerate minimal one-deficit graphs, bounded by order and excess over cubic."""
from pathlib import Path
import argparse
import ctypes as ct
import json
import subprocess
from time import perf_counter


root = Path(__file__).resolve().parent
struct = root.parent / 'structural'


def build():
    source = (struct / '2026-11-28_root_seed.c').read_text(encoding='utf-8')
    source = source.replace('n, seed, triangle, stopped;', 'n, seed, triangle, stopped, excess;')
    source = source.replace('static void vertices(Census *s,int active,int known);', '''
static int can_high(Census *s, int v) {
    if (!v || (s->adj[v] & 1)) return 0;
    for (bits b=s->adj[v]; b; b&=b-1) if (s->degree[idx(b)]>3) return 0;
    return 1;
}
static int excess_used(Census *s, int known) {
    int cost=0;
    for (int v=1;v<known;++v) if (s->degree[v]>3) cost+=s->degree[v]-3;
    return cost;
}
static void vertices(Census *s,int active,int known);''')
    source = source.replace('if(!remaining){', '''
    int target=s->degree[active]+remaining;
    int reserve=excess_used(s,known)+(target>3?target-3:0)-(s->degree[active]>3?s->degree[active]-3:0);
    if(reserve>s->excess) return;
    if(!remaining){''')
    source = source.replace('s->degree[v]<3 &&', '''(s->degree[v]<3 || (active && target<=3 && reserve<s->excess && can_high(s,v))) &&''')
    source = source.replace('while(active<known && s->degree[active]==(active?3:2)) ++active;', '')
    source = source.replace('neighbors(s,active,known,active+1,(active?3:2)-s->degree[active]);', '''
    int deg=s->degree[active],cost=excess_used(s,known);
    if(cost>s->excess) return;
    int lower=active?3:2,upper=lower;
    if(active && can_high(s,active)) upper=(deg>3?deg:3)+s->excess-cost;
    if(deg>lower) lower=deg;
    if(upper>s->n-1) upper=s->n-1;
    for(int target=lower;target<=upper;++target)
        neighbors(s,active,known,active+1,target-deg);''')
    (root/'balanced_root_census.c').write_text(source, encoding='utf-8')
    toolchain = Path(subprocess.check_output(['elan','which','lean'],cwd=root.parent/'mathlib4',text=True).strip()).parent.parent
    subprocess.run([str(toolchain/'bin'/'clang.exe'),'-O3','-shared','-fuse-ld=lld','-B'+str(toolchain/'lib'),
                    '-L'+str(toolchain/'lib'),str(root/'balanced_root_census.c'),'-o',str(root/'balanced_root_census.dll')],check=True)


class Census(ct.Structure):
    _fields_ = [(k,ct.c_ulonglong) for k in ('visits','complete','budget','lengths','rootForbidden')]+[
        ('adj',ct.c_ulonglong*64),('degree',ct.c_int*64)]+[(k,ct.c_int) for k in ('n','seed','triangle','stopped','excess')]+[('witness',ct.c_int*128)]


def run(n,excess,seed,prior,budget):
    dll=ct.CDLL(str(root/'balanced_root_census.dll'))
    dll.census.argtypes=[ct.POINTER(Census)]
    state=Census(n=n,seed=seed,excess=excess,budget=budget,lengths=sum(1<<l for l in (4,8,16,32)),
                 rootForbidden=sum(1<<l for l in prior))
    start=perf_counter()
    dll.census(state)
    answer=dict(n=n,excess=excess,seed=seed,nodes=state.visits,complete=state.complete,
                exhausted=not state.stopped,seconds=round(perf_counter()-start,3))
    print(json.dumps(answer),flush=True)
    return answer


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('n',type=int);p.add_argument('excess',type=int)
    p.add_argument('--build',action='store_true');p.add_argument('--seed',type=int)
    p.add_argument('--budget',type=int,default=10**10)
    args=p.parse_args()
    if args.build:build()
    seeds=[3,5,9,17,33]
    for i,seed in enumerate(seeds):
        if seed<=args.n and args.seed in (None,seed):
            run(args.n,args.excess,seed,seeds[:i],args.budget)
