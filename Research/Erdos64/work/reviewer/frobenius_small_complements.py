"""Integer norm sieve and explicit alternating words for small prime complements."""
from itertools import product
from math import gcd
from random import Random
from frobenius_alternating import cycle


def advance(v,letter,m,i):
    h,Z=v;t,d=letter
    X=list(Z)+[0]
    if t:
        X[(h if d==1 else h-i)%m]+=d
    return (h+d*(i if t else 1))%m,tuple(x-X[-1] for x in X[:-1])


def words(m,i,n,quota):
    zero=0,(0,)*(m-1)
    def iter_words(v,seen,W):
        a=len(W)%2
        for d in (1,-1):
            s=a,d;w=advance(v,s,m,i)
            if len(W)==n-1:
                if w==zero:yield W+[s]
            elif w not in seen:
                yield from iter_words(w,seen|{w},W+[s])
    from itertools import islice
    return list(islice(iter_words(zero,{zero},[]),quota))


def meet_words(m,i,n=32,quota=10):
    zero=0,(0,)*(m-1);half=n//2
    def halves(start):
        def visit(v,S,code,h):
            if h==half:yield v,code;return
            for j in range(2):
                w=advance(v,((start+h)%2,1-2*j),m,i)
                if w not in S:
                    S.add(w)
                    yield from visit(w,S,2*code+j,h+1)
                    S.remove(w)
        yield from visit(zero,{zero},0,0)
    def decode(start,c):
        return [((start+j)%2,1-2*((c>>(half-1-j))&1)) for j in range(half)]
    front={}
    for v,c in halves(0):front.setdefault(v,[]).append(c)
    found=[]
    for v,c in halves(1):
        if v not in front:continue
        tail=[(a,-d) for a,d in reversed(decode(1,c))]
        for c0 in front[v]:
            W=decode(0,c0)+tail;seen=set();x=zero
            for s in W:
                if x in seen:break
                seen.add(x);x=advance(x,s,m,i)
            else:
                assert x==zero
                found.append(W)
                if len(found)==quota:return found
    return found


def odd_arc_pairs(m,i,total,quota):
    zero=0,(0,)*(m-1);rng=Random(640000+m*100+i)
    def arcs(start,n):
        W=[];seen=set()
        for _ in range(3000):
            row=tuple(((h+start)%2,rng.choice((1,-1))) for h in range(n))
            if row in seen:continue
            seen.add(row)
            if sum(d*(i if a else 1) for a,d in row)%m:continue
            v=zero;S=set()
            for s in row:
                if v in S:break
                S.add(v);v=advance(v,s,m,i)
            else:
                if v not in S:W.append(row)
            if len(W)==40:break
        return W
    solutions=[]
    for h in range(3,total-2,2):
        Ap,Bp=arcs(0,h),arcs(1,total-h)
        for P,Q in product(Ap,Bp):
            inv=lambda w:tuple((a,-d) for a,d in reversed(w))
            W=P+Q+inv(P)+inv(Q);S=set();v=zero
            for s in W:
                if v in S:break
                S.add(v);v=advance(v,s,m,i)
            else:
                assert v==zero
                solutions.append(W)
                if len(solutions)==quota:return solutions
    return solutions


def det(M):
    A=[x[:] for x in M];q=1;sg=1
    for k in range(len(A)-1):
        if A[k][k]==0:
            z=next((z for z in range(k+1,len(A)) if A[z][k]),None)
            if z is None:return 0
            A[k],A[z]=A[z],A[k];sg=-sg
        x=A[k][k]
        for row in A[k+1:]:
            y=row[k]
            for j in range(k+1,len(A)):
                row[j]=(row[j]*x-y*A[k][j])//q
        q=x
    return sg*A[-1][-1]


def norm(Z,m):
    R=list(Z)+[0];cols=[]
    for j in range(m-1):
        cols.append([v-R[-1] for v in R[:-1]])
        R=[R[-1],*R[:-1]]
    return abs(det(cols))


