# Pass 756 — almost-global mixed-track descent; polynomial rather than exponential stage cost

1 January 2027 UTC. **OPEN.** This sharpens the general one-stage partial refinement of [Pass 755](Pass-755.md). A mixed equal-price record family actually forces a constant lower ancestor on all but a bounded number of start slots, independently of the number of colors. Thus all mixed shift edges can be handled on one common interval with a **polynomial** slot loss instead of the previous repeated three-block restriction. A compatible pair of mixed-height incomparable tracks can use the same lemma. All deductions below are on actual physical paths and trees, without degree, density, minimum-order, expander or graph-order-enumeration input.

The residual isolated/mixed-height tracks are not automatically eliminated. We have a sharper way to process them when the required arithmetic comparisons are available, but not a uniform volume-growth theorem.

## 1. Almost-global pair lemma

Consider a finite sequence of ordered pairs \(v_0,\ldots,v_{n-1}\). Suppose that whenever \(|i-j|\ge k\), with integer k≥1, the two pairs agree in at least one coordinate.

**Lemma.** Either a coordinate is constant throughout the sequence, or a single pair value occurs at all but at most \(5k\) indices.

If there are no two values disagreeing in both coordinates, a coordinate is constant, by the pair-family fact from Pass 751 §1. Otherwise choose two opposite pairs at positions i,j. Necessarily |i−j|<k. The union of the two open k-neighborhoods of i,j in the index interval has at most 3k positions. At every other index the value is one of the two crossed pairs, since it must agree with both opposite pairs. If only one crossed value occurs there is nothing more to do (if the remainder is empty the claimed 5k error bound is vacuous). If both occur, fix an occurrence of one; all occurrences of the other must be at distance less than k from that occurrence, because crossed pairs disagree in both coordinates. Thus one crossed value occupies at most 2k−1 further positions. The other crossed value is now constant outside at most 5k exceptions. This proves the claim.

The bound is uniform in n, label multiplicities and the number of distinct names. In particular each such family has a coordinate constant outside at most 5k exceptional starts. This is much stronger than choosing just one of three disjoint witness blocks.

## 2. Apply it to actual mixed shift edges

Keep the common-height setup of Pass 755 §1: a simple path in an exact sphere of radius r with consistent physical tree parent arms. At height h≥1 the actual ancestor names are periodic modulo a dyadic s, indexed by complete slots. Choose D least dyadic at least s and strictly greater than 2h, d=D−2h, \(P_0=D/s\), and shift permutation \(\pi(i)=i+d\pmod s\) of residues. For a mixed shift edge i→j (different actual height-h nodes), the records from index i in successive slots to their endpoints at distance d have lower-name pairs as in Pass 755 §2. Records whose start slots differ by at least \(k=P_0+1\) have disjoint spine intervals. If both lower names differed, the two physical tree joins of length 2h and the two actual segments of length d would form a forbidden cycle of length 2D. Thus §1 applies.

On any long interval of complete s-slots, discard \(P_0+1\) slots at both ends when forming these records so that every endpoint is available. The source coordinate sequence is indexed by the start slot and the target one by its fixed shifted slot; the shift has magnitude at most P_0. Work on the common further-trimmed middle slot interval (remove \(2P_0+2\) at each end of the original interval). For each mixed directed edge, §1 gives one endpoint coordinate constant throughout this common interval except at most 5k slots. A translated target-coordinate exception set still has the same cardinality. This is a statement about the **actual immediate child** of the designated height-h node, not a numerical proxy.

Do this for all mixed edges at once. There are at most s such edges, so their total exceptional slots number at most
$$
                              E=5s(P_0+1)=5(D+s).
$$
Consequently the longest consecutive run of common middle slots containing no exceptional position has length at least its total remaining order divided by E+1. In particular, if a run of length F is desired, it suffices to start with
$$
                 \boxed{T\ge (E+1)(F+1)+4P_0+5}               \tag{1}
$$
complete slots. On that very same surviving interval, every mixed directed edge has an endpoint residue with a constant lower name. We did not perform s successive factor-three restrictions.

