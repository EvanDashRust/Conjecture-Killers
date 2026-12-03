"""Small dyadic cycles in exceptional cyclic lamp actions."""
def find(power,order,period,twist,want=16,wx=100,wh=100):
    def canonical(x,j,t):
        if period:
            d,j=divmod(j,period);x+=d*twist
        return (x%order if order else x),j,t
    def steps(v):
        x,j,t=v;s=1-2*t
        multiplier=(-1 if j%2 else 1) if power==-1 else pow(power,j,order)
        return [canonical(x,j,1-t),canonical(x+s*multiplier,j,1-t),canonical(x,j+s,1-t)]
    origin=(0,0,0)
    def visit(path,word):
        for label,v in enumerate(steps(path[-1])):
            if len(path)==want:
                if v==origin:return word+[label],path
            elif v not in path and all(abs(v[0]-x)<=wx and abs(v[1]-j)<=wh for x,j,t in path if t==v[2]):
                hit=visit(path+[v],word+[label])
                if hit:return hit
    return visit([origin],[])

if __name__=='__main__':
    for k,s in [(-1,0),(2,5),(3,5)]:
        for n in [4,8,16]:
            ans=find(k,s,0,0,n,2 if k==-1 else 5,2)
            print(k,s,n,ans)
