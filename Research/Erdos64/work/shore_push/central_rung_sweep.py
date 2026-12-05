"""Write physical cycles in an open even-rung scaffold and verify against literal edges."""
def sweep(n,p,q,length):
    if p>q:
        return [(1-side,i) for side,i in sweep(n,q,p,length)]
    h=q-p
    x,y=2*p+1,2*q+1
    def horizontal(result,side,a,b):
        step=1 if a<=b else -1
        result.extend((side,i) for i in range(a+step,b+step,step))
    if h==0:
        if length!=4:
            raise ValueError(length)
        return [(0,x),(0,x-1),(1,x-1),(1,x)]
    if length==2*h+2:
        a=x+1
        result=[(0,x)]
        horizontal(result,0,x,a)
        result.append((1,a))
        horizontal(result,1,a,y)
        return result
    for a in [2*i for i in range(p,-1,-1)]+[2*i for i in range(q+1,n)]:
        steps=length-(2+abs(x-a)+abs(y-a))
        if not 0<=steps<=h or steps%2:
            continue
        # In the central odd-to-odd interval only one passage is present.
        switch={x+1+2*i for i in range(steps)}
        result=[(0,x)]
        if a<x:
            horizontal(result,0,x,a)
            result.append((1,a))
            horizontal(result,1,a,x)
            side=1
            for i in range(x+1,y+1):
                result.append((side,i))
                if i in switch:
                    side=1-side
                    result.append((side,i))
        else:
            side=0
            for i in range(x+1,y+1):
                result.append((side,i))
                if i in switch:
                    side=1-side
                    result.append((side,i))
            horizontal(result,0,y,a)
            result.append((1,a))
            horizontal(result,1,a,y)
        return result
    raise ValueError((n,p,q,length))


def verify(n,p,q,cycle,d):
    if len(cycle)!=d or len(set(cycle))!=d:
        return False
    extra={(0,2*p+1),(1,2*q+1)}
    for (side,i),(other,j) in zip(cycle,cycle[1:]+cycle[:1]):
        if not (0<=i<2*n and 0<=j<2*n):
            return False
        if side==other and abs(i-j)==1:
            continue
        if side!=other and i==j and i%2==0:
            continue
        if {(side,i),(other,j)}!=extra:
            return False
    return True


if __name__=='__main__':
    count=0
    for n in range(1,41):
        for p in range(n):
            for q in range(n):
                h=abs(p-q)
                menu=[4] if h<=1 else range(2*h+2,2*n+1,2)
                for d in menu:
                    assert verify(n,p,q,sweep(n,p,q,d),d),(n,p,q,d)
                    count+=1
    print('literal cycles verified',count,'all ordered sockets, all orders n=1..40')
