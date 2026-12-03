"""Independent local obstruction enumeration for the length-three K_{4,4} subdivision."""
import json
from pathlib import Path
from collections import Counter
from itertools import combinations

POW=(4,8,16)
BASE=Path(__file__).parent


def network(a,b):
    row=[f'r{i}' for i in range(a)];col=[f'c{j}' for j in range(b)]
    x=[[f'x{i}{j}' for j in range(b)]for i in range(a)];y=[[f'y{i}{j}' for j in range(b)]for i in range(a)]
    g={s:set() for s in row+col+sum(x,[])+sum(y,[])}
    for i in range(a):
        for j in range(b):
            for u,v in zip((row[i],x[i][j],y[i][j]),(x[i][j],y[i][j],col[j])):g[u].add(v);g[v].add(u)
    return g


def walk(g,start,finish,length):
    def search(v,left,seen):
        if not left:return [v] if v==finish else None
        if v==finish:return None
        for w in g[v]:
            if w in seen:continue
            route=search(w,left-1,seen|{w})
            if route:return [v]+route
        return None
    return search(start,length,{start})


def obstruction(g,op):
    u,v,j=op
    for p in POW:
        path=walk(g,u,v,p-j)
        if path is not None:return p,path


def insert(g,op,mark):
    out={k:set(v) for k,v in g.items()};u,v,j=op
    if j==1:out[u].add(v);out[v].add(u)
    else:out[u].add(mark);out[v].add(mark);out[mark]={u,v}
    return out


def candidates(g,port):
    for k in g:
        if k==port:continue
        if k not in g[port]:yield (port,k,1)
        if k[0] in 'xy':yield (port,k,2)


def run():
    core=network(4,4);x0='x00';y0='y00';records={};same=[]
    for u,v in combinations([w for w in core if w[0] in 'xy'],2):
        if u[0]==v[0]:
            cert=obstruction(core,(u,v,2));assert cert
            same.append((u,v,*cert))
    valid={q:[op for op in candidates(core,q) if not obstruction(core,op)] for q in (x0,y0)}
    survivors=[];blocked=[];partner=[]
    for xop in valid[x0]:
        g=insert(core,xop,'outside0')
        for yop in valid[y0]:
            if xop==(x0,y0,2) or yop==(y0,x0,2):
                survivors.append((xop,yop,'one common outside vertex'));continue
            cert=obstruction(g,yop)
            if cert:blocked.append((xop,yop,*cert));continue
            if xop[2]==1 and xop[1]=='c0' and yop[2]==2 and yop[1][0]=='x' and yop[1][2]=='0' and yop[1]!='x00':target='y'+yop[1][1:]
            elif yop[2]==1 and yop[1]=='r0' and xop[2]==2 and xop[1][0]=='y' and xop[1][1]=='0' and xop[1]!='y00':target='x'+xop[1][1:]
            else:raise AssertionError((xop,yop))
            gg=insert(g,yop,'outside1');survivors.append((xop,yop,target))
            for repair in candidates(core,target):
                cert=obstruction(gg,repair);assert cert,(xop,yop,repair)
                partner.append((xop,yop,repair,*cert))
    records.update(single=valid,same_color=same,pair_blocked=blocked,pair_allowed=survivors,partner_blocked=partner)
    print('single', {p:len(a) for p,a in valid.items()},'same-side pairs',len(same),'double survivors',len(survivors),'blocked',len(blocked),'partner blocked',len(partner))
    for item in survivors:print(item)
    (BASE/'grid_expansion_certificates.json').write_text(json.dumps(records)+'\n')


if __name__=='__main__':run()
