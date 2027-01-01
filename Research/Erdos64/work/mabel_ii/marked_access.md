# Cheap entrance past slots with long series lists

1 January 2027 UTC. We generalize [priced access](priced_access.md). Its fixed cap on every undesignated slot is replaced by a fixed cap **or** a true interval with a positive proportional margin. This allows access to a large individual raw child even if a path to it must first cross long strings of smaller bodies.

## 1. Statement

Use a rigid opening in a physical derivation of an ordinary raw of maximum p, strictly below N. In a connected logical subgraph F with at most a fixed k sites missing host incidences, name any two distinct vertices u,v. Keep every used slot whole, with its genuine price set A, minimum d and maximum b including units. Color some slots green. On every other slot require one of
\[
           b\le J,\qquad E(A)=\max_{[l,h]_{\mathbb Z}\subseteq A}(h-2l)
                                                         \ge\delta b
\]
at fixed \(J,\delta>0\). Let D be the least actual u,v price, and H the least such price visiting **some** green slot, if that is possible. Then, for absolute \(c>0\),
\[
                     H-D\le C_{k,J,\delta}\,p\,2^{-c\sqrt{\log_2(2+p)}} .
                                                                  \tag{1}
\]
In particular one may color just those slots having an immediate raw of order above a specified fixed bound, or of true maximum above a specified fixed bound, by [bounded children](repeated_sections.md#2-the-bounded-child-test) and the [price-to-order bound](../astra63/mixed_price_barrier.md#1-law-and-conclusion). There is no bound on the individual undesignated maxima in (1).

More generally, the same conclusion follows if the nongreen slots satisfy
\[
                         E(A_e)\ge\eta d_e-C_0                    \tag{2}
\]
for some fixed \(\eta>0,C_0<\infty\), and **every retained nongreen region** as in the growth step below admits a marked logical order bound with a common constant. In particular this includes all four fixed alternatives of [the relative comparison](../astra63/relative_interval_slots.md#1-setting-and-result), allowing a unit at any maximum and guarded intervals of arbitrarily low relative height. Indeed a guarded interval of ratio above \(\theta>2\) has \(E\ge(\theta-2)d\), and a true unit gives \(d=1,\ E\ge-1\). Use the actual order-preserving donor comparison only for marked logical loss.

## 2. A long enough starting path at low price

We specify both changes to [the two-child recursion](priced_access.md#2-one-test-and-its-green-ears). Write \(T=p2^{-c_0\sqrt{\log_2(2+p)}}\) for the error from [splitting stars](split_mesh.md#1-statements). Increase T by a fixed factor as needed. Suppose \(B=H-D\) has \(B/\sqrt{pT}\to\infty\). At every test in the recursion with current minimum \(D'\), green minimum \(H'\) and \(H'-D'\ge B/4\), take a cheapest logical path Q and another path P whose cost at true minima is between \(D'+T\) and \(D'+C T\). The first-exposure estimate of star splitting works for arbitrary designations. Both paths avoid all green edges.

For \(\eta=\min(1,\delta)\) every nongreen edge has
\[
                         E(A_e)\ge\eta b_e-2J.
\]
Indeed a minimum singleton pays the cheap case. The symmetric difference of the **logical** paths Q and P is even. Decompose it into simple circuits before adding any prices. Each such circuit is real, so that the sum of the individual best excesses on it is negative. Consequently
\[
      T\le \sum_{e\in P\triangle Q} b_e
                          \le (2J/\eta)(|E(P)|+|E(Q)|).
\]
Choose the longer path in logical edge count as the reference. It has \(\Omega_{J,\delta}(T)\) actual logical sites and price at most \(D'+O(T)\) at minima. We do not bound the charge on their common edges. Under the generalization (2), use \(d_e\) in both sums in place of \(b_e\), and \(C_0/\eta\) in place of \(2J/\eta\). The difference in path costs is still bounded by the sum of minima on the symmetric difference.

Any green proper ear costs at least \(B/5\) by substitution on this reference. The marked transversal, return core R and set-aside joint argument of [priced access §§2–3](priced_access.md#3-many-close-approaches-even-at-unbounded-order) are unchanged. Their order bound on simple paths is \(20p\), including the nongreen edges. In the growth step for a set missing the colored joints, use [marked slot loss](../astra63/marked_slot_loss.md) at \(J,\eta\) on the retained region, all of whose slots are nongreen. This supplies the same inequality with a new constant. The reference length just proved suffices to repeat that growth after \(p^{o(1)}\) previous short approaches and set-aside joints. We get as many approaches as there, individually with \(O_{k,J,\delta}(\sqrt{p\log(2p)})=o(T)\) **logical** steps. All lie in R and so are nongreen. Their physical costs still have to be paid.

## 3. Pricing the approaches on the repeated-label cycle

Use the same grouping by final label, T-bin in true minimum length on the reference, and side of an on-reference label. As in [the two actual children](priced_access.md#4-resetting-the-price-by-using-the-same-actual-label-twice), we obtain two approaches \(P_1,P_2\) to different joints, two children with common last label z, and a reference span of minimum length at most T. They give one simple cycle, with independent true choices on the two children and the approaches. If z is on the reference it is outside the span. Denote the two children's minimum costs by \(d_1,d_2\). They have at most three missing stars each.

Use [the signed subgraph bound](split_mesh.md#1-statements) on the two child terminal menus, the individual excess estimate in §2 on the two approaches, and a fixed price on the span. By dyadic exclusion,
\[
 \gamma(d_1+d_2)+\eta\sum_{e\in P_1\cup P_2} b_e
       \le O(T)+2J(|E(P_1)|+|E(P_2)|)=O_{k,J,\delta}(T).
\]
This pays for **both physical approaches**, even if each one by itself would have an unbounded price per logical step. With (2) the same estimate uses \(\sum d_e\) on the left and \(C_0\) per step on the right. Only the minima of the approaches are used in reentry. Now either child may be used for a green route and the other, when needed, at its minimum. The reference and both approaches outside the chosen child cost at most \(D'+O_{k,J,\delta}(T)\). Therefore the two children again have minimum \(O_{k,J,\delta}(T)\) and green minimum at least \(H'-D'-O_{k,J,\delta}(T)\). A direct child is ruled out by the signed individual-slot minimum.

The [continuation argument](priced_access.md#5-the-arbitrary-path-contradiction) now gives a path of cost exceeding \(20p\) after \(\lceil100p/B\rceil\) levels. Its use of distinct joints, common label and degree at the other terminal is the same. The estimates stay uniform since \(pT=o(B^2)\). Thus \(B=O_{k,J,\delta}(\sqrt{pT})\), proving (1).

This argument does not grant (1) for arbitrary isolated prescribed edges. The complement of the green set was tested both for [marked loss](../astra63/marked_slot_loss.md) and for a physical signed bill on a circuit. A small subgraph may lack any route visiting a green edge.
