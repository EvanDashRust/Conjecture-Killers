"""First test beyond internal chord repair: keep one circle arc, free the other path.

Stop on the first previously unrepairable dyadic 16-link ring on which two
internal matching chords give a physical C16 after allowing an exterior path.
"""
from itertools import combinations
import json
from two_chords import HERE, smooth, cycles, any_internal


def path_length(T,a,b,length,excluded,old):
    def dfs(v,path,used,left):
        if left==0:return path if v==b and any(x not in old for x in path) else None
        if v==b:return None
        for w in sorted(T[v]-used-excluded):
            p=dfs(w,path+[w],used|{w},left-1)
            if p:return p
        return None
    return dfs(a,[a],{a},length) if length>=1 else None


def main():
    data=json.loads((HERE/'crossing_kernel.json').read_text());adj=[set() for _ in range(44)]
    for u,v in data['edges']:adj[u].add(v);adj[v].add(u)
    col=json.loads((HERE/'optimum_cuts_result.json').read_text())['representatives'][0]
    T=[{v for v in row if col[v]!=col[u]} for u,row in enumerate(adj)]
    R,_=smooth(adj,col);tested=0
    for C in cycles(R):
        if len(C)!=16:continue
        P=sum((list(r[:-1]) for j,r in C),[]);S=set(P)
        chords=[(u,v) for u,v in data['edges'] if col[u]==col[v] and u in S and v in S]
        if len(chords)<2 or any_internal(P,chords):continue
        tested+=1
        for e,f in combinations(chords,2):
            for a,ap in (e,e[::-1]):
                for b,bp in (f,f[::-1]):
                    i,j=P.index(a),P.index(b)
                    fixed=P[i:j+1] if i<j else P[i:]+P[:j+1]
                    if ap in fixed or bp in fixed:continue
                    outside=path_length(T,bp,ap,16-2-(len(fixed)-1),set(fixed),S)
                    if outside:
                        actual=fixed+outside
                        assert len(actual)==len(set(actual))==16 and all(y in adj[x] for x,y in zip(actual,actual[1:]+actual[:1]))
                        ans={'optimum_color':col,'core_cycle_expanded':P,'matching_edges':[e,f],'retained_arc':fixed,
                             'exterior_path':outside,'dyadic_cycle':actual,'eligible_failed_rings_visited':tested}
                        (HERE/'outside_ear.json').write_text(json.dumps(ans,indent=1)+'\n')
                        print('unrepairable by any internal chord subset; exterior repair after',tested,'eligible failed rings; disjoint path edge lengths',len(fixed)-1,len(outside)-1,'C16',actual)
                        return
    print('exhausted',tested,'eligible failed rings, no exterior repair')


if __name__=='__main__':main()
