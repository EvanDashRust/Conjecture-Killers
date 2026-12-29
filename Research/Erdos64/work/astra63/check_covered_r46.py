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

assert set(c.network(R4,(2,6)).values()) == {(blist['H'],1),(blist['V'],2)}
assert set(c.network(R5).values()) == {(blist['H'],0)}
r6 = c.network(R6,(2,))
for key,letter in [('26','u'),('27','u'),('24','k'),('46','e'),('47','e'),('67','g')]:
    assert r6[tuple(map(int,key))] == (blist[letter],int('2' in key))
# Sockets 2 of R6 and 2,6 of R4 are true triangle sockets. For
# arithmetic we need count the two R4 sockets only on the V turn.
allrows=blist.copy()
for site,rows in idx.items():
    for pair,(pr,z) in rows.items():
        key = c.codes.setdefault((pr,z),site+''.join('%02d'%x for x in pair))
        c.M[key] = allrows[key] = pr
        c.C[key] = 1-z
        c.S[key] = pr[-1]-2*pr[0]
forbidden=c.forbidden
normalhigh=sorted(k for k in c.codes.values()
                  if c.C[k]>=0 and c.S[k]-c.C[k]>=3 and k not in forbidden)
for site,rows in idx.items():
    turns=[]
    for pair,(pr,z) in rows.items():
        code = c.codes[pr,z]
        assert c.S[code] - c.C[code] >= -2
        assert max(b-a for a,b in zip(pr,pr[1:]))<=6
        if code==c.Yspecial: assert site=='Y'
        if code in normalhigh: turns.append(pair)
    ports=sorted({x for p in rows for x in p})
    assert min(sum(x not in p for p in turns) for x in ports)>=1
    mins = min(sum(x in p for p in turns) for x in ports)
    assert mins >= (1 if site in extra else 2)
    print("tested exits",site,mins)

# Exhaust all two-site collisions where either a new group or a new
# ungrouped class occurs. Only Q12,14 versus T is left for groups.
def pairmiss(x,y):
    return not any((p+q) & (p+q-1) == 0 for p,q in product(x,y))
for name,rows in idx.items():
    for p,(r,z) in rows.items():
        for code,y in allrows.items():
            if name in extra or code in 'HVuekg' or code[0] in extra and len(code)>1:
                if pairmiss(r,y):
                    assert (name,p,code)==('Q',(12,14),'T'), (name,p,code)
for k in 'HVuekg':
    bad = {t for t,y in blist.items() if pairmiss(blist[k],y)}
    assert bad=={'k':{'g','a','p'},'g':{'d','k'}}.get(k,set())
print("new parallel test complete")
# A k,g double pair at a single R6 would let us cross by a
# total of 5 internal steps via 2-0-5-6 and 4-3-7.
assert all(frozenset((a,b)) in map(frozenset,R6)
           for a,b in [(2,0),(0,5),(5,6),(4,3),(3,7)])
for i in 'pag':
    for j in 'dk':
        assert any(x+y+7==16 for x,y in product(blist[i],blist[j]))

menus=dict(H=(3,4,5,6,7), V=(4,5,6,7), u=(4,5,6,7,8),
           e=(3,4,6,7,8), k=(4,5,7,8), g=(2,5,6,7))
rows=dict(H=1,V=-1,u=0,e=1,k=0,g=1)
c.M.update(menus)
c.C.update(rows)
c.S.update({q:r[-1]-2*r[0] for q,r in menus.items()})

C=c.C
N='TV'
base='TptabcdHVuekg'
positive=['p','a','b']+[k for k in normalhigh if C[k]]
normal=['p','a','b','u']+normalhigh
c.positive=positive
c.packets=[(x,) for x in normal]+[(x,t) for x in positive for t in N]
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
m1=classify('macro',[(x,) for x in c.codes.values()]+[(u,k) for u in base for k in normalhigh],0)
m2=classify('one old macro', [('t',u,k) for u in base for k in normalhigh],1)
m3=classify('macro pivot', [(u,'t')+('p',)*6 for u in c.codes.values()],7)

assert m1==c.bad_two | {c.exception}
assert m2<={c.exception}
assert not m3
# Terminal triple (incoming->i, incoming->j, i->j, in thickness, i thickness, j thickness).
# Later triple (old, forward, back, incoming thick, outgoing thick, closing thick).
T4=set(permutations("HHV",3))
def joint():
    term = {(a,b,d,int(a in N),int(a in N),int(a in N))
              for a,b,d in c.terminals}
    later = {(a,b,d,int(a in N),int(a in N),int(a in N))
             for a,b,d in c.later}
    for a,b,d in T4:
        term.add((a,b,d,int(a=='V'),int(a=='V'),int(b=='V')))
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
                            word='p'*(m-a-b)+'a'*a+'b'*b+'T'*t+'V'*(n-t)+'u'*u
                            if c.low(word) >= 16 and u: continue
                            if c.low(word) >= 16 and n>=2:continue
                            results.append((word,c.low(word),c.bonus(word),w))
        for a in range(3):
            for l in range(16):
                results.append((None,l,w-1+h+a,w))
    return results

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
                if y[0] is not None and sorted(short+y[0])==sorted("pTp"):
                    results['TPP']+=1
                    continue
                failures.append(((a,b,t,cin,cx,cy),(o,f,g,jin,jout,jclose),d,pos,x,y,long,mid,short))
    print(results, len(failures))
    assert not failures, failures[:5]
check()
