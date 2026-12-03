"""Search for balanced simple dyadic cycles in the free class-two Haar graph.

The integer Heisenberg multiplication has third coordinate k+w+i*v.
The generators are X=(1,0,0) and Y=(0,1,0). Odd steps right-multiply
by inverses. A path whose distinct same-color vertices either differ in
horizontal position in a width-m box or differ by central exponent less
than m stays simple in every class-two quotient with commutator order ≥m.
"""
from itertools import combinations

def moves(p):
    x,y,z,t=p
    s=1-2*t
    return [(x,y,z,1-t),(x+s,y,z,1-t),(x,y+s,z+x*s,1-t)]

def obstacle(path):
    radii=[]
    for a,b in combinations(path,2):
        if a[3]!=b[3]:continue
        x,y,z=[abs(a[i]-b[i]) for i in range(3)]
        radii.append(max(x,y) if x or y else z)
    return max(radii)

def search(length,width):
    start=(0,0,0,0)
    # Fixed center edge is sufficient for a positive witness.
    def visit(path):
        if len(path)==length:
            if start in moves(path[-1]):return path
            return
        for q in moves(path[-1]):
            if q in path:continue
            def allowed(v):
                if q[3]!=v[3]:return True
                dx=abs(q[0]-v[0]);dy=abs(q[1]-v[1]);dz=abs(q[2]-v[2])
                return (max(dx,dy) if dx or dy else dz)<=width
            if not all(allowed(v) for v in path):continue
            ret=visit(path+[q])
            if ret:return ret
    return visit([start,moves(start)[0]])

if __name__=='__main__':
    for n in [4,8,16,32]:
        for width in [1,2,3,4]:
            c=search(n,width)
            print(n,width,c,flush=True)
            if c:break
