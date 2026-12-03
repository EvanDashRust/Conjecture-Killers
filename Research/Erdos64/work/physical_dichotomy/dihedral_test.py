"""Test the first failure of the nilpotent dumbbell mechanism on the actual
physical template. Every regular S3 voltage cover of the open strip is
gauged so top rails and rungs are trivial, bottom rails carry face voltages.
Nonidentity face voltages are necessary for a square-free lifted cubic core.
"""
from itertools import product, permutations
from collections import Counter
import json
from prisms import HERE

perms=list(permutations(range(3)))
mul=[[perms.index(tuple(b[a[i]] for i in range(3))) for b in perms] for a in perms]
inv=[next(j for j in range(6) if mul[i][j]==0) for i in range(6)]


def test(cols,word):
    n=len(cols)
    adj=[[] for _ in range(2*n)]
    def link(a,b,w,g):
        adj[a].append((b,w,g));adj[b].append((a,w,inv[g]))
    for i,(r,a,b) in enumerate(cols):
        link(2*i,2*i+1,r,0)
        if i<n-1:
            link(2*i,2*i+2,a,0)
            link(2*i+1,2*i+3,b,word[i])
    for bound in (16,32):
        for first in range(len(adj)):
            def dfs(v,sheet,seen,path,cost):
                if cost==bound:
                    return path if v==first and sheet==0 else None
                for u,w,g in adj[v]:
                    if u<first or cost+w>bound:continue
                    sh=mul[sheet][g]
                    bit=1<<(6*u+sh)
                    if seen&bit and not (cost+w==bound and u==first and sh==0):continue
                    # A two-step immediate reversal is never a simple circuit.
                    if len(path)>1 and path[-2]==(u,sh):continue
                    z=dfs(u,sh,seen|bit,path+[(u,sh)],cost+w)
                    if z:return z
                return None
            out=dfs(first,0,1<<(6*first),[(first,0)],0)
            if out:return bound,out
    return None


def canonical(w):
    return min(tuple(mul[mul[inv[h]][g]][h] for g in w) for h in range(6))


def main():
    seed=json.loads((HERE/'completion_results.json').read_text())[-1]['result']['shape']['seed']
    words={j:{()} for j in range(5)}
    stats=[]
    certificates=[]
    for faces in range(1,8):
        after={}
        for j in range(5):
            cs=[seed[(j+i)%5] for i in range(faces+1)]
            keep=set();cache={}
            for v in sorted(words[j]):
                for x in range(1,6):
                    w=v+(x,)
                    if w[1:] not in words[(j+1)%5]:continue
                    key=canonical(w)
                    if key not in cache:
                        found=test(cs,key)
                        cache[key]=found
                        if found:
                            length,path=found
                            certificates.append(dict(j=j,word=key,length=length,path=path))
                    if not cache[key]:keep.add(w)
            after[j]=keep
        words=after
        stats.append([len(words[j]) for j in range(5)])
        print(faces,stats[-1],flush=True)
        (HERE/'dihedral_full.json').write_text(json.dumps(dict(scope='S3-regular, all elementary face twists nonidentity',
             stats=stats,positive_windows=certificates,residual={str(j):sorted(ws) for j,ws in words.items()}),
             separators=(',',':'))+'\n')
        if not all(words.values()):break


if __name__=='__main__':main()
