"""Recreate the 620-vertex Foster and the 380/372-vertex Exoo–Kolokolnikov bases."""
from f6_mark import HERE

def save(name,n,edges):
    es={tuple(sorted(e)) for e in edges}
    assert len(es)==3*n//2
    bits=[int((i,j) in es) for j in range(n) for i in range(j)]
    bits += [0]*(-len(bits)%6)
    data=bytes([126,63+(n>>12),63+(n>>6)%64,63+n%64]+[
        63+sum(bits[i+k]<<(5-k) for k in range(6)) for i in range(0,len(bits),6)])
    (HERE/name).write_bytes(data+b'\n')

def sextet():
    chords=[145,-290,-34,292,-212,-145,-232,-70,34,-270,306,290,212,-175,232,-292,-306,70,175,270]
    save('n620_k3_g15.g6',620,[(i,(i+k)%620) for i in range(620) for k in [1,chords[i%20]]])

def moore():
    perm=list(range(190))
    def swap(u,v):
        if u>=190:return
        perm[u],perm[v]=perm[v],perm[u]
        for side in [2,3]:swap(2*u+side,2*v+side)
    for i in [12,10,5,4]:swap(2*i+2,2*i+3)
    swap(2,3);swap(1,2)
    leaves=[];unused=set(range(94,190))
    while unused:
        u=min(unused);cycle=[]
        while u in unused:
            unused.remove(u);cycle.append(u);u=perm[u]
        assert len(cycle)==12;leaves.append(cycle)
    spec=[(0,6,0,1),(4,1,7,0),(3,3,3,4),(5,3,6,10),
          (1,9,7,7),(2,7,6,9),(2,0,5,4),(1,10,4,6)]
    edges=[]
    for off in [0,190]:
        edges.extend((off,off+i) for i in [1,2,3])
        edges.extend((off+i,off+2*i+j) for i in range(1,94) for j in [2,3])
    for a,(b,i,c,j) in enumerate(spec):
        for row,k in [(b,i),(c,j)]:
            edges.extend((v,190+leaves[row][(t+k)%12]) for t,v in enumerate(leaves[a]))
    save('n380_k3_g14.g6',380,edges)
    rest=list(range(4,190))+list(range(194,380));new={v:i for i,v in enumerate(rest)}
    extra=[(4,197),(5,196),(6,199),(7,198),(8,195),(9,194)]
    save('n372_k3_g14.g6',372,[(new[u],new[v]) for u,v in edges+extra if u in new and v in new])

if __name__=='__main__':
    sextet();moore()
