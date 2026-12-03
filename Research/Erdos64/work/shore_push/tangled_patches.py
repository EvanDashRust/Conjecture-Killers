"""Cyclic bipartite patches of deficiency 6 or 7 in a punctured cubic pole."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json
import os
import subprocess
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/'constructions'))
from fused import code_graph, dyadic, paths


def nauty():
    if os.name == 'nt':
        home='/tmp/erdos64-reviewer/tool/usr'
        cmd=['wsl.exe','-d','TheoremFactory-Checker','--','env',
             f'LD_LIBRARY_PATH={home}/lib/x86_64-linux-gnu:{home}/lib',home+'/bin/nauty-geng']
    else:
        cmd=[os.environ.get('ERDOS_NAUTY_BIN','nauty-geng')]
    return cmd


def generators():
    cmd=nauty()
    for d in (6,7):
        for n in range(d, 15, 2):
            edges=(3*n-d)//2
            for raw in subprocess.check_output(cmd+['-q','-cbf','-d2','-D3',
                                                    str(n),f'{edges}:{edges}']).splitlines():
                g=code_graph(raw.decode())
                if dyadic(g) is None:
                    yield raw.decode(),g


def cap(g, pair):
    h=[set(row) for row in g]
    x=len(h)
    h.append(set(pair))
    for v in pair:
        h[v].add(x)
    return h


def check(base, code):
    low=[v for v,nb in enumerate(base) if len(nb)==2]
    for r in range(max(3,len(low)-3),5):
        for marked in combinations(low,r):
            for i,j in combinations(marked,2):
                others=tuple(v for v in marked if v not in (i,j))
                if r==4 and (i,j)>others:
                    continue
                g=cap(base,(i,j))
                if r==4:
                    g=cap(g,others)
                tips=tuple(v for v in low if v not in marked)+(others if r==3 else ())
                yield g,tips,dict(code=code,old=marked,pair=(i,j))


def small_replacements():
    base=here.parent/'constructions'
    codes = [line.split()[1] for line in (base/'blocks.g6').read_text().splitlines()
             if line.startswith('3 ')] + (base/'pruned15.g6').read_text().splitlines()
    for code in codes:
        g=code_graph(code)
        assert not dyadic(g)
        yield code,g
    for n in range(3,8):
        if n in (4,):continue
        yield f'C{n}',[{(v-1)%n,(v+1)%n} for v in range(n)]
    for n in range(2,6):
        yield f'P{n}',[{w for w in (v-1,v+1) if 0<=w<n} for v in range(n)]


def profiles(g,tips):
    return {(u,v):paths(g,u,v)[0] for u in tips for v in tips if u!=v}


def pair_paths(g,s,t,blocked=0):
    if blocked&(1<<s|1<<t):
        return
    def visit(x,mask):
        if x==t:
            yield mask
        else:
            for y in g[x]:
                if not (mask|blocked)>>y&1:
                    yield from visit(y,mask|1<<y)
    yield from visit(s,1<<s)


def double_profile(g,a,b,c,d):
    result=0
    for used in pair_paths(g,a,b):
        for other in pair_paths(g,c,d,used):
            result|=1<<(used.bit_count()+other.bit_count()-2)
    return result


def exhaustive_reps(max_n):
    reps=[]
    for n in range(2,max_n+1):
        for raw in subprocess.check_output(nauty()+['-q','-cf','-d1','-D3',str(n)]).splitlines():
            name=raw.decode()
            h=code_graph(name)
            if dyadic(h):continue
            low=tuple(x for x,row in enumerate(h) if len(row)<3)
            if sum(3-len(row) for row in h)>6:continue
            reps.append((name,h,low,profiles(h,low)))
    return reps


def full_replace(g,tips,outside_def,reps):
    original=profiles(g,tips)
    originals={}
    for name,h,low,menu in reps:
        if len(h)>=len(g):continue
        for b in range(min(4,len(tips),len(low)),1,-1):
            for use in combinations(low,b):
                deg=[len(row)+int(v in use) for v,row in enumerate(h)]
                if min(deg)<2 or sum(x==2 for x in deg)+len(tips)-b+outside_def>2:
                    continue
                for order in permutations(tips,b):
                    if any(menu[u,v]&~original[x,y] for (u,x),(v,y) in
                           combinations(zip(use,order),2)):
                        continue
                    if b==4:
                        for i,j,k in ((1,2,3),(2,1,3),(3,1,2)):
                            idx=tuple(order[z] for z in (0,i,j,k))
                            if idx not in originals:
                                originals[idx]=double_profile(g,*idx)
                            if double_profile(h,use[0],use[i],use[j],use[k])&~originals[idx]:
                                break
                        else:
                            return dict(name=name,use=use,order=order)
                    else:
                        return dict(name=name,use=use,order=order)


def four():
    reps=exhaustive_reps(9)
    print('candidate graphs',len(reps),flush=True)
    source=json.loads((here/'tangled_patches.json').read_text())
    result=[]; counts=Counter()
    for case in source['misses']:
        code=case['code']
        g=cap(code_graph(code),case['pair'])
        tips=case['tips']
        assert len(tips)==4 and len(case['old'])==3
        result_one=[]
        for include_t in (False,True):
            if include_t:
                g=cap(g,(tips[-1],))
                tips=tips[:-1]+[len(g)-1]
            rep=full_replace(g,tips,int(not include_t),reps)
            result_one.append(rep)
        counts[code,tuple(bool(x) for x in result_one)]+=1
        result.append(dict(case=case,rep=result_one))
    print('four-tip projection',dict(counts))
    (here/'tangled_four.json').write_text(json.dumps(result,indent=1))


def replacement(g,tips,oldcount,reps):
    original=profiles(g,tips)
    for name,h,low,menu in reps:
        if len(h)>=len(g):continue
        for b in range(min(3,len(tips),len(low)),1,-1):
            # A simple cycle visits a patch with at most three links at most once.
            for use in combinations(low,b):
                deg=[len(row)+int(v in use) for v,row in enumerate(h)]
                if min(deg)<2 or sum(x==2 for x in deg)+len(tips)-b+(4-oldcount)>2:
                    continue
                for order in permutations(tips,b):
                    if all(menu[u,v]&~original[x,y]==0
                           for (u,x),(v,y) in combinations(zip(use,order),2)):
                        return dict(name=name,use=use,order=order)


def run():
    counts=Counter(); misses=[]; patches=[]; examples={}
    reps=[]
    for name,h in small_replacements():
        low=tuple(v for v,row in enumerate(h) if len(row)<3)
        reps.append((name,h,low,profiles(h,low)))
    for code,base in generators():
        patches.append(code)
        for g,tips,config in check(base,code):
            key=(code,len(config['old']))
            if dyadic(g):
                counts[key+('cycle',)]+=1
                continue
            rep=replacement(g,tips,len(config['old']),reps)
            if rep:
                counts[key+('replaced',)]+=1
                examples[str(key)]=dict(config=config,replacement=rep)
            else:
                counts[key+('open',)]+=1
                misses.append(dict(**config,tips=tips))
    print('shapes',[(code,len(code_graph(code))) for code in patches])
    print('counts',dict(counts),'misses',len(misses))
    (here/'tangled_patches.json').write_text(json.dumps(dict(shapes=patches,
          counts={str(k):v for k,v in counts.items()},misses=misses,examples=examples),indent=1))


if __name__=='__main__':
    if '--four' in sys.argv:four()
    else:run()
