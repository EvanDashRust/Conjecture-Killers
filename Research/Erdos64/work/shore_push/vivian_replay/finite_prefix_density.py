"""Certify freely reduced words through half the desired girth in SL(2,p)."""
def product(x,y,p):
    a,b,c,d=x
    e,f,g,h=y
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)

def check(p,r):
    generators=((1,2,0,1),(1,-2,0,1),(1,0,2,1),(1,0,-2,1))
    identity=(1,0,0,1)
    seen={identity}
    layer=[(identity,None)]
    for k in range(1,r+1):
        new=[]
        for matrix,last in layer:
            for j,g in enumerate(generators):
                if last is not None and j==(last^1):continue
                reached=product(matrix,g,p)
                assert reached not in seen
                seen.add(reached);new.append((reached,j))
        layer=new
    assert len(seen)==2*3**r-1
    print(f'p={p} radius={r} distinct_reduced_words={len(seen)} certified_girth_at_least={2*r+1}')

if __name__=='__main__':
    check(11,4);check(31,6);check(251,8)