def bad_integer(W,m,i):
    v=0,(0,)*(m-1);S=[[] for _ in range(m)];D=set()
    for s in W:
        h,X=v
        D.update(tuple(x-y for x,y in zip(X,Y)) for Y in S[h]);S[h].append(X)
        v=advance(v,s,m,i)
    assert v==(0,(0,)*(m-1))
    whole=1
    for z in D:
        n=norm(z,m)
        assert n
        whole=whole*n//gcd(whole,n)
    return whole


def factor(n):
    f=[];d=2
    while d*d<=n:
        if n%d==0:
            f.append(d)
            while n%d==0:n//=d
        d+=1
    return f+([n] if n>1 else [])


def odd_variants(m):
    k=(1<<m.bit_length())-m
    P=[(h%2,1) for h in range(m)]
    inverse=lambda w:[(a,-d) for a,d in w[::-1]]
    for sign,detour in product((1,-1),repeat=2):
        for pos in range(m):
            Q=[(1-h%2,sign) for h in range(m)]
            a=1-pos%2
            Q[pos:pos]=[(a,detour),(1-a,-detour)]*k
            W=P+Q+inverse(P)+inverse(Q)
            v=0,(0,)*(m-1);seen=set()
            for s in W:
                if v in seen:break
                seen.add(v);v=advance(v,s,m,1)
            else:yield W
    for sign in (-1,1):
        for start in range(m):
            Q=[]
            for h in range(m):
                a=1-h%2
                if (h-start)%m<k:Q.extend(((a,sign),(1-a,-sign)))
                Q.append((a,1))
            W=P+Q+inverse(P)+inverse(Q)
            v=0,(0,)*(m-1);seen=set()
            for s in W:
                if v in seen:break
                seen.add(v);v=advance(v,s,m,1)
            else:yield W


def extension_graph(p,m,i):
    V=list(product(range(p),repeat=m-1));index={v:j for j,v in enumerate(V)}
    G=[[],[]]
    for h,v in product(range(m),V):
        for t in (0,1):
            R=[]
            for d in (1,-1):
                e,w=advance((h,v),(t,d),m,i)
                R.append(e*len(V)+index[tuple(z%p for z in w)])
            G[t].append(tuple(R))
    return G


def finite_field_graph(p,m,i,F):
    f=len(F);powers=[(1,)+(0,)*(f-1)]
    for j in range(1,m+1):
        old=powers[-1];X=(0,)+old[:-1]
        powers.append(tuple((a-old[-1]*b)%p for a,b in zip(X,F)))
    if powers[-1]!=powers[0] or powers[1]==powers[0]:return
    V=list(product(range(p),repeat=f));index={v:z for z,v in enumerate(V)}
    G=[[],[]]
    for h,v in product(range(m),V):
        for a in (0,1):
            R=[]
            for d in (1,-1):
                h1=(h+d*(i if a else 1))%m
                add=powers[(h if d==1 else h1)%m]
                v1=(tuple((u+d*z)%p for u,z in zip(v,add)) if a else v)
                R.append(h1*len(V)+index[v1])
            G[a].append(tuple(R))
    return G


class AffineDirections:
    def __init__(self,p,m,i,r,t):
        self.p=p;self.m=m;self.i=i;self.t=t;self.scalar=[pow(r,h,p) for h in range(m)]
    def __len__(self):return self.p*self.m
    def __getitem__(self,v):
        h,z=divmod(v,self.p);j=self.i if self.t else 1
        return tuple(((h+d*j)%self.m)*self.p+(z+(d*self.scalar[(h if d==1 else h-j)%self.m] if self.t else 0))%self.p for d in (1,-1))


def encoded(W):
    assert len(W)>=4 and not len(W)&(len(W)-1) and all(a==j%2 and d in (-1,1) for j,(a,d) in enumerate(W))
    return ''.join('+' if d==1 else '-' for a,d in W)


