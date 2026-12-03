"""Check the positive-hint RUP subset of textual LRAT; reject all other steps."""
import sys
from pathlib import Path


def check(cnf, proof):
    db={}
    with cnf.open() as f:
        for line in f:
            if line.startswith("p"):
                _,fmt,variables,count=line.split()
                assert fmt=="cnf"
                variables,count=int(variables),int(count)
            elif line.strip() and not line.startswith("c"):
                row=list(map(int,line.split()))
                assert row[-1]==0 and all(0<abs(x)<=variables for x in row[:-1])
                db[len(db)+1]=row[:-1]
    assert len(db)==count
    index=count
    additions=0
    empty=False
    with proof.open() as f:
        for lineno,line in enumerate(f,1):
            tokens=line.split()
            if not tokens or tokens[0]=="c":
                continue
            if tokens[1]=="d":
                assert tokens[-1]=="0"
                for i in map(int,tokens[2:-1]):
                    db.pop(i,None)
                continue
            nums=list(map(int,tokens))
            end=nums.index(0)
            cid=nums[0]
            clause=nums[1:end]
            hints=nums[end+1:-1]
            assert cid>index and nums[-1]==0 and all(h>0 for h in hints)
            assert all(0<abs(x)<=variables for x in clause)
            index=cid
            true={-x for x in clause}
            conflict=any(-x in true for x in true)
            for hint in hints:
                if conflict:
                    break
                undecided=[]
                for x in db[hint]:
                    assert x not in true, (lineno,"satisfied hint",hint)
                    if -x not in true and x not in undecided:
                        undecided.append(x)
                assert len(undecided)<=1, (lineno,"nonunit hint",hint)
                if undecided:
                    true.add(undecided[0])
                else:
                    conflict=True
            assert conflict, (lineno,"RUP clause failed",cid)
            db[cid]=clause
            additions+=1
            if not clause:
                empty=True
    assert empty, "no empty clause proved"
    return additions


if __name__=="__main__":
    cnf,proof=map(Path,sys.argv[1:])
    print("VERIFIED UNSAT",cnf.name,proof.name,check(cnf,proof),"checked clause additions")
