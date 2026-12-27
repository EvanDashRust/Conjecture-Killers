# A subcubic qualifying core cannot be covered by pentagons

**Theorem.** In any finite simple subcubic graph J without a simple cycle of power-of-two length, put
\[
        n=|V(J)|,\qquad B=\sum_{v\in V(J)}(3-d_J(v)),\qquad
        z=\#\{v:v\text{ lies on no pentagon of }J\}.
\]
Then
\[
                          n\le180B+541z.                         \tag{1}
\]
Triangles and overlapping pentagons are allowed. There is no minimality or order condition. The proof uses the finite cluster classification and the [four-phase theorem and its proof](periodic_overlap.md), including the [menu check](check_periodic_overlap.py) and [independent review](period4_audit.md).

**Consequences for the small-core question.** Every nonempty subcubic [qualifying set](pass250_review.md#which-order-is-large) inducing a dyadic-free graph must have uncovered sites. A covered set has \(n\ge5\) and \(n\le180B\), contradicting \(100B\log_2(2n)\le n\). More precisely for \(n\ge5\) at least
\[
                   \frac n{541}\left(1-\frac{1.8}{\log_2(2n)}\right)
\]
sites are uncovered. Internal cycles alone count. A pentagon using the exterior cannot be assumed to survive in the core.

In a cubic host the deficit of an induced shore is its physical edge cut. Thus the following ceilings apply independently to either covered shore, including with no restriction on the structure of its exterior.

| Physical cut | Covered shore order at most | Triangle-free covered shore order at most | Qualifying shore order at least, with parity |
|---:|---:|---:|---:|
| 2 | 360 | 80 | 2452 |
| 3 | 540 | 120 | 3877 |
| 4 | 720 | 160 | 5356 |

The last column is an arithmetic necessity. The first two columns require dyadic exclusion and full internal pentagon coverage. Neither column bounds an arbitrary exterior or the order of a least counterexample.

## One additional piece

Assume first \(z=0\). Take the edge union of all triangles and pentagons in J. The [seven-piece classification](six_clusters.md#pieces-and-their-turns) and [ear check](six_audit.md) apply unchanged at maximum degree three. In fact the closure check uses only the *upper* degree bound and square and octagon exclusion. In the seven listed types, T, R2, R4 and R6 each have a site on no internal pentagon, hence on no pentagon at all. The only possibilities are P, X, and R5. No further edge internal to one piece is possible by the socket test there. Empty sockets are counted in B.

P and X use the same notation as for [four phases](periodic_overlap.md#the-four-phases). Call R5 here R. It has edges \(01,12,20,13,34,45,50,26,64\) and sockets 3,5,6. Call any of its turns h. Each gives **all** prices 3 through 7, including one seam. In particular its price list contains b of X. With every turn of P,X,Y,Z,W or R this h gives a power on a double connection. Thus none of the fusions in the earlier proof involves R. The quotient after fusions is again simple.

Allow all R turns as normal non-P turns, with unchanged phase or the optional interchange of 1 and 2. Every first-return price test from the earlier proof applies, since we may restrict any h to the b prices. In particular a missed return containing R has exactly one R, all other sites P, and has prices htt or hpppp. The latter contains 16 since \(3+5+2+2+2\) can be increased by two at h.

At each R at most one triangle of type htt occurs. Any two such triangles would share an R seam since R has only three. Their other edges form a four-cycle with prices h,t,t and either p or t. Both hit 16. For each such triangle disable its pair at R for phases 0 and 3 only. If R is the arbitrary pivot there would be two successive prescribed t turns, impossible. Otherwise h would be immediately after t, arriving at phase 0, or immediately before t, leaving at phase 3. This blocks the remaining exception. All the earlier P and X costs are unchanged.

## Paying for the exceptional triangle

Write \(R_0\) for the number of R sites and s for the number with a disabled pair. In the [independent-arrival count](periodic_overlap.md#counting-oriented-states), at R the phases 1,2 form two copies of each socket with all conflicts between different sockets. They cost at most two. With all pairs present the 0,3 block costs three by a cyclic permutation of the sockets. Losing a pair leaves a path of two edges on the socket set. Its two copies have a matching of size two between them, so the cost is at most four. Thus an ordinary R pays five against six available incidences in the count, and one with the triangle pays six. Each such exceptional R uses two edges to actual P sites, so \(2s\le5P_0\).

The same phase argument now gives
\[
                  2B\ge P_0/4+X_0/2+5Y_0/4+2Z_0+W_0+R_0-s.
\]
The order paid by P sites and exceptional R sites is at most
\(5P_0+7s\le(45/2)P_0\). Multiplying the inequality by 90 therefore covers these and every other piece including ordinary R. This proves \(n\le180B\) for \(z=0\).

For general J delete the z sites on no pentagon. Each remaining site still lies on one, and the remaining deficit is at most \(B+3z\). Add the deleted sites back to the **count** to obtain (1). No degree-preserving deletion in a minimum comparison has been assumed.

## Arbitrary maximum degree

There is also an explicit, weaker incidence conclusion without a maximum-degree bound. In a finite simple dyadic-free graph write \(B=\sum(3-d(v))_+\) and \(I=\sum_{d(v)\ge4}d(v)\). Remove the high vertices. This deletes at most \(I/4\) vertices and increases the total deficit by at most I. Among the remaining sites a newly uncovered one was on a pentagon with a high site. Along that pentagon it lies at distance at most two from a nearest high site. For any incidence out of a high site there are at most three such low sites, counting its low endpoint and at most two further neighbors. Thus the uncovered count is at most \(z+3I\). Applying (1) after removal proves
\[
                         n\le180B+541z+1804 I .
\]
This controls incidence mass, with no inference of many distinct high sites. At a nonempty qualifying core it still allows high sites or vertices on no internal pentagon. In particular it gives no descent in the uncovered case.

## Reproduction

[Local controls](check_covered_core.py) and [receipt](check_covered_core.txt) verify the coverage table and the R contacts. Use the following commands from this directory, with assertions enabled.

~~~sh
python -B check_six_clusters.py
python -B check_six_audit.py
python -B check_periodic_overlap.py
python -B check_period4_audit.py
python -B check_covered_core.py
~~~

The graph proof is written, with finite calculations. The earlier Lean statements on phase and count inequalities concern the triangle-free proof. They do not certify this theorem.
