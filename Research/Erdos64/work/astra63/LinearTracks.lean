import Std

/-!
Arithmetic in linear_tracks.md. In the final count, all samples
have equal weight. In order_bound use D=2048^p and scale n,p,good
by D and all raw sums by 2048^2, keeping every input integral.
The geometric construction and partition into intervals are written.
-/
namespace Erdos64.LinearTracks

theorem cycle_load {k a lower upper : Nat} (marks : 2 ≤ k)
    (slack : 2*a + 2*lower ≤ upper + 3*k)
    (miss : a ≥ 3 → upper < 2*lower+10) : a ≤ 4*k := by omega

theorem forest_count {r b q : Nat} (trees : b ≤ r)
    (ends : 4*r ≤ 2*b+2*q) : b ≤ q := by omega

theorem sample_bound {m q b c heavy X : Nat}
    (bridges : b ≤ q) (mass : c ≤ 8*m) (long : 64*heavy ≤ c)
    (charge : X ≤ 2*q+2*b+2*heavy) : 4*X ≤ 16*q+m := by omega

theorem eligibility {n p good short forward backward : Nat}
    (covered : n ≤ good + short + forward + backward)
    (ends : short ≤ 128*p)
    (forward_bill : 1024*forward ≤ 128*n)
    (backward_bill : 1024*backward ≤ 128*n) :
    3*n ≤ 4*good + 512*p := by omega

theorem local_sampling {bad all good : Nat} (account : all ≤ bad+good)
    (union_bound : 2048*bad ≤ 1024*all) : all ≤ 2*good := by omega

theorem order_bound {n p good sumX sumQ sumM : Nat}
    (eligible : 3*n ≤ 4*good + 512*p)
    (marks : sumM = n)
    (paths : sumQ = 2048*p)
    (surviving : good ≤ 2*sumX)
    (sample : 4*sumX ≤ 16*sumQ+sumM) : n ≤ 66048*p := by omega

theorem fill_site {k a whole filled : Nat}
    (outside : a ≤ 1) (whole_eq : whole=a+k)
    (whole_low : 4 ≤ whole) (filled_low : 4 ≤ filled)
    (capacity : filled+k ≤ a+6) :
    a=1 ∧ k=3 ∧ whole=4 ∧ filled=4 := by omega

#print axioms cycle_load
#print axioms forest_count
#print axioms sample_bound
#print axioms eligibility
#print axioms local_sampling
#print axioms order_bound
#print axioms fill_site
end Erdos64.LinearTracks
