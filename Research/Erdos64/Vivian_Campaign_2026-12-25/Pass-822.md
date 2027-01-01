# Pass 822 — Broken Chain: balanced partitions force a common dyadic, and an exact scale-phase obstruction

**Status: legitimate family-wide alignment in a new range, plus an exact arithmetic obstruction to non-dominant dense component menus.** This pass does not infer a common exponent for arbitrary smaller comparisons. Instead it finds an actual partition into two legal smaller rings whose price ranges independently admit only the same dyadic, forcing the missing original cycle. This yields an unconditional explicit inequality on the total charged price extrema and largest individual component prices. Coupled with the finite uneven-sumset lemma it isolates a precise dyadic-scale phase condition when no component dominates total prices and actual menu cardinality is sufficiently large. The global large-receiver dominance branch remains open.

## 1. Additional legal small subrings (one or two pieces)

Retain the exact maximal-class ring of Pass 816. For each real physical component define its charged terminal menu X_i=1+L_i (singleton defect has X_i={1}), and keep all actual port names distinct where they are originally distinct.

Two chosen nonsingleton pieces can form a genuinely simple ring with two ordinary crossing edges. They have distinct real ports on each side. An interface contract/identification of one pair is also legal: the other link still has different actual endpoints. If both pairs are identified, the two original pieces share exactly their distinct ports. The only possible duplicate edge is their common port-to-port edge, if both had it. Suppress the duplicate, retaining one copy. Both shared ports then have degree at least three (each had degree at least two within each piece, merging gives at least four, and duplicate suppression costs one). The sole possible original internal q is retained or removed with its piece; no extra low site is created. Every cross-piece simple cycle uses actual passages between the shared ports; the duplicate single edge cannot form a physical two-cycle, and any cycle using that edge stays in one piece. Thus even in this last case every forced dyadic not already internal is in
\[
                             X_i+X_j-c
\]
where c=0,1,2 is the number of identified interfaces. Values below three may be formal and are never treated as cycle witnesses. Whenever the physical graph so built has strictly smaller order, minimality forces a real dyadic at one of these prices. One may subdivide a retained real join by a fresh bivalent when no original defect remains, increasing the price and the order by one; again use only if the resulting order is strictly smaller than N.

One nonsingleton ordinary component can likewise be closed by a genuine added terminal edge if that edge is absent, or by a real two-edge path with one fresh bivalent if there is strict order slack and no internal q. The former forces D∈X_i, the latter D∈X_i+1. When the two ports are at distance at least three, identify them directly: no loop or duplicate is introduced, the merged degree is at least four, and a forced dyadic opens into a real terminal path of original price D (hence D+1∈X_i). That last comparison also permits the original internal q. Adjacent-port or common-neighbor surgeries require their actual degree check and are not automatically licensed by this distance-three case. These one-piece comparisons are the exact finite comparisons of terminal_comparison, noted to emphasize their inclusion in the larger family.

The balanced comparison below uses only two-or-more nonsingleton pieces, **all joins real**, no fresh defects or identifications. Its legality is thus unaffected by the special small-ring complications.

## 2. Exactly balancing two actual smaller rings

Let the original charged extrema be
\[
               A=\sum_i a_i,\quad B=\sum_i b_i,\quad
               H_a=\max_i a_i,\quad H_b=\max_i b_i
\]
with \(a_i=\min X_i,b_i=\max X_i\). Let n_0 be the number of nonsingleton pieces and assume n_0≥7 (the sole possible singleton q uses price one). Use the real vectors
\[
                                (a_i,b_i,\mathbf1_{\text{nonsingleton }i}) .
\]
Initially give every vector coefficient 1/2. The exact three-coordinate dependence argument of Pass 815 reduces this fractional point, preserving all three sums, to at most three fractional entries in the unit box. Round those entries to their nearest endpoint (ties arbitrarily). This partitions the original actual pieces into J and its complement K, with
\[
 \begin{split}
       |A_J-A/2| &\le 3H_a/2,\\
       |B_J-B/2| &\le 3H_b/2,\\
       |n_{0,J}-n_0/2| &\le 3/2 .
 \end{split}
\]
The same inequalities hold for K. Both groups contain at least two nonsingleton pieces, and neither is the whole ring. Reassemble each independently by ordinary real links, retaining the particular pieces' original vertices and the sole possible q only in its own group. Each is a strictly smaller admissible graph. If it contains a singleton q, that is simply a two-edge connection through the original singleton as before. For two nonsingleton pieces the legality follows from §1. No interaction between the two comparison graphs is used: we lift their respective cross-cycle price choices only through the original ring's independent actual passages.

