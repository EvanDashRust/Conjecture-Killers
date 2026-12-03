"""Robust dyadic word in two congruent cycles joined by a connector."""
from functools import lru_cache
def find_bar(l,d,target,limit=30):
    seen=[{(0,0):{0}},{}];word=[]
    def go(s,x,y,z,w):
        if len(word)>=limit:return
        for a in (0,1,-1):
            if word and a==-word[-1]:continue
            dx=a if not s else 0;dy=a if s else 0
            i,j,h=x+dx,y+dy,z+x*dy;v=s if a else 1-s
            b=w+(l if a else d)
            if b>target:continue
            if (v,i,j,h)==(0,0,0,0):
                if b==target and a!=-word[0]:return word+[a]
                continue
            if b+l*(abs(i)+abs(j))+d*v>target:continue
            table=seen[v]
            if any(abs(i-u) not in (1,2) and abs(j-vv) not in (1,2) for u,vv in table if (u,vv)!=(i,j)):continue
            old=table.get((i,j),set())
            if any((a0:=abs(h-z0))==0 or a0&(a0-1) for z0 in old):continue
            table[i,j]=old|{h};word.append(a)
            res=go(v,i,j,h,b)
            word.pop()
            if old:table[i,j]=old
            else:del table[i,j]
            if res:return res
    return go(0,0,0,0,0)
if __name__=='__main__':
    import sys
    l,d=map(int,sys.argv[1:3])
    for t in map(int,sys.argv[3:]):print(l,d,t,find_bar(l,d,t,32),flush=True)
