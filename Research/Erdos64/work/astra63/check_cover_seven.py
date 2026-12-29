"""Short-cover extension at T,P,X,R2,R4,R5,R6.

Run in the same folder as check_covered_mixed.py. The import also
rechecks every original finite certificate before extending its tables.
"""
import io, contextlib

with contextlib.redirect_stdout(io.StringIO()): import check_covered_mixed as c
from collections import Counter
from itertools import permutations, product
from functools import lru_cache
R6=c.ring(0,3)+[(1,3),(3,4),(4,5),(5,0),(5,6),(6,7),(7,3)]
R2=c.ring(0,3)+[(1,3),(3,4),(4,5),(5,0)]
R4=R2+[(4,6),(6,3)]
R5=R2+[(2,6),(6,4)]
def merge(A,B,x,y):
    u,v=x
    a,b=y
    return A+[(10+i,10+j) for i,j in B]+[(u,10+a),(v,10+b)]
extra={
   'Q':(merge(R6,c.P,(2,4),(0,1)),()),
   'U':(merge(R6,c.X,(2,4),(3,4)),()),
   'I':(merge(c.X,R6,(3,6),(6,7)),(12,)),
   'D':(merge(R6,R6,(2,4),(6,7)),(12,))
}
idx=c.macro.copy()
idx.update({k:c.network(E,F) for k,(E,F) in extra.items()})
blist={**{k:val for k,val in c.M.items() if len(k)==1},
       **dict(H=(3,4,5,6,7),V=(4,5,6,7),u=(4,5,6,7,8),e=(3,4,6,7,8),k=(4,5,7,8),g=(2,5,6,7))}


def ext(A,n=10):return [(u+n,v+n) for u,v in A]
ALT={'2':(R2,(2,)),'p':(c.P,()),'a':(c.X,())}
def tri(x,i,y,j,D=False):
    (A,T),(B,V)=ALT[x],ALT[y]
    links=[(20,i[0]),(21,j[0]+10),(i[1],j[1]+10)]
    edges=A+ext(B)+c.ring(20,3)+links
    thick=list(T)+[k+10 for k in V]+[22]
    if D:
        edges+=c.ring(23,3)+[(23,i[2]),(24,j[2]+10)]
        thick.append(25)
    return edges,thick
F = { 'M1':tri('2',(3,4),'p',(0,1)),
      'M2':tri('2',(4,3),'p',(0,1)),
      'M3':tri('2',(3,4),'a',(3,4)),
      'M4':tri('2',(4,3),'a',(3,4)),
      'M5':tri('2',(3,4),'2',(3,4)),
      'M6':tri('2',(3,4),'2',(4,3)),
      'M7':tri('2',(4,3),'2',(4,3)),
      'N1':tri('2',(3,4,5),'p',(0,1,2),True),
      'N2':tri('2',(3,4,5),'2',(3,4,5),True)}

G={
   'J1':(merge(R2,c.P,(2,4),(0,1)),()),
   'J2':(merge(R2,c.X,(2,4),(3,4)),()),
   'J3':(merge(R2,R6,(2,4),(6,7)),(12,)),
   'J4':(merge(R2,R2,(2,4),(3,4)),(12,)),
   'J5':(merge(R2,R2,(2,4),(4,3)),(12,)),
   'J6':(merge(R2,c.X,(3,4),(3,6)),(2,)),
   'J7':(merge(R2,c.X,(4,3),(3,6)),(2,)),
   'J8':(merge(R2,R6,(3,4),(2,4)),(2,)),
   'J9':(merge(R2,R6,(4,3),(2,4)),(2,)),
}
for k,i,j in [('1',(0,1),(2,3)),('2',(0,1),(3,2)),('3',(1,0),(2,3)),('4',(1,0),(3,2))]:
    G['K'+k]=(c.P+ext(R2)+ext(R2,20)+[(12,i[0]),(14,i[1]),(22,j[0]),(24,j[1])],())
