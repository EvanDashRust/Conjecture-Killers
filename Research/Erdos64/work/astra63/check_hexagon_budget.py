"""Integer checks for hexagon_budget.md. No numerical optimizer is needed."""
from math import comb

# Each tuple is multiplied by (1,a,b,ab,C(a,2),C(b,2),X,X^2,aX,bX,
#                               C(a,3),C(b,3),C(a,2)b,C(b,2)a).
COEFF=(4301,-2203,-1523,600,916,382,-425,-58,143,70,-272,-48,-154,-96)

def lower25():
    u=25;y=u+6
    checks=0
    tight=[]
    for a in range(7):
        for b in range(7):
            k=a+b
            for s in range(max(1,b),u-6+b+1):
                if k<3 or (s-k)%2 or 3*s-k>2*(u-a):continue
                if k==3 and s not in (1,3,7):continue
                if k==4 and s>14:continue
                X=y-2*(s+a)
                z=(1,a,b,a*b,comb(a,2),comb(b,2),X,X*X,a*X,b*X,
                   comb(a,3),comb(b,3),comb(a,2)*b,comb(b,2)*a)
                gap=10*X**3-sum(i*j for i,j in zip(COEFF,z,strict=True))
                assert gap>=0
                checks+=1
                if not gap:tight.append((a,b,s))
    assert max(COEFF[-4:])<0
    totals=(63,192,192,576,240,240,-y,64*y-y*y,-192,-192,160,160,720,720)
    bound=10*y**3+sum(i*j for i,j in zip(COEFF,totals,strict=True))
    assert bound==192346 and bound>3840*50
    print('u=25 polynomial cases',checks,'tight',tight)
    print('3840 times L at least',bound,'so L at least',-(-bound//3840))

def larger():
    print('u y Xmin main-cutoff numerator L-lower L-upper')
    for y in range(32,38):
        u=y-6
        low=y-2*((2*u+18)//3)
        cutoff=low+(2 if y in (32,33) else 0)
        r=-(y%2);s=r+2
        choices=[]
        for a in range(7):
            for b in range(7):
                for m in range(y+1):
                    if 3*m-2*a-b>2*u or (m-b)%2:continue
                    X=y-2*m
                    assert X>=low
                    if X<cutoff:
                        choices.append((a,b))
                    else:
                        assert (X-cutoff)*(X-r)*(X-s)>=0
        assert choices==({32:[(6,5)],33:[(6,6)]}.get(y,[]))
        value=(y**3+(cutoff+r+s)*(64*y-y*y)+(cutoff*r+cutoff*s+r*s)*y
               +63*cutoff*r*s+(low-cutoff)*(low-r)*(low-s))
        upper=2*u+(u-6)//5
        if u==26:upper=2*u+11//3
        assert value>384*upper
        print(u,y,low,cutoff,value,-(-value//384),upper)

def small_theta():
    print('theta ranges for u up to 25')
    for u in range(18,26):
        maxgap=None
        for h in range(11):
            for J in range(3*h//2+1):
                if 4*h-J>u:continue
                if h<=8 and J>max(0,h-1):continue
                if h>=9 and J>h:continue
                assert h<=8
                for z in range(3*h-2*J+1):
                    # z is the number of unshared arms with no outside hexagon.
                    if 4*h-J-z>u-6:continue
                    if h==0:
                        gap=0
                    else:
                        components=h-J
                        if J-z<3:continue
                        assert h<=7 and components in (1,2)
                        if components==2:assert h<=6
                        single=3*h-2*J-z
                        # Each outside hexagon uses at most one such arm
                        # from each tree. It contributes at least 1/6 extra.
                        gap=2*(J-z)-(-(-single//components))
                        assert gap<6
                    maxgap=gap if maxgap is None else max(maxgap,gap)
        print('u',u,'upper on six times excess in nontrivial cases',maxgap)

if __name__=='__main__':
    assert __debug__
    lower25()
    larger()
    small_theta()
    print('PASS. Arithmetic checks only.')
