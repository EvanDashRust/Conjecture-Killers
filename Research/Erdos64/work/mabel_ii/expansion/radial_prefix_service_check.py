"""Synthetic controls for long prefixes and signed-service restarts."""
from collections import Counter
import networkx as nx

C=Counter()


def nested(k):
    G=nx.Graph()
    left=[("a",i) for i in range(k+1)]
    right=[("b",i) for i in range(k+1)]
    nx.add_path(G,["s"]+left+["v"]+right[::-1]+["t"])
    choices={}
    for i in range(k):
        choices[i]=[]
        for d in [0,2]:
            p=[left[i]]+[(i,d,x) for x in range(2*(k-i)+5+d)]+[right[i]]
            nx.add_path(G,p)
            choices[i].append(p)
    M=2*k+10
    if k<6:
        assert max(len(p)-1 for p in nx.all_simple_paths(G,"s","t"))==M
    for h in range(2):
        prefix=["s",left[0]]
        for i in range(k):
            branch=choices[i][h]
            if i%2:branch=branch[::-1]
            assert prefix[-1]==branch[0]
            prefix+=branch[1:]+[left[i+1] if i%2 else right[i+1]]
        prefix+=["v"]
        assert nx.is_simple_path(G,prefix)
        assert "t" not in prefix
        if h:assert len(prefix)==old+2*k
        else:old=len(prefix)
        C["actual nested prefix routes"]+=1
        if len(prefix)>5*M:C["prefixes beyond five maxima"]+=1
    C["maximizing replacements"]+=k


def margins():
    for l in range(100000,300000,37):
        low=2*(1.08*l+1)/3
        assert (.95*l-low)/2>l/12
        assert l/12-l/30>=l/30
        w=l/200
        M=1.e-7*l
        assert 110*w/1.e5+20*(M+1)<.05*w
        C["price and count margins"]+=1
    for j in range(1,40):
        a=1/j
        J=4*j+3
        assert J*(a/2)>1
        C["order contraction exponents"]+=1


if __name__=="__main__":
    for k in range(1,48):
        nested(k)
    margins()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
