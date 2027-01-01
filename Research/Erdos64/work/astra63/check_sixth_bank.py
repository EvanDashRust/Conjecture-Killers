"""Small independent row-five seed roster, archived ledger audit and local gadget.
Needs the indicated Vivian main commit in the repository. This recounts the
seed roster and ledger coverage, not the recursive proofs in those logs.
"""
from pathlib import Path
from subprocess import check_output
from itertools import combinations

MAIN = "fd67f5d708d4a523450eccd2146c87f9fd961f2d"
DIR = "Research/Erdos64/Vivian_Campaign_2026-12-25/pass692/"
ROOT = Path(__file__).resolve().parent
P = {4,8,16,32,64}


def key(rows):
    def code(L):
        out = ""
        for k in range(1,7):
            d = {}
            for row in L:
                out += str(d.setdefault(row[k],len(d)))
        return out
    return min(code(rows),code(rows[::-1]))


def paths(G,a,b):
    def extend(x,used):
        if x==b:
            yield len(used)-1
            return
        for y in G[x]:
            if y not in used:
                yield from extend(y,used|{y})
    return set(extend(a,{a}))


def link(G,a,b):
    G[a].add(b)
    G[b].add(a)


def roster(rows,G,ht):
    if len(rows)==5:
        yield key(rows)
        return
    for root,h in enumerate(ht):
        if not h or any(t+h+1 in P for t in paths(G, rows[-1][0], root)):
            continue
        F=[set(N) for N in G]+[set() for _ in range(h)]
        points=[root]+list(range(len(G),len(F)))
        for a,b in zip(points,points[1:]):
            link(F,a,b)
        link(F,points[-1],rows[-1][0])
        parent=next(r for r in rows if root in r)
        new=points[:0:-1]+parent[h:]
        yield from roster(rows+[new], F, ht+list(range(h-1,-1,-1)))

G=[set() for _ in range(7)]
for i in range(6):
    link(G,i,i+1)
L=list(roster([list(range(6,-1,-1))],G,list(range(6,-1,-1))))
K=list(dict.fromkeys(L))
assert len(L)==1505 and len(K)==815
print("independent ordered roster",len(L),"canonical",len(K))
done=set()
for name,expect in zip(["baseline","known1","known2","compress1","preview1","memo1"],
                       [662,112,24,10,2,1]):
    log=check_output(["git","show",MAIN+":"+DIR+"radius692"+name+".log"],cwd=ROOT).decode()
    if done:
        assert f"KNOWN 5 {len(done)} TODO {len(K)-len(done)}" in log
    new=set()
    for row in log.splitlines():
        if row.startswith("SOLVED 5 "):
            y=row.split()
            i=int(y[2])
            assert K[i]==y[3] and i not in done and i not in new
            assert int(y[7])==int(y[9])+1
            new.add(i)
    assert len(new)==expect
    done.update(new)
    print(name,len(new),len(done))
missing=set(range(815))-done
assert missing=={50,272,399,402}
for i in sorted(missing,key=lambda i:K[i]):
    print("rank",i,K[i])
tried=set()
for row in (ROOT/"sixth_bank.txt").read_text().splitlines():
    y=row.split()
    if y and y[0]=="PASS":
        i=int(y[1])
        assert i in missing and i not in tried
        assert int(y[3])>0 and int(y[4])>0
        tried.add(i)
assert missing-tried=={402}
print("possible minimum",missing-tried)

# Sites a,b,c,d,e in that order, then A,B,C.
G=[set() for _ in range(8)]
for i in range(4):
    link(G,i,i+1)
for i,j in ((0,5),(3,5),(1,6),(2,6),(4,7),(0,7),(2,4)):
    link(G,i,j)
for i,j in ((5,6),(5,7),(6,7),(2,5),(2,7)):
    ans=paths(G,i,j)
    assert ans==set(range(3 if 6 in (i,j) else 2,8))
    print("paths",i,j,sorted(ans))
for h in (8,10):
    assert 16-h-2 in paths(G,2,5)
    assert 16-h-2 in paths(G,2,7)
