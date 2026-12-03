import Std

namespace Erdos64.Heawood

abbrev Ring := List Nat

def incidence (x y : Nat) : Bool :=
  let p := min x y
  let l := max x y
  let t := p &&& (l-7)
  decide (0<p ∧ p≤7 ∧ 7<l ∧ l≤14) &&
    !(xor (xor (t.testBit 0) (t.testBit 1)) (t.testBit 2))

def links (c : Ring) : List (Nat × Nat) :=
  (c.zip (c.drop 1 ++ c.take 1)).map fun (x,y) => (min x y,max x y)

def hexagon (c : Ring) : Bool :=
  decide (c.length=6 ∧ c.Nodup) && (links c).all (fun (x,y) => incidence x y)

def a : Ring := [1,9,4,8,2,11]
def b : Ring := [5,12,7,13,6,14]
def c : Ring := [1,11,2,12,7,13]
def d : Ring := [4,8,6,14,5,9]
def e : Ring := [1,9,4,10,7,13]
def f : Ring := [2,8,6,14,3,11]

/-- Three common sites and exactly the two edges of a path on those sites. -/
def overlap (u v : Ring) : Bool :=
  let es := (links u).filter (links v).contains
  let vs := u.filter v.contains
  es.length == 2 && vs.length == 3 &&
    (es.flatMap fun (x,y) => [x,y]).eraseDups.length == 3

def bridgePath (u v : Ring) (x m y : Nat) : Bool :=
  !(u.any v.contains) && u.contains x && v.contains y &&
    !(u.contains m || v.contains m) && incidence x m && incidence m y

theorem six_simple_hexagons : [a,b,c,d,e,f].all hexagon = true := by decide
theorem four_overlaps :
    [overlap b c,overlap b d,overlap a e,overlap a f].all id = true := by decide
theorem three_stems :
    [bridgePath a b 4 10 7,bridgePath c d 11 3 14,bridgePath e f 9 5 14].all id = true := by decide

/-- The propositions here encode nonidentity holonomy of the six hexagons. -/
theorem incompatible (A B C D E F : Prop)
    (bc : B ∨ C) (bd : B ∨ D) (ae : A ∨ E) (af : A ∨ F)
    (ab : ¬ (A ∧ B)) (cd : ¬ (C ∧ D)) (ef : ¬ (E ∧ F)) : False := by
  have ha : A := Or.elim ae id fun he =>
    Or.elim af id fun hf => False.elim (ef ⟨he,hf⟩)
  have hb : B := Or.elim bc id fun hc =>
    Or.elim bd id fun hd => False.elim (cd ⟨hc,hd⟩)
  exact ab ⟨ha,hb⟩

#print axioms six_simple_hexagons
#print axioms four_overlaps
#print axioms three_stems
#print axioms incompatible

end Erdos64.Heawood