for k,x in [('1',4),('2',5)]:
    for j,(u,v) in [('a',(22,24)),('b',(24,22))]:
        G['O'+k+j]=(c.Y+ext(R2,20)+[(x,u),(13,v)],())
F.update(G)

for k,x in [('1',3),('2',5)]:
    for j,(u,v) in [('a',(22,24)),('b',(24,22))]:
        G['A'+k+j]=(G['J1'][0]+ext(R2,20)+[(x,u),(13,v)],())
F.update(G)

F.update(extra)
for k,(G,Tk) in F.items(): idx[k]=c.network(G,() if k=='N2' else Tk)
normalhigh=[]
for site,rows in idx.items():
    for pair,(pr,z) in rows.items():
        key = c.codes.setdefault((pr,z),site+''.join('%02d'%x for x in pair))
        c.M[key] = pr
        c.C[key] = 1-z
        c.S[key] = pr[-1]-2*pr[0]
        if c.C[key]>=0 and c.S[key]-c.C[key]>=3 and key not in c.forbidden:
            normalhigh.append(key)
        assert c.S[key]-c.C[key]>=-2
        assert max(b-a for a,b in zip(pr,pr[1:]))<=6

normalhigh = sorted(set(normalhigh) - {'O1a2325'})
alpha = 'J11214'
assert alpha not in normalhigh and c.C[alpha] == 1 and c.S[alpha]==3
specials = [c.Yspecial,'J11213']
for site,rows in idx.items():
    ports=set(sum(rows,()))
    good=[p for p in rows if c.codes[rows[p]] in normalhigh]
    for x in ports:
        assert any(x not in p for p in good), (site,x,good)
        assert any(x in p for p in good), (site,x,good)
    for pair,val in rows.items():
        key=c.codes[val]
        if key==specials[0]:
            assert site=='Y' and pair in ((12,13),(13,14))
        if key==specials[1]:
            assert site=='J1' and pair in ((12,13),(13,14))
        if key==alpha: assert site=='J1' and pair==(12,14)
    if site=='Y':
        assert min(sum(x in p for p in good) for x in ports)>=2
print("groups, different rows, high rows",len(idx),len(c.codes),len(normalhigh))

menus=dict(r=(3,4,5,6),s=(4,5),w=(3,4,5),H=(3,4,5,6,7), V=(4,5,6,7), u=(4,5,6,7,8),
           e=(3,4,6,7,8), k=(4,5,7,8), g=(2,5,6,7))
rows=dict(r=0,s=0,w=1,H=1,V=-1,u=0,e=1,k=0,g=1)
c.M.update(menus)
c.C.update(rows)
c.S.update({q:r[-1]-2*r[0] for q,r in menus.items()})

C=c.C
N='TV'
base='TptabcdHVuekgrsw'
# Exact R turns and first-level two-site returns.
for E,rs in [(R2,dict(r=['23','25'],s=['24'],w=['35'],a=['34','45'])),
              (R4,dict(H=['25','56'],V=['26'])),
              (R5,dict(H=['35','36','56'])),
              (R6,dict(u=['26','27'],e=['46','47'],k=['24'],g=['67']))]:
    actual = {p:v for p,(v,z) in c.network(E).items()}
    assert actual=={tuple(map(int,s)):c.M[k] for k,S in rs.items() for s in S}

expected = {c.bag(x,y) for x in 'pag' for y in 'dsk'}|{c.bag('T','t')}
found={c.bag(x,y) for x,y in product(base,repeat=2) if not c.hit((x,y))}
print('simple misses',sorted(found))
assert found==expected

# Only extra group-internal links between distinct old sites matter.
# The two possible M single links here are prohibited T-P doubles.
for key,rows in idx.items():
    if key.startswith(('M','N','K')):
        for p,(row,z) in rows.items():
            if p[0]//10 != p[1]//10 and not {4,8,16,32}.intersection(row):
                assert key in ('M1','M2') and p==(12,22)

