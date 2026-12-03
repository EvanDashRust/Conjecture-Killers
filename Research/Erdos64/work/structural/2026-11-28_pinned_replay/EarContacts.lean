import Std

/-
Finite rooted-tree distance check for inactive terminals seen from an
outside vertex at distance at most five. Contact positions increase from
0 through 10 on a short arc of the reference cycle. A contact stores its
depth in the outside BFS tree and the depths of its common ancestors with
the preceding contacts, in reverse contact order. No degree bound on
the BFS tree is needed for the charge bound of 18.
-/
namespace EarContacts

structure Contact where
  position : Nat
  depth : Nat
  ancestors : List Nat
  deriving DecidableEq, Repr

def weight : Nat → Nat
  | 1 => 4 | 2 => 5 | 3 => 5 | 4 => 4 | 5 => 2 | _ => 0

def charge (layout : List Contact) : Nat := (layout.map (fun c => weight c.depth)).sum

/-- The smallest of the three pairwise common-prefix lengths occurs twice. -/
def triple (a b c : Nat) : Bool :=
  (a == b && a <= c) || (b == c && b <= a) || (c == a && c <= b)

def pairAllowed (a b separation common : Nat) : Bool :=
  let ear := a + b - 2*common
  3 <= ear && separation <= ear && [5,9,10,17,18,19,20].contains (ear+separation)

def ancestorChoices (p d : Nat) : List Contact → List (List Nat)
  | [] => [[]]
  | c :: cs =>
      let tails := ancestorChoices p d cs
      (List.range (min d c.depth)).flatMap fun h =>
        if pairAllowed d c.depth (p-c.position) h then
          (tails.filter (fun t => ((t.zip c.ancestors).all (fun q => triple h q.1 q.2)))).map (h :: ·)
        else []

def starts : List (List Contact) := (List.range' 1 5).map fun d => [⟨0,d,[]⟩]

def next (layout : List Contact) : List (List Contact) :=
  match layout with
  | [] => starts
  | c :: _ =>
    (List.range' (c.position+1) (10-c.position)).flatMap fun p =>
      (List.range' 1 5).flatMap fun d =>
        (ancestorChoices p d layout).map fun a => ⟨p,d,a⟩ :: layout

def check : Nat → List Contact → Bool
  | 0, layout => decide (charge layout ≤ 18)
  | k+1, layout => decide (charge layout ≤ 18) && (next layout).all (check k)

inductive Reachable : Nat → List Contact → List Contact → Prop where
  | here (layout : List Contact) : Reachable 0 layout layout
  | step {k : Nat} {a b c : List Contact} (hb : b ∈ next a) (hc : Reachable k b c) :
      Reachable (k+1) a c

private theorem sound {n k : Nat} {a b : List Contact}
    (h : check n a = true) (hk : k ≤ n) (r : Reachable k a b) : charge b ≤ 18 := by
  induction r generalizing n with
  | here layout =>
    cases n with
    | zero => simpa [check] using h
    | succ n => exact of_decide_eq_true (Bool.and_eq_true_iff.mp h).1
  | @step k a b c hab hr ih =>
    cases n with
    | zero => omega
    | succ n =>
      have hn : (next a).all (check n) = true := (Bool.and_eq_true_iff.mp h).2
      exact ih (List.all_eq_true.mp hn b hab) (by omega)

set_option maxRecDepth 4000 in
set_option maxHeartbeats 0 in
private theorem computation : starts.all (check 10) = true := by decide +kernel

/-- Every rooted contact layout with at most ten additional positions has
total charge at most eighteen. -/
theorem contact_bound {a b : List Contact} {k : Nat} (ha : a ∈ starts) (hk : k ≤ 10)
    (r : Reachable k a b) : charge b ≤ 18 :=
  sound (List.all_eq_true.mp computation a ha) hk r

end EarContacts

#print axioms EarContacts.contact_bound
