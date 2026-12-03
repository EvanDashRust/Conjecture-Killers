from pathlib import Path
import json
here=Path(__file__).resolve().parent
work=here.parent
def ints(a):return '['+','.join(map(str,a))+']'
def edges(a):return '['+','.join('(%s,%s)'%tuple(e)for e in a)+']'
def gen(name,g6):
    source=json.loads((work/'parity'/f'class2_{name}_theta.json').read_text())
    d=int(ord(g6[0])-63)
    flags=''.join(format(ord(c)-63,'06b') for c in g6[1:])
    E=[(i,j)for z,(i,j) in enumerate((i,j)for j in range(d)for i in range(j))if flags[z]=='1']
    cs=source['chords'];rows=source['certificates']
    a=['import ClassTwoTheta','namespace ClassTwoData.'+name,'open ClassTwoTheta',
       'set_option maxRecDepth 100000','set_option maxHeartbeats 5000000',
       'def edges : List Edge := '+edges(E),'def chords : List Edge := '+edges(cs),
       f'theorem spanning : treeOK {d} edges chords = true := by decide']
    for i,r in enumerate(rows):
        a += [f'def r{i} : Row := ⟨'+ '['+','.join(ints(p)for p in r['arms'])+'],'+ints(r['word'])+f",{r['length']}⟩",f'def w{i} : List ℤ := '+ints(r['wedge'])]
    a+=['def rows : List Row := ['+','.join(f'r{i}'for i in range(len(rows)))+']',
        'def wedges : List (List ℤ) := ['+','.join(f'w{i}'for i in range(len(rows)))+']']
    for i,r in enumerate(rows):
        a += [f'theorem g{i} : supported edges r{i} = true ∧ wedge chords r{i} = w{i} := by decide']
    a += ['theorem computed_wedges : rows.map (wedge chords) = wedges := by',
          '  simp only [rows, wedges, List.map_cons, List.map_nil, '+','.join(f'g{i}.2' for i in range(len(rows)))+']',f'end ClassTwoData.{name}']
    (here/f'ClassTwo{name}Data.lean').write_text('\n'.join(a)+'\n',encoding='utf-8')
    return d,len(rows)
if __name__=='__main__':
 for k,g in [('A7','FANTO'),('H15','N???GgIcAOEAIA`OGS?')]:print(k,gen(k,g))
