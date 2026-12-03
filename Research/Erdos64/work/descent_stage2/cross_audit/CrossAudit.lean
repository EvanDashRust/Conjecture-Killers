import Std

namespace CrossAudit
universe u

/-- Edges may be listed in either orientation. For a simple physical graph,
list each undirected edge once. The identities themselves allow multiplicity. -/
def count {V : Type u} (E : List (V × V)) (f : V × V → Int) : Int :=
  (E.map f).sum

def indicator (b : Bool) : Int := if b then 1 else 0
def cutEdge {V : Type u} (c : V → Bool) (e : V × V) := indicator (c e.1 != c e.2)
def cut {V : Type u} (E : List (V × V)) (c : V → Bool) := count E (cutEdge c)
def flip {V : Type u} (c s : V → Bool) (x : V) := xor (c x) (s x)
def inner {V : Type u} (s : V → Bool) (e : V × V) := indicator (s e.1 && s e.2)
def incident {V : Type u} (s : V → Bool) (e : V × V) := indicator (s e.1) + indicator (s e.2)
def mono {V : Type u} (c : V → Bool) (e : V × V) := indicator (c e.1 == c e.2)

private theorem edgeIdentity {V : Type u} (c s : V → Bool) (e : V × V) :
    cutEdge (flip c s) e - cutEdge c e =
      2 * inner s e + 2 * (mono c e * incident s e) - incident s e -
      4 * (mono c e * inner s e) := by
  unfold cutEdge flip inner incident mono
  cases c e.1 <;> cases c e.2 <;> cases s e.1 <;> cases s e.2 <;> decide

/-- Actual change of an edge-list cut after physically flipping any vertex set. -/
theorem flip_identity {V : Type u} (E : List (V × V)) (c s : V → Bool) :
    cut E (flip c s) - cut E c =
      2*count E (inner s) + 2*count E (fun e => mono c e * incident s e) -
      count E (incident s) - 4*count E (fun e => mono c e * inner s e) := by
  induction E with
  | nil => simp [cut,count]
  | cons e E ih =>
    simp only [cut,count,List.map_cons,List.sum_cons] at *
    have he := edgeIdentity c s e
    omega

def GloballyMax {V : Type u} (E : List (V × V)) (c : V → Bool) :=
  ∀ d, cut E d ≤ cut E c

/-- When the flipped set contains no entire monochromatic edge, each of its
marked sites supplies its unique monochromatic incidence. -/
theorem mate_free_flip {V : Type u} (E : List (V × V)) (c s : V → Bool) (d u : Int)
    (degreeSum : count E (incident s) = 3*(d+u))
    (marked : count E (fun e => mono c e * incident s e) = d)
    (noMates : count E (fun e => mono c e * inner s e) = 0) :
    cut E (flip c s) - cut E c = 2*count E (inner s) - d - 3*u := by
  rw [flip_identity, degreeSum, marked, noMates]
  omega

/-- Three marked sites containing two crossing edges cannot all be mate-free
in a maximum cubic cut. Input counts state the physical local hypotheses. -/
theorem three_sites {V : Type u} (E : List (V × V)) (c s : V → Bool)
    (optimal : GloballyMax E c) (degreeSum : count E (incident s) = 9)
    (marked : count E (fun e => mono c e * incident s e) = 3)
    (edges : 2 ≤ count E (inner s)) :
    count E (fun e => mono c e * inner s e) ≠ 0 := by
  intro noMates
  have changed := mate_free_flip E c s 3 0 degreeSum marked noMates
  have upper := optimal (flip c s)
  omega

/-- The six sites of the two physical length-three paths have four marked
incidences and total degree eighteen. Maximum cuts force an internal mate. -/
theorem six_sites {V : Type u} (E : List (V × V)) (c s : V → Bool)
    (optimal : GloballyMax E c) (degreeSum : count E (incident s) = 18)
    (marked : count E (fun e => mono c e * incident s e) = 4)
    (edges : 6 ≤ count E (inner s)) :
    count E (fun e => mono c e * inner s e) ≠ 0 := by
  intro noMates
  have changed := mate_free_flip E c s 4 2 degreeSum marked noMates
  have upper := optimal (flip c s)
  omega

/-- The crossing circuit uses d+s distinct crossing edges, in addition
to its m internal monochromatic chords. This improves the factor to two. -/
theorem circuit_chord_bound {V : Type u} (E : List (V × V)) (c sites : V → Bool)
    (d s m : Int) (optimal : GloballyMax E c)
    (degreeSum : count E (incident sites) = 3*(d+s))
    (marked : count E (fun e => mono c e * incident sites e) = d)
    (chords : count E (fun e => mono c e * inner sites e) = m)
    (internal : d+s+m ≤ count E (inner sites)) : d-s ≤ 2*m := by
  have changed := flip_identity E c sites
  rw [degreeSum,marked,chords] at changed
  have upper := optimal (flip c sites)
  omega

def disagreements (a b c : Bool) : Nat :=
  let majority := (a && b) || (a && c) || (b && c)
  (a != majority).toNat + (b != majority).toNat + (c != majority).toNat

/-- Sum the majority rule's loss over the eight possible input coins.
Unused coins supply zero suggestions. -/
def totalLoss (r : Nat) : Nat :=
  ((List.range 8).map (fun k => disagreements
    (decide (1 ≤ r) && k.testBit 0) (decide (2 ≤ r) && k.testBit 1)
    (decide (3 ≤ r) && k.testBit 2))).sum

theorem majority_table : [0,1,2,3].map totalLoss = [0,4,6,6] := by decide

/-- Expected optimality after scaling by eight, together with the exact
crossing-port count, implies the local matching inequality. -/
theorem matching_bound (a i b j n₁ n₂ n₃ : Nat)
    (ports : 4*a = 2*i+b+n₁+2*n₂+3*n₃)
    (optimality : 8*a+4*j ≤ 4*(i+b)+4*n₁+6*n₂+6*n₃) :
    2*j ≤ b+n₁+n₂ := by omega

#print axioms flip_identity
#print axioms three_sites
#print axioms six_sites
#print axioms circuit_chord_bound
#print axioms majority_table
#print axioms matching_bound
end CrossAudit
