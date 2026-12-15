"""Canonical discovery-order exhaustion of small connected cubic graphs minus one edge."""
from itertools import combinations
def search(n,t):
    cap=[3]*n
    cap[0]=cap[t]=2
    A=[set() for _ in range(n)]
    totals=[0,0]
    def pathbad(a,b):
        def walk(v,visited,k):
            if v==b: return k in (2,3,7)
            if k==7: return False
            return any(walk(w,visited|{w},k+1) for w in A[v]-visited)
        return walk(a,{a},0)
    def grow(i,found):
        totals[0]+=1
        if i==found:
            if found==n and t not in A[0] and not(A[t]&A[0]):
                totals[1]+=1
            return
        rem=cap[i]-len(A[i])
        if rem<0:return
        possible=[u for u in range(i+1,found) if u not in A[i] and len(A[u])<cap[u] and {u,i}!={0,t}]
        for k in range(min(len(possible),rem)+1):
            new=rem-k
            if found+new>n:continue
            for selected in combinations(possible,k):
                added=[]
                for w in selected:
                    if pathbad(i,w):break
                    A[i].add(w);A[w].add(i);added.append(w)
                else:
                    for w in range(found,found+new):
                        A[i].add(w);A[w].add(i);added.append(w)
                    if t not in A[0] and not(A[t]&A[0]):grow(i+1,found+new)
                for w in added:
                    A[i].remove(w);A[w].remove(i)
    grow(0,1)
    return totals
if __name__=="__main__":
    for n in range(4,15,2):
        stats=[search(n,t) for t in range(1,n)]
        print(n,sum(c for c,_ in stats),sum(k for _,k in stats),flush=True)