def check_prime(p,m,i,options,cert=None):
    if (p-1)%m==0:
        roots=[r for r in range(2,p) if pow(r,m,p)==1]
        assert len(roots)==m-1
        groups=((r,[AffineDirections(p,m,i,r,a) for a in (0,1)]) for r in roots)
    else:
        f=1
        while pow(p,f,m)!=1:f+=1
        if f==m-1:
            groups=[('full',extension_graph(p,m,i))]
        elif p**f<=4096:
            groups=[]
            for F in product(range(p),repeat=f):
                if not F[0]:continue
                G=finite_field_graph(p,m,i,F)
                if G:groups.append((F,G))
            assert len(groups)==(m-1)//f
        else:return False
    for r,G in groups:
        def simple(W):
            v=0;S=set()
            for a,d in W:
                if v in S:return False
                S.add(v);v=G[a][v][d==-1]
            if v:return False
            if cert is not None:cert.append({'p':p,'scalar':r,'word':encoded(W)})
            return True
        if any(simple(W) for W in options):continue
        if i==1:
            rng=Random(640064+m*100+p)
            P=[(z%2,1) for z in range(m)];k=(1<<m.bit_length())-m
            inv=lambda W:[(a,-d) for a,d in reversed(W)]
            for _ in range(400):
                sites=set(rng.sample(range(m),k));Q=[]
                for j in range(m):
                    a=1-j%2
                    if j in sites:
                        sign=rng.choice((-1,1));Q.extend(((a,sign),(1-a,-sign)))
                    Q.append((a,1))
                if simple(P+Q+inv(P)+inv(Q)):break
            else:Q=None
            if Q is not None:continue
        rng=Random(43337+m*100+p)
        def samples(start,ell):
            for _ in range(7000):
                s=0;vis={0}
                word=[]
                for j in range(ell):
                    a=(start+j)%2
                    k=rng.randrange(2)
                    w=G[a][s][k]
                    if w in vis:
                        k=1-k;w=G[a][s][k]
                        if w in vis:break
                    word.append((a,1-2*k));s=w;vis.add(s)
                else:yield s,word
        found=False
        for ell in (8,16,32,64):
            front={}
            for x,W in samples(0,ell):front.setdefault(x,W)
            for x,W in samples(1,ell):
                if x not in front:continue
                if simple(front[x]+[(a,-d) for a,d in W[::-1]]):
                    found=True;break
            if found:break
        if found:continue
        for d in (4,8,16,32,64):
            if d>len(G[0]):break
            W,_=cycle(G,d)
            if W and W!='?':
                assert simple([(j%2,1 if s=='+' else -1) for j,s in enumerate(W)])
                break
        else:return False
        if not (W and W!='?'):return False
    return True


def run(m,cert=None):
    for i in range(1,m//2+1):
        options=(list(odd_variants(m)) if i==1 else [])
        for n in (4,8,16):
            options+=words(m,i,n,15)
        if not options:options=meet_words(m,i)
        if not options:options=odd_arc_pairs(m,i,32,15)
        if not options:
            print('no generic word',m,i,flush=True);continue
        s=0;universal=[];finite=[]
        for w in options:
            before=s
            s=gcd(s,bad_integer(w,m,i))
            while s%2==0:s//=2
            while s%m==0:s//=m
            if s!=before:universal.append(encoded(w))
            if s==1:break
        primes=factor(s)
        print(m,i,len(options),'exceptional p',primes,'words',[(len(w),''.join('+' if v>0 else '-' for k,v in w)) for w in options[:1]],flush=True)
        if m in (5,7,11,13,17):
            for p in primes:assert check_prime(p,m,i,options,finite),(p,m,i)
            print('all characteristics verified',m,i,flush=True)
            if cert is not None:cert.append(dict(m=m,i=i,universal=universal,finite=finite))


if __name__=='__main__':
    import sys,json
    from pathlib import Path
    save='--save' in sys.argv;cert=[]
    for M in (int(v) for v in sys.argv[1:] if v!='--save'):run(M,cert if save else None)
    if save:
        Path(__file__).with_name('frobenius_witnesses.json').write_text(json.dumps(cert,separators=(',',':'))+'\n')
