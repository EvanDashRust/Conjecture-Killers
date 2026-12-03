"""Exact finite tree grammar for the maximum-size plateau of a cubic 2-group quotient."""
from itertools import combinations_with_replacement
from sys import argv


def solve(cap):
    forbidden_r={q-1 for q in (2,4,8,16,32,64) if q<=cap}
    forbidden_d={q-2 for q in (4,8,16,32,64) if q<=cap}
    def mask(values):return sum(1<<v for v in values)
    rr=mask(forbidden_r);dd=mask(forbidden_d)
    limit=(1<<(cap-1))-1
    def immune(z,w,t,d):
        while z:
            bit=z&-z; z-=bit
            if (w<<(bit.bit_length()-1+d))&t:return False
        return True
    def compatible(a,b,shift):
        return immune(a[0],b[0],rr,shift) and immune(a[1],b[1],dd,shift)
    states=[(1,1)]; seen=set(states);history={(1,1):'leaf'}
    i=0
    while i<len(states):
        a=states[i];i+=1
        for b in states[:i]:
            if compatible(a,b,1):return 'tree',i,len(states),a,b,history[a],history[b]
        def offer(z,recipe):
            if z not in seen:
                states.append(z);seen.add(z);history[z]=recipe
        for node in ((1,0),(0,1)):
            if compatible(a,node,1):offer(((a[0]<<1)&limit|node[0],(a[1]<<1)&limit|node[1]),(node,a))
        for b in states[:i]:
            if compatible(a,b,2):offer((((a[0]|b[0])<<1)&limit,((a[1]|b[1])<<1)&limit),('fork',a,b))
    return 'empty',len(states),states


if __name__=='__main__':
    for q in argv[1:]: print(q,solve(int(q)),flush=True)
