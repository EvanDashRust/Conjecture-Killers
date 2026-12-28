"""Small exact automata kernel for parameterized price statements.

Formulas are interpreted on nonnegative integers read in parallel, least
significant bit first, with any number of zero padding columns. The empty
word represents the all-zero tuple as well. No external dependencies.
"""
from collections import deque


class DFA:
    def __init__(self, names, states, finish):
        self.names=tuple(names)
        self.trans=tuple(tuple(row) for row in states)
        self.final=frozenset(finish)
        assert all(len(r)==1<<len(names) for r in self.trans)

    @classmethod
    def bfs(cls,names,start,move,accept):
        number={start:0}
        wait=deque([start])
        rows=[]
        finish=set()
        symbols=range(1<<len(names))
        while wait:
            a=wait.popleft()
            i=number[a]
            assert i==len(rows)
            if accept(a):
                finish.add(i)
            row=[]
            for x in symbols:
                u=move(a,x)
                if u not in number:
                    number[u]=len(number)
                    wait.append(u)
                row.append(number[u])
            rows.append(row)
        return cls(names,rows,finish).minimize()

    def minimize(self):
        marks=tuple(int(i in self.final) for i in range(len(self.trans)))
        while True:
            classes={}
            labels=[]
            for b,r in zip(marks,self.trans):
                key=(b,tuple(marks[j] for j in r))
                labels.append(classes.setdefault(key,len(classes)))
            new=tuple(labels)
            if new==marks:
                break
            marks=new
        # First occurrence numbering keeps state zero initial and the first
        # states for each class can be used as transition representatives.
        edges=[None]*len(classes)
        for b,r in zip(marks,self.trans):
            edges[b]=[marks[j] for j in r]
        return DFA(self.names,edges,{marks[j] for j in self.final})

    def __invert__(self):
        return DFA(self.names,self.trans,set(range(len(self.trans)))-self.final)

    def product(self,other,logic):
        names=tuple(sorted(set(self.names+other.names)))
        def table(smaller):
            ids=[names.index(i) for i in smaller]
            return [sum(((x>>i)&1)<<j for j,i in enumerate(ids))
                    for x in range(1<<len(names))]
        a,b=table(self.names),table(other.names)
        return DFA.bfs(names,(0,0),
                       lambda p,x:(self.trans[p[0]][a[x]],other.trans[p[1]][b[x]]),
                       lambda p:logic(p[0] in self.final,p[1] in other.final))

    def __and__(self,other):
        return self.product(other,lambda a,b:a and b)

    def __or__(self,other):
        return self.product(other,lambda a,b:a or b)

    def exists(self,name):
        if name not in self.names:
            return self
        bit=self.names.index(name)
        kept=tuple(x for x in self.names if x!=name)
        # Quantified witnesses may have arbitrarily many extra high bits.
        # Compute predecessor closure of final states along hidden-only columns.
        rev=[set() for _ in self.trans]
        for i,row in enumerate(self.trans):
            for x in (0,1<<bit):
                rev[row[x]].add(i)
        finish=set(self.final)
        wait=list(finish)
        while wait:
            for p in rev[wait.pop()]-finish:
                finish.add(p)
                wait.append(p)
        def move(state,x):
            y=(x&((1<<bit)-1)) | ((x>>bit)<<(bit+1))
            return frozenset(self.trans[i][j] for i in state for j in (y,y+(1<<bit)))
        return DFA.bfs(kept,frozenset((0,)),move,lambda p:bool(finish&p))

    def forall(self,name):
        return ~(~self).exists(name)

    def holds(self,**values):
        v=[values[name] for name in self.names]
        assert min(v,default=0)>=0
        state=0
        while any(v):
            digit=sum((a&1)<<i for i,a in enumerate(v))
            state=self.trans[state][digit]
            v=[a//2 for a in v]
        return state in self.final

    def empty(self):
        # All constructors first enumerate only reachable states.
        return not self.final

    def implies(self,other):
        return (self&~other).empty()

    def size(self):
        return len(self.trans)


def linear(const,coeff,equality):
    """const + sum(coeff[i]*i) >= 0, or equality."""
    names=tuple(sorted(coeff))
    delta=tuple(sum(coeff[a] for i,a in enumerate(names) if x>>i&1)
                for x in range(1<<len(names)))
    def move(c,x):
        if c is None:
            return None
        v=c+delta[x]
        return None if equality and v%2 else v//2
    def final(c):
        return c is not None and (c==0 if equality else c>=0)
    return DFA.bfs(names,const,move,final)


def ge(const=0,**coeff):
    return linear(const,coeff,False)


def eq(const=0,**coeff):
    return linear(const,coeff,True)


def power(x):
    # Require at least two initial zeros, then exactly one 1.
    return DFA((x,),[(1,4),(2,4),(2,3),(3,4),(4,4)],{3})
