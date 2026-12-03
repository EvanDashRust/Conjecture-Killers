"""Cyclic assignments of the exact weighted-branch profiles A_n."""
from sys import argv


def profiles(N):
    P=[{1},{2}]
    for n in range(1,N):P.append({x+2 for x in P[n]|P[(n&-n)//2]})
    return P


def search(K,N):
    prof=profiles(N);ums=[[[x+y for x in a for y in b] for b in prof] for a in prof]
    def allowed(i,j,d):
        return all(s&(s-1) for a in ums[i][j] for s in (2*d+a,2*(K-d)+a))
    allow=[[sum(1<<j for j in range(N+1) if allowed(i,j,d)) for i in range(N+1)] for d in range(K)]
    visits=0
    def place(vals,dom):
        nonlocal visits
        visits+=1
        if not dom:return vals
        ix=min(dom,key=lambda i:dom[i].bit_count());rs=dom[ix]
        while rs:
            b=rs&-rs;rs-=b;lab=b.bit_length()-1
            left={j:t&allow[(j-ix)%K][lab] for j,t in dom.items() if j!=ix}
            if not all(left.values()):continue
            g=place(vals|{ix:lab},left)
            if g:return g
    for peak in range(N+1):
        dom={j:allow[j][peak]&((1<<(peak+1))-1) for j in range(1,K)}
        if all(dom.values()):
            g=place({0:peak},dom)
            if g:return [g[i] for i in range(K)],visits
    return None,visits


if __name__=='__main__':
    for K in map(int,argv[2:]):
        if K&(K-1):print(K,search(K,int(argv[1])),flush=True)
