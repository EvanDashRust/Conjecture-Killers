from itertools import combinations_with_replacement

# vertices represented by name, real cubic degree, keep/drop/release prices
non=[('A',1,12,12,12),('X',1,9,9,9),('A',2,12,12,12),('X',2,6,6,6),('Z',3,0,0,0)]
own=[('V',1,12,6,0),('D',1,12,12,0),('V',2,12,0,0)]

def join(letter,children,top=False):
    c,deg,p0,p1,p2=letter
    short=deg-len(children)-(not top)
    if short<0:return
    shift=(8 if c=='Z' else 1 if c=='X' else -4)+3*short
    # r distance to the nonroot owner or -1 if absent, b and d incidence counts
    r,b,d,l,free,pending=-1,0,0,0,0,0
    vals=[]
    for z in children:
        ri,bi,di,li,fi,oi=z[:6]
        if ri>=0:
            assert r==-1
            r=min(7,ri+1)
        b+=bi;d+=di;l+=li
    if top:
        assert r>=1
        if r in (2,6):return
    if c in 'VD':
        if not top:
            assert r==-1
            r=0
        b+=deg==1;d+=c=='D'
    # free and owner tips reachable upward, bit by distance
    free=int(c in 'AD')
    pending=int(c in 'VD')
    gain=0
    for z in children:
        fi,oi=z[4:6]
        if (free&2 and oi&1) or (pending&2 and fi&1) or (free&1 and oi&2) or (pending&1 and fi&2):
            gain=1
        free|=(fi&1)<<1
        pending|=(oi&1)<<1
    if gain:l+=1;free=pending=0
    for p,i in zip((p0,p1,p2),(6,9,12)):
        base=sum(z[i] for z in children)
        free_price=sum(z[i+1] for z in children)
        inc=max(0,free_price-12,max([p+z[i+2] for z in children],default=0))
        vals.extend((base+inc+shift,max(0,p-inc),max(-12,free_price-12-inc)))
    word=c+str(deg)+('('+','.join(z[-1] for z in children)+')' if children else '')
    if top:return (b,d,l,vals[0],vals[3],vals[6],word)
    return (r,b,d,l,free,pending,*vals,word)

def weaker(x,y):
    if x[4]&~y[4] or x[5]&~y[5]:return False
    for i in (6,9,12):
        a,b=x[i],y[i]
        if a>b or a+x[i+1]>b+y[i+1] or a+x[i+2]>b+y[i+2]:return False
    return True

def insert(T,x):
    if x is None:return
    k=x[:4]
    row=T.setdefault(k,[])
    if any(weaker(y,x) for y in row):return
    row[:]=[y for y in row if not weaker(x,y)]
    row.append(x)
    return True
def flatten(T):
    return [x for cells in T.values() for x in cells]
def certify(arr, rows, full):
    checked=[0,0,0]
    for arity in (0,1,2):
        for kids in combinations_with_replacement(arr,arity):
            for c in non+own:
                if c[1]<=arity:continue
                w=join(c,kids)
                i=int(c in own)
                pool=rows if i else arr
                assert any(y[:4]==w[:4] and weaker(y,w) for y in pool)
                checked[i]+=1
    bytype={}
    for y in rows:bytype.setdefault(y[:4],[]).append(y)
    for row in rows:
        for other in [()]+[(a,) for a in arr]:
            kids=(row,*other)
            for c in non:
                if c[1]<=len(kids):continue
                w=join(c,kids)
                assert any(weaker(y,w) for y in bytype[w[:4]])
                checked[1]+=1
            for c in own:
                if c[1]<len(kids):continue
                w=join(c,kids,True)
                if not w:continue
                assert any(all(a<=b for a,b in zip(y[3:6],w[3:6])) for y in full[w[:3]])
                checked[2]+=1
    print('Explicit closure checks (ownerless, one-owner, whole)',*checked)

def make():
    zero={}
    for step in range(99):
        n=0
        arr=flatten(zero)
        for c in non:
            for j in range(c[1]):
                for kids in combinations_with_replacement(arr,j):
                    if insert(zero,join(c,kids)):n+=1
        if not n:break
    else:raise AssertionError
    print('zero',len(arr),flush=True)
    one={}
    for c in own:
        for j in range(c[1]):
            for kids in combinations_with_replacement(arr,j):
                insert(one,join(c,kids))
    done=set()
    for step in range(99):
        n=0
        rows=flatten(one)
        for k in rows:
            if k in done:continue
            done.add(k)
            for c in non:
                for j in range(c[1]-1):
                    for kids in combinations_with_replacement(arr,j):
                        if insert(one,join(c,(k,*kids))):n+=1
        if not n:break
    else:raise AssertionError
    print('one',len(rows),len(done),flush=True)
    full={}
    for k in rows:
        for c in own:
            for j in range(c[1]):
                for kids in combinations_with_replacement(arr,j):
                    x=join(c,(k,*kids),True)
                    if not x:continue
                    row=full.setdefault(x[:3],[])
                    if any(all(u<=v for u,v in zip(y[3:6],x[3:6])) for y in row):continue
                    row[:]=[y for y in row if any(u>v for u,v in zip(x[3:6],y[3:6]))]
                    row.append(x)
    certify(arr,rows,full)
    return full
def examine(full):
    for k,row in sorted(full.items()):print(k,[(r[3:6]) for r in row])
    pairs=0
    for x,y in combinations_with_replacement(flatten(full),2):
        b=x[0]+y[0]; d=min(2,x[1]+y[1]); l=x[2]+y[2]
        add=(3 if b>=2 else 0)*2**d
        g=min(2,max(0,l-1))
        goal=-6+5*d-7*max(0,2-b)-4*g
        attained=max(x[3]+y[3],x[4]+y[4]+24,x[5]+y[5]+24+add)
        pairs+=1
        assert goal<=attained
        if goal>attained:
            print('FAIL',x,y,'target',goal,'have',attained,'g',g)
    print('Whole pairs with no deficiency',pairs)
if __name__=='__main__':
    assert __debug__
    examine(make())
