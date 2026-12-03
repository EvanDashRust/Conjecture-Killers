"""Local cycles in four layers with arbitrary cyclic rail orientations."""
from itertools import product

def search(signs,s,d,maxLength,horizontal=2):
    def moves(p):
        x,j,t=p
        if j<0 or j>=len(signs):return []
        f=1-2*t
        w=x+f*signs[j]
        if s:w%=s
        return [(x,j,1-t),(w,j,1-t),(x,j+f,1-t)]
    def go(path,word):
        for label,w in enumerate(moves(path[-1])):
            if len(path)==maxLength:
                if w==root:return word+[label],path
            elif w not in path and 0<=w[1]<d and (s or all(abs(w[0]-v[0])<=horizontal for v in path if v[2]==w[2] and v[1]==w[1])):
                answer=go(path+[w],word+[label])
                if answer:return answer
    for start in range(d):
        root=(0,start,0)
        answer=go([root],[])
        if answer:return start,answer[0]

if __name__=='__main__':
    for d in [2,3,4]:
        for suffix in product([-1,1],repeat=d-1):
            p=(1,)+suffix
            print(d,p,[(s,search(p,s,d,16,h)) for s,h in [(0,2),(0,3),(3,5)]])
