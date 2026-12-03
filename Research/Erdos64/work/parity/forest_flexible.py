from forest_extrema import *
def flexible(n=6,h=7):
    tops=types(n,h);best=0;allcases=Counter()
    for S in tops:
        opts=[]
        for i,(x,y) in enumerate(S):
            for end in range(2):
                for z in range(n):
                    a,b=(z,y)if end==0 else(x,z)
                    if a==b or tuple(sorted((a,b))) in S:continue
                    edge=tuple(sorted((a,b)))
                    new=S[:i]+(edge,)+S[i+1:]
                    if no4(n,new):opts.append((i,end,z,tuple(sorted(((x,y)[end],z)))))
        local=0
        def branch(start,graphs,keys,pairs):
            nonlocal local
            local=max(local,len(keys))
            for t in range(start,len(opts)):
                i,e,z,p=opts[t]
                if (i,e)in keys or p in pairs:continue
                if not no4(n,pairs|{p}):continue
                out=[]
                for g in graphs:
                    a=list(g[i]);a[e]=z
                    if a[0]==a[1]:break
                    q=tuple(a);row=g[:i]+(q,)+g[i+1:]
                    if len(set(tuple(sorted(x))for x in row))!=h or not no4(n,row):break
                    out.append(row)
                else:branch(t+1,graphs+out,keys|{(i,e)},pairs|{p})
        branch(0,[S],set(),set())
        print('options',len(opts),'max leaf endpoints',local,flush=True)
        best=max(local,best)
    return best
if __name__=='__main__':print('max',flexible())
