from winding_twist_pair import *
def paths2(typ,e,s):
    g=graph6(LIB[typ]);n=len(g);D={}
    def go(a,x,seen,p):
        if a==s and x==1:
            D[len(p)-1]=p;return
        for b in bits(g[a]):
            y=x^int(tuple(sorted((a,b)))==e)
            v=n*y+b
            if not seen>>v&1:go(b,y,seen|1<<v,p+[v])
    go(s,0,1<<s,[s]);return D
if __name__=='__main__':
    for typ,e in [('A7',(0,5)),('A7',(3,4)),('H15',(5,6))]:
        for s in range(3):print(typ,e,s,sorted(paths2(typ,e,s)))