Now suppose there is a dyadic D≥4 satisfying
\[
                         \boxed{\,A>D+3H_a,\qquad
                                  B<4D-3H_b.\,}                \tag{1}
\]
Every attainable crossing price of **each** smaller ring is then strictly between D/2 and 2D. Since no internal cycle of its unchanged constituent pieces is dyadic, minimality forces a dyadic in that crossing menu. The only possible dyadic in the indicated open interval is exactly D. Thus
\[
                           D\in \sum_{i\in J}X_i,\qquad
                           D\in \sum_{i\in K}X_i .
\]
These two real independent choices of piece passages therefore give \(2D\in\sum_i X_i\), a forbidden physical original cross-cycle. This is genuine **forced common-exponent alignment**. The exponent was not selected probabilistically or equated across arbitrary shortening witnesses.

We have proved the following **unconditional necessary numerical condition for any actual large series ring**:
\[
                  \boxed{\text{No dyadic lies in }
                   \left(\frac{B+3H_b}{4},\, A-3H_a\right).}   \tag{2}
\]
It does not use global order, slope, maximum degree, terminal gap or bounded-bank assumptions. A single price-dominant component may make this interval empty; this is a real residual case.

## 3. Packet alignment and flexible bounded-type balancing

The same exact argument permits more than two groups. Partition the physical pieces into any legal smaller subrings J_1,...,J_r, each with an optional admissible net joining shift s_i (positive only where the degree and strict-order comparison permits). Suppose the whole range of each shifted crossing menu contains just one possible dyadic D_i≥4, as certified by lying strictly between D_i/2 and 2D_i. Each comparison forces that D_i, so the original menu contains
\[
                           \sum_i (D_i-s_i).
\]
If that integer is a power of two, contradiction. In particular the D_i need not coincide if their actual binary sum, after the explicit shifts, hits a power. This gives a concrete arithmetic test on legal partitions and all such shifts; the shift s_i is not silently assumed to cancel.

A useful exact way to find a balanced partition in the thin-corridor setting is to retain one fixed ordinary type with many repetitions. Suppose its charged extrema are a,b and there are h occurrences. Fix any tentative partition of all other actual components into groups J_0,K_0. Place x of the identical copies in J and h−x in K. To force the same D in both unshifted smaller rings it suffices to choose an integer x in [0,h], with both groups legal, satisfying
\[
 \begin{split}
 A_{J_0}+xa>D/2,\quad & B_{J_0}+xb<2D,\\
 A_{K_0}+(h-x)a>D/2,\quad & B_{K_0}+(h-x)b<2D.
 \end{split}                                                    \tag{3}
\]
Equivalently x is constrained to an explicit intersection of two strict lower and two strict upper intervals. Reversing the order or permuting the real pieces suffices to realize the partition; no physical modification of any menu is needed. Thus repeated copies supply **fine arithmetic balancing**, rather than a presumed common exponent independent of their prices. If no x is legal, (3) gives an explicit skew of the complementary receiver extrema or a dyadic phase obstruction.

## 4. A separate exact menu-cardinality charge (no proportional margin)

Consider every nonsingleton actual piece's normalized menu X_i−a_i. Its width is \(w_i=b_i-a_i>0\). The finite terminal-comparison gcd theorem applies even to the sole possible exceptional piece with q internally: both ports at least two, other sites full except possibly one bivalent, order strictly below N. Thus the difference gcd is one for each nonsingleton as in [terminal_comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths). Singleton q has width zero and is charged in A,B with price one; it is omitted from the nonconstant sumset list.