## 3. Same partial-refinement conclusion, now at polynomial stage cost

The rest of the structural deduction of Pass 755 §3 applies verbatim. Along edges whose height-h names agree, the two ancestor shifts d,d+D enforce a lower-name equality and lower-name periodicity modulo D whenever the residue participates in such an edge. A constant lower coordinate can be propagated around its same-color run by those equalities. The cumulative absolute slot displacement along a simple path of the permutation cycle is at most sP_0=D, so this propagation uses only additive margins. No incidence count or comparison at unrelated heights occurs.

For a desired L complete slots of the refined period D, take
$$
                      \mu=D+2P_0+2,\qquad
                      F=L P_0+2\mu+2P_0 .
$$
In (1) use this F. Trim μ original slots at each end, then align both ends to complete refined D-slots. There remain at least L of them. Every participating residue and every residue in a propagated constant run now has a specified actual periodic ancestor at height h−1 on these slots. Only nonparticipating, nonconstant residues remain unresolved. No two unresolved residues are adjacent in the permutation π (each mixed edge has at least one constant endpoint). Their number is at most s/2, as in Pass 755.

The difference from the previous partial refinement is its cost. Instead of the recurrence \(F_{\ell+1}=3F_\ell+3(P_0+1)\) repeated as many as s times, we have the single requirement
$$
            \boxed{T\ge (5(D+s)+1)(L P_0+2\mu+2P_0+1)
                                          +4P_0+5.}         \tag{2}
$$
For s≤4r and h≤r we still have D≤4r, so (2) is polynomial, e.g. O(r²(L+1)), in the radius and desired surviving length. If there are no mixed edges the original simple same-color trimming is cheaper still.

This does not make all the tracks lower. In particular one cannot apply the pure common-height lemma at the next height as if the unresolved positions had vanished from the line or already possessed lower ancestors.

## 4. Compatible incomparable mixed heights

The almost-global pair lemma is not restricted to a common height.

Suppose two residue tracks a,b modulo dyadic s have actual fixed incomparable ancestors of heights h_a,h_b≥1, and satisfy the arithmetic compatibility
$$
                            b-a\equiv-(h_a+h_b)\pmod s.      \tag{3}
$$
Take D the least dyadic at least s and strictly greater than h_a+h_b, and put d=D−h_a−h_b>0. From each start in track a the physical line segment of length d ends in track b. For two disjoint such records with both corresponding lower names unequal, their actual incomparable tree joins cost \(2h_a+2h_b\); the resulting simple cycle has length \(2d+2h_a+2h_b=2D\). Thus §1 applies and one of the two lower names is constant on all but \(5(D/s+1)\) record slots. In particular, as in (1) with one family instead of s, a polynomial-size starting window forces a consecutive interval of any prescribed L slots on which one of those two tracks descends.

This gives a separate useful descent rule for a mixed-height palette. Replacing a chosen incomparable ancestor by its actual child preserves incomparability with the other selected ancestors. If an iterative procedure can keep finding compatible pairs (3), the total height decreases by one at each step, at most qr times for q selected tracks. We do **not** assert that a compatible pair always exists. For some residue/height assignments the two endpoint values \(a-h_a\) and \(b+h_b\) need never agree for distinct roles; complete-gap cyclic assembly of Pass 753 is a different sufficient test in that setting.

## 5. Scope and controls

The [checker](check_pass_756.js) and [receipt](check_pass_756.txt) exercise 12,000 synthetic pair sequences, including 4,538 admissible globally constant-coordinate cases and 414 admissible almost-constant cases with the exceptional-position bound, plus 3,000 slot-budget checks. These are not enumerations of possible counterexample graphs.

Next: combine the now polynomial-size shift refinement with an exact mixed-height or palette method to handle the remaining isolated residues. Repeated descent through all r levels would now cost at most exp(O(r log r)) if the full refinement were licensed at each stage; that antecedent is unproved. The partial theorem removes an avoidable exponential factor from a single stage, not the fundamental obstruction to closing every ancestry level. The global ordinary radius floor remains six; no numerical vertex floor, unrestricted proof or counterexample is claimed.