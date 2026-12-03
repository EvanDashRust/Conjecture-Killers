import Std

namespace TwistSpacing
set_option maxHeartbeats 0
set_option maxRecDepth 100000

/-- Absolute values encode distances; -2 is the strong version of the
immediate active endpoint. -/
def ms : Array Int := #[(-2),0,2,4,8,16,20,32,40,64,80,96,128,136,144,160,168,192,208,224]
def tr : Array (Array Int) := #[#[0,17,0,17,0,17,17,0,0,0,0,0,0,0,0,0,0,0,0,0],#[-17,0,0,-7,-2,0,-13,0,-5,0,-1,0,0,0,0,0,-5,0,-1,0],#[0,0,0,-7,0,-13,-13,0,0,0,0,0,0,0,0,0,0,0,0,0],#[-17,7,7,0,1,0,0,0,0,0,0,0,7,1,0,0,0,0,0,0],#[0,2,0,-1,0,0,0,0,0,4,0,0,2,0,0,0,0,4,0,0],#[-17,0,13,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],#[-17,13,13,0,0,0,0,0,0,0,0,0,13,0,0,0,0,0,0,0],#[0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,-1,0],#[0,5,0,0,0,0,0,0,0,5,0,0,5,0,0,0,0,5,0,0],#[0,0,0,0,-4,0,0,0,-5,0,-1,0,0,-2,0,0,-5,0,-1,0],#[0,1,0,0,0,0,0,1,0,1,0,1,1,0,0,1,0,1,0,1],#[0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,-1,0],#[0,0,0,-7,-2,0,-13,0,-5,0,-1,0,0,0,0,0,-5,0,-1,0],#[0,0,0,-1,0,0,0,0,0,2,0,0,0,0,0,0,0,2,0,0],#[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],#[0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,-1,0],#[0,5,0,0,0,0,0,0,0,5,0,0,5,0,0,0,0,5,0,0],#[0,0,0,0,-4,0,0,0,-5,0,-1,0,0,-2,0,0,-5,0,-1,0],#[0,1,0,0,0,0,0,1,0,1,0,1,1,0,0,1,0,1,0,1],#[0,0,0,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0,-1,0]]
def key (a : Int) := (ms.toList.idxOf a)
def T (a b : Int) : Int := (tr.getD (key a) #[]).getD (key b) 0
def bad (k : Nat) : Bool := [1,3,5,6,7].contains k
def OK (a b : Int) : Bool :=
  (List.range 8).all fun i => !(a.natAbs.testBit i) ||
    (List.range 8).all fun j => !(b.natAbs.testBit j) || !(bad (i+j))
def emptyOfBad (a : Int) : Bool :=
  [1,3,5,6,7].all fun i => !(a.natAbs.testBit i)
def merge (a b : Int) : Int := Int.ofNat (((a.natAbs ||| b.natAbs)*2)%256)

theorem closed_under_branch_merge :
    ms.contains 0 && ms.contains 2 && ms.contains (-2) &&
      ms.all (fun a => ms.all (fun b => !(OK a b) || ms.contains (merge a b))) = true := by
  decide +kernel
theorem antisymmetric : ms.all (fun a => ms.all (fun b => T a b == -T b a)) = true := by
  decide +kernel

def ordinary (a b c : Int) : Bool :=
  !((a<0 && b<0) || (a<0 && c<0) || (b<0 && c<0)) &&
    OK a b && OK b c && OK c a
def active (a b c : Int) : Bool := emptyOfBad a && emptyOfBad b && emptyOfBad c
def check (a b c : Int) : Bool :=
  (!(ordinary a b c) || decide (T a (merge b c)+T b (merge a c)+T c (merge a b) ≤ 3)) &&
  (!(active a b c) || decide (24+T a 2+T b (-2)+T c (-2) ≤ 3))
/-- Ordered triples include every placement of the two strong outgoing ports. -/
theorem certified_star_inequalities :
    ms.all (fun a => ms.all (fun b => ms.all (fun c => check a b c))) = true := by
  decide +kernel

#print axioms closed_under_branch_merge
#print axioms antisymmetric
#print axioms certified_star_inequalities
end TwistSpacing
