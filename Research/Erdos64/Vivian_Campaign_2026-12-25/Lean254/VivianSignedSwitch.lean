import VivianModulePrices
import VivianAdjustableAssembly
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical

variable {V : Type*}

/-- A two-price switch with a possibly negative signed price change.
Both routes are physical simple paths with fixed endpoints and support. -/
def SignedSwitch (G : SimpleGraph V) (u v : V) (A : Set V) (base : Nat) (δ : Int) : Prop :=
  ∃p q : G.Walk u v,p.IsPath∧q.IsPath∧p.length=base ∧
    (q.length:Int)=(base:Int)+δ ∧
    (∀w∈p.support,w∈A)∧(∀w∈q.support,w∈A)

theorem signed_switch_reverse_choice (G : SimpleGraph V) (u v : V) (A : Set V)
    (p q : G.Walk u v) (hp : p.IsPath) (hq : q.IsPath)
    (hpA : ∀w∈p.support,w∈A) (hqA : ∀w∈q.support,w∈A)
    (d : Nat) (hd : q.length=p.length+d) :
    SignedSwitch G u v A p.length d ∧ SignedSwitch G u v A q.length (-(d:Int)) := by
  constructor
  · exact ⟨p,q,hp,hq,rfl,by exact_mod_cast hd,hpA,hqA⟩
  · exact ⟨q,p,hq,hp,rfl,by omega,hqA,hpA⟩

/-- Signed prices add under physical concatenation. Both negative
and positive local changes retain actual path lengths, not abstract
negative lengths. -/
theorem append_signed_switches (G : SimpleGraph V) (u v w : V) (A B : Set V)
    (a b : Nat) (δ ε : Int)
    (hA : SignedSwitch G u v A a δ) (hB : SignedSwitch G v w B b ε)
    (hd : ∀z∈A,z∈B→z=v) :
    SignedSwitch G u w (A∪B) (a+b) (δ+ε) := by
  obtain ⟨p,q,hp,hq,hpa,hqa,hps,hqs⟩ := hA
  obtain ⟨r,s,hr,hs,hrb,hsb,hrs,hss⟩ := hB
  refine ⟨p.append r,q.append s,?_,?_,?_,?_,?_,?_⟩
  · exact Erdos64VivianAssembly.isPath_append_of_disj hp hr (fun z hzp hzr=>hd z (hps z hzp) (hrs z hzr))
  · exact Erdos64VivianAssembly.isPath_append_of_disj hq hs (fun z hzq hzs=>hd z (hqs z hzq) (hss z hzs))
  · simp [SimpleGraph.Walk.length_append,hpa,hrb]
  · simp only [SimpleGraph.Walk.length_append,Nat.cast_add,hqa,hsb];ring
  · intro z hz
    rcases walk_support_append_mem p r hz with hz|hz
    · exact Or.inl (hps z hz)
    · exact Or.inr (hrs z hz)
  · intro z hz
    rcases walk_support_append_mem q s hz with hz|hz
    · exact Or.inl (hqs z hz)
    · exact Or.inr (hss z hz)

/-- Once an actual signed block has net +2, it is precisely a one-flip
adjustable physical family; existing interval concatenation then applies. -/
theorem signed_two_is_adjustable (G : SimpleGraph V) (u v : V) (A : Set V) (a : Nat)
    (h : SignedSwitch G u v A a 2) : AdjustableFamily G u v A a 1 := by
  obtain ⟨p,q,hp,hq,hpa,hqa,hps,hqs⟩ := h
  intro k hk
  have hcases : k=0∨k=1 := by omega
  rcases hcases with rfl|rfl
  · exact ⟨p,hp,by simpa using hpa,hps⟩
  · exact ⟨q,hq,by omega,hqs⟩

/-- Arithmetic endpoint of the fan argument: three consecutive gaps
sum to the cycle length. A divisor of all three signed price differences
therefore divides the cycle length itself. -/
theorem fan_gaps_force_cycle_divisibility (g l d₁ d₂ d₃ : Int)
    (hs : d₁+d₂+d₃=l) (h₁ : g∣l-2*d₁) (h₂ : g∣l-2*d₂) (h₃ : g∣l-2*d₃) :
    g∣l := by
  have hd := dvd_add (dvd_add h₁ h₂) h₃
  have he : l-2*d₁+(l-2*d₂)+(l-2*d₃)=l := by omega
  rwa [he] at hd

/-- Chorded-cycle signed price divisibility gives the required gcd
dividing 2, provided the three fan-based cycle divisibilities hold. -/
theorem chord_cycle_divisibility_two (g l l₁ l₂ : Int)
    (hL : l₁+l₂=l+2) (h : g∣l) (h₁ : g∣l₁) (h₂ : g∣l₂) : g∣2 := by
  have hd := dvd_sub (dvd_add h₁ h₂) h
  have he : l₁+l₂-l=2 := by omega
  rwa [he] at hd

#print axioms append_signed_switches
#print axioms signed_two_is_adjustable
#print axioms fan_gaps_force_cycle_divisibility
#print axioms chord_cycle_divisibility_two
end VivianPortFlow
