"""Emit Lean checking graph circuit identities and their coloring obstruction."""
import json,sys
from pathlib import Path
here=Path(__file__).resolve().parent/'biclique_colors'

def make(i):
    data=json.loads((here/f'{i:02}.json').read_text())
    cs=data['cycles']; certs=data['identities']
    # The explicit compact Boolean formula is generated from exactly the same
    # identity source as the integer arrays. Its equality to the source-level
    # index checker is also proved by reduction on arbitrary color bits.
    f=here/f'Color{i:02}.lean'
    ident=str(certs).replace('[','[')
    pairs='['+',\n'.join('['+','.join(f'({j}, {v})' for j,v in cc)+']' for cc in certs)+']'
    sig=sum(n<<(3*j) for j,n in enumerate(data['sig']))
    out=['import Std.Tactic.BVDecide',f'namespace Color{i:02}','set_option maxRecDepth 1000000',
         'set_option maxHeartbeats 0','set_option linter.all false',
         f'def cs : Array Nat := #[{",".join(str(sum(1<<e for e in c)) for c in cs)}]',
         f'def certs : List (List (Nat × Int)) := {pairs}',f'def signature : Nat := {sig}',
         '''def neighbors (c v : Nat) : List Nat :=
  (List.range 4).filterMap fun t =>
    if v < 4 then
      if c.testBit (4*v+t) then some (4+t) else none
    else if c.testBit (4*t+(v-4)) then some t else none
def reach (c : Nat) : Nat → List Nat → List Nat
  | 0, seen => seen
  | k+1, seen => reach c k ((seen ++ seen.flatMap (neighbors c)).eraseDups)
def isCircuit (c : Nat) : Bool :=
  let active := (List.range 8).filter fun v => !(neighbors c v).isEmpty
  let par := ((List.range 16).filter fun i =>
    c.testBit i && (i < 4 || signature.testBit (3*(i%4)+(i/4-1)))).length
  !active.isEmpty && c < 65536 && par%2 == 0 &&
    active.all (fun v => (neighbors c v).length == 2) &&
    active.all (fun v => (reach c 8 [active.head!]).contains v)
def col (h : List (Nat × Int)) (i : Nat) : Int :=
  h.foldl (fun a j => if (cs[j.1]!).testBit i then a+j.2 else a) 0
def valid (h : List (Nat × Int)) : Bool :=
  let k := ((List.range 4).foldl (fun a i => a+col h i) 0).natAbs
  h.all (fun j => j.1 < cs.size && j.2 != 0) &&
    (List.range 12).all (fun i => col h (i+4) == 0) &&
    k > 0 && (k &&& (k-1)) == 0
theorem all_cycles_and_relations :
    cs.all isCircuit && certs.all valid = true := by decide
''']
    vs=len(cs)
    # Avoid reifying a giant List during bitblasting, introduce named subterms.
    for ix,cc in enumerate(certs):
        xs=[f'b.getLsbD {j}' for j,v in cc]
        out.append(f'def h{ix} (b : BitVec {vs}) : Bool := ('+' || '.join(xs)+') && ('+' || '.join('!'+x for x in xs)+')')
    out.append(f'def colored (b : BitVec {vs}) : Bool := '+' && '.join(f'h{j} b' for j in range(len(certs))))
    out.append(f'theorem same_as_integer_certificates (b : BitVec {vs}) : (certs.all fun h => h.any (fun j => b.getLsbD j.1) && h.any (fun j => !b.getLsbD j.1)) = colored b := by\n  rfl')
    out.append(f'theorem no_bicoloring (b : BitVec {vs}) : colored b = false := by\n  unfold colored '+' '.join(f'h{j}' for j in range(len(certs)))+'\n  bv_decide')
    out+=['#print axioms all_cycles_and_relations','#print axioms no_bicoloring',f'end Color{i:02}']
    f.write_text('\n'.join(out),encoding='utf-8')

if __name__=='__main__':
    for i in sys.argv[1:]:make(int(i))
