# An assigned entrance with no proper power to any exterior contact

31 December 2026 UTC. This further separates the [failed-fold obstruction](unavoidable_hub_fold.md) by whether a linear family of components has macroscopic logical length. The evidence for a power at **some other** foot need not pay at the entrance in this theorem.

## 1. Statement

Use exactly the common-endpoint hypotheses and measured path P of [the unavoidable fold](unavoidable_hub_fold.md#1-conclusion). Write n for the logical order of this opening. After subselection one of the following holds.

* There are \(\Omega(M)\) different components in the failed-fold outcome, with different assigned contacts on P, each containing a proper path between a P site and y of \(\Omega(M)\) logical steps. In particular \(n=\Omega(M^2)\).
* There are \(\Omega(M)\) different components W in that outcome, with their own distinct assigned x on P, in which **no proper path from x to any other contact has power length**. This includes the contact y. Each W still supplies a proper power from a **different** P contact to y, and the two-arm power through y.

Here 'proper' requires the open interior to lie in W, avoiding all other contacts. All such openings have physical length at least two. Both conclusions allow an arbitrary degree at each contact. Under \(n=o(M^2)\) only the second outcome is possible.

## 2. The cost of four possible conflicts

Use a group of t different sites on a genuine path, \(1\le t\le4\), each offering one arm to y of power price \(Q_i\); the arms in this group need not be independent. Write
\[
            F_i=i+Q_i,\qquad G_i=i-Q_i+S
\]
with i the actual site coordinate and S any common integer shift. The two-sign count, adding the numbers of different values **separately** in the two signs, is at least \(t+1\). Indeed the pairs \((F_i,G_i)\) differ since their sum recovers the position. Thus the counts have product at least t. The only possible shortfall would be four sites filling a two-by-two array. In that case the four powers are of the form
\[
                         (F_j-G_l+S)/2,\qquad j,l=1,2 .
\]
Their two diagonal sums agree. Two powers of two summing to the same number as two others must agree as multisets, including the equal-summand case by binary expansion. This would equate two entries in one row or column, impossible.

For a count of the **union** also ensure there is no cross-sign collision inside a group. This is automatic when the group has small span compared with a shift exceeding twice the largest price, but need not follow in general. Instead take the shift below from a long list of eligible dyadics. Every group of at most four records forbids at most sixteen shifts for its internal cross-sign equalities. Thus with a growing number of shifts to choose from, all but a vanishing fraction of the groups can avoid such collisions simultaneously.

## 3. Using the new count

Use the preparation and assignment of [unavoidable hub fold §2](unavoidable_hub_fold.md#2-preparing-the-assignment), retaining up to four assigned positions per W. In that proof allow the components with no proper P power and a failed first fold to remain. The projection and other price bounds use the actual common y. In particular all component nonbare bills are \(o(M)\) outside \(o(M)\) records by the macroscopic access test. Here no upper bound on the bare length of a y passage is being presumed.

If any positive fraction of the failed components has a y-to-P power above \(\delta M\) for fixed positive \(\delta\), take one such arm per component. The open interiors are disjoint and avoid P and y. Their nonbare contributions are \(o(M)\), so each has \(\Omega(M)\) logical internal sites. This gives the first outcome, even using only power paths. Otherwise discard \(o(M)\) components so that these costs are uniformly \(o(M)\).

Suppose the second outcome fails as well. Omit \(o(M)\) components having any assigned x without a power to y, since a component in this family has no proper power between P sites. In every remaining one the assigned sites can therefore use individual power offers. Keep only those assigned sites that survive on the final replacement path of [unavoidable hub fold §5](unavoidable_hub_fold.md#5-installing-a-cover-of-all-the-proper-hulls). In particular any lying in the open interior of a replaced piece can be dropped if that site disappears. The supports of these new offers belong to the original components of their own type and are private from all the replacement supports and other offers except at y. They avoid the final path except at their own origins. They may conflict with each other inside their own group of size at most four.

The same preparation gives at least \(|V(P')|-|V(P)|/30-o(M)\) offers in total. Their power prices are uniformly \(o(M)\). Take a common dyadic S greater than twice the largest price but still \(o(M)\). The number of allowable shifts can be made to tend to infinity by letting the upper cutoff divided by M go to zero sufficiently slowly. Choose S to lose \(o(M)\) groups in the internal cross-sign test of §2, working on the separate real portions of the path if a formal step occurs. Each surviving group pays at least \(5/4\) different images per offer, including at most four internally conflicting positions. Matched ordinary pairs from the original argument pay at least \(3/2\) per offer, and repeated origins there have distinct powers. All comparisons across groups are the true doubled powers or the real shift test as before. Thus at least
\[
                  \tfrac54\bigl(|V(P')|-|V(P)|/30-o(M)\bigr)
\]
different positions are required in a range of size at most \(|V(P')|+o(M)\), counting real portions separately. This contradicts \(|V(P')|=|V(P)|-o(M)\). Neither the shift chosen in this last test nor an offer in a discarded group has to be the one used for the earlier fold tests.