# Check every group pair, including earlier fusions and terminal rows.
assert all(c.hit((k,y)) for k,y in product(c.codes.values(),repeat=2))
misses=[]
for name,rows in idx.items():
    for pair,(menu,z) in rows.items():
        for t in base:
            if not c.hit((t,c.codes[menu,z])):
                misses.append((name,pair,t))
print("residual pair rows",sorted(misses))

assert set(misses)=={
('J1',(3,13),'s'),('J1',(5,13),'s'),('J1',(12,13),'s'),('J1',(12,14),'T'),
('J1',(13,14),'s'),('L',(5,7),'T'),('L',(5,10),'T'),('L',(6,11),'t'),
('L',(10,12),'T'),('M1',(5,12),'T'),('Q',(12,14),'T'),('Y',(1,13),'t'),
('Y',(4,13),'s'),('Y',(5,13),'s'),('Y',(12,14),'T')}
assert c.codes[idx['L'][6,11]] not in normalhigh
assert c.hit((alpha,'p')) and c.hit((alpha,'t'))
for A,Q in [(R2,(3,5)),(R4,()),(R5,()),(R6,(2,4))]:
    # R2 also excludes its 24 turn. Each missing socket must leave
    # a permitted internal turn connecting two live neighbors.
    banned={Q}
    if A==R2: banned.add((2,4))
    ports=set(sum(c.network(A),()))
    assert all(any(x not in p and p not in banned for p in c.network(A))
               for x in ports)
for y in specials:
    assert all(c.hit((y,'t','t')+('t',)*q+('p',)*p)
               for q,p in product(range(2),range(3)))
# A shared R2 apex in two quotient triangles has turn w.
assert all(c.hit('Tw'+x+y) for x,y in product('pa',repeat=2))
# Cross-routes with totals 3 on P or 4 on X or 5 on R6.
for x,y in product('dsk',repeat=2):
    if (x,y)!=('s','s'):
        assert any(z1+z2+5==16 for z1,z2 in product(c.M[x],c.M[y]))
    assert any(z1+z2+6==16 for z1,z2 in product(c.M[x],c.M[y]))
for x,y in product('pag','dsk'):
    assert any(z1+z2+7==16 for z1,z2 in product(c.M[x],c.M[y]))
def classify(title,seeds,need,cap=7):
    bad,stats=set(),Counter()
    def rec(w,bits,i,d):
        stats[d]+=1
        if c.absorbs(bits):return
        if len(w)>=2 and not c.hitnum(bits):
            bad.add(tuple(sorted(w)))
        assert d<cap,(title,w)
        for j in range(i,len(c.packets)):
            add=c.packets[j]
            rec(w+add,c.extend(bits,add),j,d+1)
    for seed in seeds:
        bal=sum(C[x] for x in seed)-need
        for ad in product(positive,repeat=max(0,-bal)):
            for j in range(max(0,bal)+1):
                for t in product(N,repeat=j):
                    w=tuple(seed)+ad+t
                    rec(w,c.mask(w),0,0)
    print(title,stats,sorted(bad)[:30])
    return bad

expected={c.bag(y,'t','p','p','p') for y in specials}
allowedpairs={c.bag(t,c.codes[idx[k][p]]) for k,p,t in misses}
for lifted in (0,1):
    turns=normalhigh+([alpha] if lifted else [])
    positive=['p','a','b']+[k for k in turns if C[k]]
    normal=['p','a','b','u','r']+turns
    c.packets=[(x,) for x in normal]+[(x,t) for x in positive for t in N]
    for packet in c.packets:
        assert c.bonus(packet)>=0
        mask=c.mask(packet)
        A=[x for x in range(mask.bit_length()) if mask>>x & 1]
        assert max(y-x for x,y in zip(A,A[1:]))<=6
    if lifted:
        assert classify('macro',[(x,) for x in c.codes.values()]+
                        [(u,k) for u in base for k in turns],0)<=expected|allowedpairs
        assert not classify('macro pivot',[(x,'t')+('p',)*6
                            for x in c.codes.values()],7)
    exceptions=classify('one diagonal', [('t',u,k) for u in base for k in turns],1+lifted)
    for row in exceptions:
        if row in expected:
            continue
        assert len(row)==3 and 's' in row and 't' in row
