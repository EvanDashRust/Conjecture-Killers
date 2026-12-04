"""Generate two cubic hosts and their staircase witnesses. Uses only Python's standard library."""
from gzip import compress
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE34 = [3,14,27,18,31,6,13,20,25,32,15,10,19,2,7,22,29,0,11,4,21,28,33,
          12,23,8,17,26,1,30,5,16,9,24]
SHEET_SHIFTS = [4,1,4,3,2,1,3,1,3,2,2,1,2,3,0,4,2,3,0,3,2,2,1,1,1,1,4,4,4,0,3,4,3,3]


def crt(x, p, y, q):
    """The representative modulo pq reducing to x mod p and y mod q."""
    return x + p * (((y-x) * pow(p,-1,q)) % q)


def polygon(w, h, t):
    assert w>t and h>t
    corners = [(0,0), (w,0), (w,h-t)]
    for j in range(1,t+1):
        corners.extend([(w-j,h-t+j-1),(w-j,h-t+j)])
    return corners+[(0,h)]


def lift_polygon(pi, ell, slope, w, h, t):
    n=len(pi)
    modulus=n//ell
    inverse=pow(slope,-1,modulus)
    corners=polygon(w,h,t)
    # Reject any origin whose needed physical intervals would cross a missing wrap.
    for origin, image in enumerate(pi):
        def feet(i,j):
            return ((origin+ell*(i+inverse*j))%n,(image+ell*(slope*i+j))%n)
        walk=[]
        for (i,j),(k,l) in zip(corners,corners[1:]+corners[:1]):
            x,y=feet(i,j)
            u,v=feet(k,l)
            if pi[x]!=y or pi[u]!=v:
                break
            if j==l:
                if u-x!=ell*(k-i): break
                start,end=x,u
            else:
                if v-y!=ell*(l-j): break
                start,end=n+y,n+v
            step=1 if end>start else -1
            walk.extend(range(start,end+step,step))
        else:
            if len(walk)==len(set(walk)):
                return origin,walk
    raise AssertionError('No uncut simple placement of the polygon')


def write_edges(name, n, pi):
    # Every edge of the doubled host is a separate row in this lossless encoding.
    last=(0,0)
    rows=['# delta(u) delta(v), from (0,0); undirected vertex IDs start at 0']
    def emit(u,v):
        nonlocal last
        rows.append(f'{u-last[0]} {v-last[1]}')
        last=(u,v)
    for off in (0,2*n):
        for rail in (0,n):
            for i in range(n-1): emit(off+rail+i,off+rail+i+1)
        for i,y in enumerate(pi): emit(off+i,off+n+y)
        emit(off+n-1,off+2*n-1)
    emit(0,2*n)
    emit(n,3*n)
    data=('\n'.join(rows)+'\n').encode('ascii')
    (HERE/(name+'.edges.gz')).write_bytes(compress(data,mtime=0))


def generate(name,tau,a,b,w,h,t):
    ell=len(tau); modulus=a*b; n=ell*modulus
    slope=crt(1,a,b-1,b)
    assert sorted(tau)==list(range(ell))
    pi=[crt(tau[i%ell],ell,(slope*i)%modulus,modulus) for i in range(n)]
    assert sorted(pi)==list(range(n))
    origin,walk=lift_polygon(pi,ell,slope,w,h,t)
    write_edges(name,n,pi)
    spec=dict(name=name,rail_sites=n,base=tau,plus_modulus=a,minus_modulus=b,
              width=w,height=h,stair_steps=t,origin=origin,cycle=walk)
    (HERE/(name+'.json')).write_text(json.dumps(spec,separators=(',',':'))+'\n',encoding='ascii')
    print(name,'rail sites',n,'host vertices',4*n,'cycle',len(walk),'matching edges',4+2*t)


if __name__=='__main__':
    generate('scrambled_shore_34',BASE34,19,25,7,8,0)
    generate('reflected_shore_16',[i^3 for i in range(16)],19,27,15,16,14)
    tau=[BASE34[i%34]+34*((i//34+SHEET_SHIFTS[i%34])%5) for i in range(170)]
    generate('lifted_shore_170',tau,19,27,1,2,0)
