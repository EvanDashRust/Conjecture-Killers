"""Meet in the middle for simple theta relators in free nilpotence class three."""
from collections import defaultdict,Counter
from itertools import combinations,permutations
from pathlib import Path
import json,sys
from math import gcd
MODE='all'
def allowed(n):
    if not n:return False
    if MODE=='q3':return n%3!=0
    n//=n&-n
    return n==1 or (MODE=='qbig' and n==3)
def safe(P,Q):
    for (v,x,y,z) in P:
        for (s,i,j,h) in Q:
            if v!=s:continue
            if MODE.startswith('q3_'):
                if (x-i)%3 or (y-j)%3:continue
                a,b=map(int,MODE[-2:])
                if ((h-z)+a*((i-x)//3)+b*((j-y)//3))%3==0:return False
                continue
            if (x,y)==(i,j):
                w=abs(z-h)
                if not allowed(w):return False
            elif not allowed(gcd(abs(x-i),abs(y-j))):return False
    return True
def build(depth):
    groups=defaultdict(list);vis=[(0,0,0,0)];word=[]
    def rec(k,x,y,z,b,c):
        if k==depth:
            groups[x,y,z,b,c].append(tuple(word));return
        for a in range(3):
            if k and a==word[-1]:continue
            u=1-2*(k%2);dx=u*(a==1);dy=u*(a==2)
            v=(1-k%2,x+dx,y+dy,z+x*dy)
            if not safe([v],vis):continue
            vis.append(v);word.append(a)
            rec(k+1,v[1],v[2],v[3],b+(x*(x-1)//2)*dy,c+(y*(y-1)//2)*dx)
            word.pop();vis.pop()
    rec(0,0,0,0,0,0)
    return groups
def positions(W):
    x=y=z=0;out=[(0,0,0,0)]
    for k,a in enumerate(W):
        u=1-2*(k%2);dx=u*(a==1);dy=u*(a==2)
        z+=x*dy;x+=dx;y+=dy;out.append((1-k%2,x,y,z))
    return out
def scan(depth,examples):
    D=build(depth);pairs=0;novel=0
    for W in D.values():
        if len(W)<2:continue
        for a,b in combinations(W,2):
            if a[0]==b[0]or a[-1]==b[-1]:continue
            w=a+b[::-1];q=tuple(sorted(w.count(i)for i in range(3)))
            if q in examples:continue
            pairs+=1
            if safe(positions(a)[1:-1],positions(b)[1:-1]):
                examples[q]=w;novel+=1
    print(depth,'arms per half',sum(map(len,D.values())),'pairs',pairs,'new counts',novel,flush=True)
if __name__=='__main__':
    MODE=sys.argv.pop(1) if sys.argv[1].startswith('q') else 'all'
    ex={};out=Path(__file__).with_name('class3_theta_words'+('' if MODE=='all' else '_'+MODE)+'.json')
    if out.exists():ex={tuple(sorted(w.count(i)for i in range(3))):tuple(w)for w in json.loads(out.read_text())}
    for depth in map(int,sys.argv[1:]):
        scan(depth,ex);out.write_text(json.dumps(list(ex.values())))