# Terminal triple (incoming->i, incoming->j, i->j, in thickness, i thickness, j thickness).
# Later triple (old, forward, back, incoming thick, outgoing thick, closing thick).
T4=set(permutations("HHV",3))
def joint():
    term = {(a,b,d,int(a in N),int(a in N),int(a in N))
              for a,b,d in c.terminals if not (a==b=='b' and d!='a')}
    later = {(a,b,d,int(a in N),int(a in N),int(a in N))
             for a,b,d in c.later}
    for a,b,d in T4:
        term.add((a,b,d,int(a=='V'),int(a=='V'),int(b=='V' or d=='V')))
        later.add((a,b,d,int(a=='V'),int(a=='V'),int(b=='V' or d=='V')))
    def six(x,y):
        return {'26':'u','27':'u','24':'k','46':'e','47':'e','67':'g'}[''.join(sorted((x,y)))]
    for i,j,k in permutations('2467',3):
        A,B,D=six(i,j),six(j,k),six(i,k)
        h=tuple(int(x=='2') for x in (i,j,k))
        if A!='k':
            later.add((A,B,D)+h)
        if (i=='2' and j+k in ('67','76')) or (i!='2' and '2' not in (j,k)):
            term.add((A,D,B)+h)
    def two(x,y):
        return {'23':'r','25':'r','24':'s','34':'a','35':'w','45':'a'}[''.join(sorted((x,y)))]
    for i,j,k in permutations('2345',3):
        A,B,D=two(i,j),two(j,k),two(i,k)
        h=tuple(int(x=='2') for x in (i,j,k))
        if A in 'ra':
            later.add((A,B,D)+h)
            if D in 'ra': term.add((A,D,B)+h)
    term.add(('H','H','H',0,0,0))
    later.add(('H','H','H',0,0,0))
    return term,later

@lru_cache(None)
def inventories(h):
    results=[]
    for w in range(4):
        for n in range(6):
            m=n+w+h-1
            if m<0: continue
            for a in range(min(m,2)+1):
                for b in range(m-a+1):
                    for t in range(n+1):
                        for u in range(5):
                          for r in range(6):
                            word='p'*(m-a-b)+'a'*a+'b'*b+'T'*t+'V'*(n-t)+'u'*u+'r'*r
                            if c.low(word) >=16 and (u or r): continue
                            if c.low(word) >= 16 and n>=2:continue
                            results.append((word,c.low(word),c.bonus(word),w))
        for a in range(3):
            for l in range(16):
                results.append((None,l,w-1+h+a,w))
    return results


def grouped(A,B,word):
    # Entries at the two pivots and terminal use their actual rows.
    # An a in a reduced OPEN segment could have come from g, so the
    # intervening site below must specifically be T.
    assert word is not None
    f,b = B[1],A[1]
    tag = ''.join(sorted((f,b)))
    if sorted(f+b+word)==sorted('ppT'):
        return 'TPP'
    assert tag in ('ap','aa') and word == 'T'
    assert A[:3] in (('r','a','s'),('a','a','w')) or B[:3] in (
        ('r','a','s'),('a','a','w'))
    return 'T with R2'

