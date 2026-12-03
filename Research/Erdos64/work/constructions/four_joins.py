"""Search all three/four boundary connections between pairs of four-poles."""
from collections import Counter
from fused import HERE,code_graph,active_ports
from two_blocks import profile,run
from time import perf_counter

if __name__=='__main__':
    import sys
    bound=int(sys.argv[1])
    lib=[]
    for file in [HERE/'blocks.g6']+[HERE/f'blocks{n}.g6' for n in range(11,bound+1)]:
        for line in file.read_text().splitlines():
            p,code=line.split()
            if p!='4':continue
            adj=code_graph(code)
            ps=active_ports(adj)
            lib.append((code,adj,ps,profile(adj,ps)))
    stats=Counter();wins=[]
    start=perf_counter()
    print('blocks',len(lib),flush=True)
    for i,g in enumerate(lib):
        for h in lib[i:]:run(g,h,stats,wins,2)
        if i%25==0:print(i,stats,len(wins),round(perf_counter()-start,2),flush=True)
    print('done',stats,'wins',len(wins),flush=True)
