"""Independent row-set enumeration, checking ordinary-neighbor pairs for C4."""
from itertools import combinations, product
from pathlib import Path
import subprocess
import re

foot=(((0,1),(1,2),(0,2)), ((0,1),(1,2),(2,3)), ((0,1),(1,2),(3,4)), ((0,1),(2,3),(4,5)))
def counts(r,f,g):
    X=[3-sum(i in pair for pair in foot[f]) for i in range(r)]
    Y=[3-sum(i in pair for pair in foot[g]) for i in range(r)]
    n=0
    no_square=0
    for rows in product(*(list(combinations(range(r),s)) for s in X)):
        if [sum(i in row for row in rows) for i in range(r)]!=Y:
            continue
        n+=1
        left=[set(row) for row in rows]
        for h, (a,b) in enumerate(foot[f]):
            left[a].add(r+h)
            left[b].add(r+h)
        left += list(map(set,foot[g]))
        if all(len(a&b)<2 for a,b in combinations(left,2)):
            no_square+=1
    return n,no_square

if __name__=="__main__":
    exe=Path(__file__).parent / "independent_core_control.exe"
    r=4
    expected={(f,g):counts(r,f,g) for f,g in ((0,0),(0,1),(1,1))}
    for mask in (0,1):
        output=subprocess.check_output([str(exe),str(r),str(mask),"0"],text=True)
        observed={(int(f),int(g)):int(cnt) for f,g,cnt in re.findall(r'feet (\d+),(\d+) visits \d+ completed (\d+)',output)}
        assert observed=={k:c[mask] for k,c in expected.items()}
    print("All labeled counts match for masks empty and square-free. Shape pairs:",expected)