def check():
    T,J=joint()
    results=Counter()
    failures=[]
    print(len(T),len(J))
    for (a,b,t,cin,cx,cy),(o,f,g,jin,jout,jclose) in product(T,J):
      if cy and jclose:continue
      for d in (1,2,3):
        for pos in range(1,d+2):
            if pos<d and o!='p' or pos==d and o!='t' or pos>d and o=='t': continue
            if pos<=d:
                X,Y='p'*(pos-1),'p'*(d-pos-1)+'t' if pos<d else ''
                I,R=(('',0,0,0),),inventories(cin)
            else:
                X,Y='p'*(d-1)+'t',''
                I,R=inventories(jin),inventories(jout+cin)
            mid,short,long='t'+X+g+t, f+Y+b,'t'+X+o+Y+a
            fix=d+1-cx
            A=[x for x in I if x[3]+fix<=3 and c.miss(mid,x)]
            if not A:continue
            R=[r for r in R if r[3]+fix<=3 and c.miss(short,r)]

            for x,y in product(A,R):
                w=x[3]+y[3]+fix
                if w>3:continue
                results['candidates']+=1
                if not c.miss(long,x,y): continue

                assert not Y
                results[grouped((a,b,t),(o,f,g),y[0])] += 1
    print("old diagonal",results)
check()
def no_old():
    T,J=joint()
    results=Counter()
    failures=[]
    for (a,b,t,cin,cx,cy),(o,f,g,jin,jout,jclose) in product(T,J):
      if cy and jclose:continue
      if a in 'aeg' or o in 'aegt':continue
      for pivot,ei,eo in [('t',0,0),('s',1,0),('s',0,1)]:
        if cx+ei!=1:continue
        I,R=inventories(eo+jin),inventories(jout+cin)
        mid,short,long=pivot+g+t,f+b,pivot+o+a
        A=[x for x in I if x[3]==0 and x[2]==-1+eo+jin and c.miss(mid,x)]
        if not A:continue
        R=[r for r in R if r[3]==0 and r[2]==-1+jout+cin and c.miss(short,r)]
        for x,y in product(A,R):
            results['candidates']+=1
            if not c.miss(long,x,y): continue

            results[grouped((a,b,t),(o,f,g),y[0])] += 1
    print("no old diagonal",results)
no_old()

# A single s plus p, with an optional one a, is the extra low-width case.
# No new t is introduced for the shorter circuit except its own pivot.
for h in range(3,9):
    if h!=6: assert c.hit('sa'+'p'*(h-2))
    assert c.hit('sg'+'p'*(h-2))
    if h>=3: assert c.hit('saa'+'p'*(h-3))
    if h<6: assert c.hit('s'+'p'*(h-1))
    if h>=4:
        assert c.hit('st'+'p'*(h-2))
        assert c.hit('stt'+'p'*(h-3))
assert c.hit('p'*7) and c.hit('t'+'p'*6)
T,J=joint()
seen=0
for (a,b,t,cin,cx,cy),(o,f,g,jin,jout,jclose) in product(T,J):
    if cy and jclose:continue
    for dist in range(1,4):
        for pos in range(1,6):
            if a!=('a' if pos==5 else 'p'):continue
            if o!=('a' if pos==dist else 'p'):continue
            X=''.join('a' if pos==z else 'p' for z in range(1,dist))
            Y=''.join('a' if pos==z else 'p' for z in range(dist+1,5))
            if c.hit('s'+X+o+Y+a):continue
            seen+=1
            assert c.hit('s'+X+g+t) or c.hit(f+Y+b)
print("s plus one a",seen)

# The R2 short-permission check, including the reversal at its X-type end.
short={}
for first,back in [('a','r'),('r','a')]:
    for j in 'pt':
        for v,w in [('p','t'),('t','p')]:
            full=c.mask(first+'p'*4+'t')|c.mask(back+v)|c.mask(first+j+w)
            cert=max((u-2*l,l,u) for l in range(4,full.bit_length())
                     for u in range(l+5,full.bit_length())
                     if (full>>l)&((1<<(u-l+1))-1)==(1<<(u-l+1))-1)
            short[first+j+v]=cert
            assert cert[0]>=4
print("R2 short slack profiles",sorted(short.items()))