Put
\[
 W=B-A,\qquad H=\max_i w_i,\quad L=\sum_i(|X_i|-1),\qquad E=B-2A.
\]
The strict finite full_third and site_deficit additive comparisons give \(E\ge2m-3\) for m actual pieces including a possible one exceptional (as in Pass 816); for m≥7, E≥11. In particular W≥E>0.

Use the exact [uneven sumsets lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/uneven_sumsets.md#an-uneven-sumset-test), which concerns finite integer sets of widths at most H and gcd one; it is the Kneser/residue interval argument, not an asymptotic graph power estimate. When the indicated interval is nonempty, the actual sum contains every integer in
\[
                  [A+12HW/L,\quad B-12HW/L].
\]
If \(L\ge72HW/E\), then L≥72H and the integer endpoint loss \(c=\lceil12HW/L\rceil\) satisfies \(c\le E/6+1\le E/3\). Consequently [A+c,B−c] has upper endpoint at least twice its lower endpoint and (A≥4 in our many-piece ring) contains a dyadic. It lifts literally. Therefore every such actual series ring has the necessary exact inequality
\[
                       \boxed{\quad L<72 HW/E.\quad}            \tag{4}
\]
No claim that L is a fixed fraction of W has been imported. This is useful because it is expressed in **actual measured menu cardinalities** and additive margins, not the disputable uniform ordinary proportional margin that was used in Pass 668/669.

## 5. Combined phase-lock for dense non-dominant menus

As a conditional application, if \(L\ge\beta W\) for some fixed positive β, then (4) forces \(E<72H/\beta\le72H_b/\beta\). The finite graph theorem linear_terminal_unbounded is a potential source of such a β, but we retain the explicit cardinality condition here: the direct source was previously reviewed for uniformity, not every linked narrow-decoration dependency independently certified. No claim of a universal density theorem is needed for the implication.

Let D be the largest dyadic strictly below A (A is not dyadic, being an actual crossing price). Then \(D<A<2D\). From (2), either \(A-D\le3H_a\), or \(B\ge4D-3H_b\). In the latter case,
\[
                   2D-A\le(E+3H_b)/2
                             <(36/\beta+1.5)H_b .
\]
Thus under the explicit density hypothesis the true total shortest crossing price is within O_β(H_b) of a power of two. If H_b=o(A), it approaches a dyadic *in relative error*, despite having no power in its actual menu. Moreover B−2A=O_β(H_b). This phase locking is forced by combining independent smaller-ring comparisons and exact additive sumset coverage, without assuming any common exponent ahead of time.

For the specific large bounded bank from Pass 815, a second exact restriction is available: if A_B,B_B are its charged extrema, C its constant seed error, W_B=B_B−A_B, then fixing all other menus at minima gives actual interval [A+C,A+W_B−C]. Hence if a next dyadic lies above A by a distance in [C,W_B−C], it is forbidden; similarly at the upper fringe by fixing the complements at maxima. This states precisely which phase offsets are compatible with the bounded-bank interval. A price-dominant high-gap receiver with H_b≫W_B can still escape these phase tests, and (4) does not bound its gap or order.

## 6. Scope and next use

Equations (2), (3) and (4) are new exact comparisons independent of the disputed signed slope, with the gcd theorem and explicit finite sumset lemma as indicated. They prove alignment in a broad price-balanced regime rather than assuming it. They do not bound every large ring: the large physical receiver identified in Passes 816–819 may dominate total minimum/maximum prices, and when a ring is phase-locked the intervals of possible dyadic comparisons can still split across scales. Destroying that remaining concentrated physical receiver, or finding an actual cheaper motif that makes (3) feasible, remains the target. A menu-cardinality/relative-price restriction is not an absolute graph-independent class-size bound.

## Controls

[Deterministic exact controls](check_pass822.js) perform rational three-coordinate half-rounding, verify the unique power restriction and alignment using enumerated abstract menu sums, and test two-piece contractions including physical duplicate-edge suppression against actual simple-cycle length sets. [Receipt](check_pass822.txt). The graph examples are synthetic, not dyadic-free counterexamples.
