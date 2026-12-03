# Odd-order winding separation

Let two disjoint poles have nonzero single-coedge twists in a finite abelian covering group of odd order. Both may be H7A with any of its nine possible twist edges, or H15 with its twist on its central representative 56. Suppose they are joined by a simple quotient path with at most three intermediate poles, each untwisted. Then the cover contains a simple cycle of length a power of two.

## The winding test and simplicity

Choose simple circuits through the two twisted edges, of lengths c and f. Join them by stems from the corresponding ports and the intervening path. Each stem meets its circuit just at its endpoint. Orient the two circuits so their voltages are the specified nonidentity t,u; the sign can also be reversed when needed. Ground one joining route, and measure both voltages on its transported sheets. The two circuits and joining path have disjoint interiors. Because the sheet group is abelian the two circuit voltages in these coordinates are unaltered by changes of joining route.

For positive integers k,j, suppose no i·t vanishes for 1≤i≤k and no i·u vanishes for 1≤i≤j. The k consecutive laps on the first side visit its root on the k+1 distinct sheets 0,t,…,kt. Its internal vertices have one distinct sheet per traversed lap. The corresponding j laps on the second side have the same property.

When kt=±ju, orient the second set of laps to cancel the first. Traverse the k laps, go across, traverse the j laps and return. The two joining paths begin on different sheets, 0 and kt. Every internal visit across these two paths is distinct because their intermediate modules are untwisted; the copied stems use the same simple local route from two different sheets. At each circuit root the joining paths meet just its two boundary visits. The result is a simple cycle.

In the other case use the long word: k first-circuit laps, across, j second-circuit laps, back, reverse k first-circuit laps, across, reverse j second-circuit laps, back. The two sets of first-circuit root sheets are

    {0,t,…,kt},   ju+{0,t,…,kt}.

The two sets of second-circuit root sheets are

    {0,u,…,ju},   kt+{0,u,…,ju}.

For the first pair to be disjoint it suffices that no relation i·t+j·u=0 holds for −k≤i≤k. For the second it suffices that no relation k·t+i·u=0 holds for −j≤i≤j. These conditions also separate all interior visits to the primitive circuits: after choosing their positive orientations, the starting sheets of their forward copies are subsets of the listed root sheets. The four connector lanes at 0,kt,ju,kt+ju are pairwise distinct. All adjacent segment boundaries are counted once cyclically. These are precisely the two outer sides of the relation rectangle that the verifier tests.

If the two stems have lengths h and d, and there are r intermediate poles, of which s use the H15 special 0–1 turn, a one-way passage through the intermediates can have every charged length in [4r+2s,7r+7s]. A charged length includes the outgoing connector, so one additional connector is needed for the whole path. Choose a single path of an allowed length p and use that exact same base path at every crossing. The two words respectively realize L or 2L, where

    L = kc + jf + 2(h+d+1+p).

Both finite checkers explicitly require this equality, so even parity of kc+jf is enforced for every dyadic construction. The copied routes are disjoint in different sheets even at all shared base vertices. A joining path consisting of just one edge is included.

## Three elementary alternatives over an odd group

There are ten endpoint types, with every one of the original H7A and H15 edge/port choices supplied by literal paths. For each unordered type pair and each 0≤s≤r≤3, the arithmetic certificate chooses a four- or eight-piece route with identical joining paths. Its 550 cases have just three forms.

* In 493 cases (k,j)=(1,1) is available and always usable. Equal or opposite transports allow the short word; all other pairs use the long word.
* In 56 cases both (1,2) and (2,2) are available. If t differs from both u and −u, then (1,2) is always usable. The relations t=±2u give the short word. Otherwise 0,u,2u are distinct, their translate by t is disjoint from them, and 0,t is disjoint from its translate by 2u. These give the long word. If t=±u, the (2,2) short word works because their common order is odd and at least three.
* One remaining case has (1,2) and (3,3). Use (1,2) if t differs from ±u as above. If t=±u, their common order is odd and at least three. At order at least five the (3,3) short word works. At order three the first pole's twisted edge belongs to simple circuits of lengths 5 and 6, so its physical three-lap winding realizes 5+5+6=16. The first pole is a central H7A at a strong port and the second is H15; they are adjacent in the quotient.

The two selected alternatives in each of the 57 cases can use different local circuits and stems, as their individual certificate rows specify. In all cases the voltage t or u of any circuit through its sole twisted edge, after orienting it positively, is fixed. This proof does not require any bound on the odd group order, and it does not require a lattice enumeration. OddWindingShort.lean verifies all finite route and alternative assertions by kernel reduction in pinned Lean 4.33.1. OddWindingGeometry.lean separately checks literal visits and lengths of the rectangle winding words. OddWindingGroup.lean proves the one-one, one-two, equal-two, and equal-three rectangle implications for arbitrary additive commutative groups under the stated no-small-torsion hypotheses. The standalone Python verification is given by verify_odd_elementary.py together with verify_odd_winding.py.

## Independent cross-check by classifying in-box relations

The kernel Λ of (a,b) ↦ a·t+b·u in ℤ² has finite odd index, namely the order of the subgroup generated by t,u. All collision tests above with k,j≤5 use relations inside [−5,5]².

If the square contains no nonzero relation, use the free box model. If its nonzero relations are collinear, choose a shortest lattice generator (x,y) of that line with x>0, or x=0 and y>0. Every in-box relation is an integer multiple of (x,y); the generator itself lies in the box. Writing (x,y)=d(x₀,y₀) for primitive (x₀,y₀), d equals the order of x₀t+y₀u and is odd. If y=0 then x is the exact order of t, and analogously the vertical generator gives the exact order of u. In all other one-dimensional cases this method uses no extra information about their orders.

If the square contains two independent relations, their determinant has absolute value at most 50. The index of Λ divides that determinant. An integral Hermite basis for Λ is (i,0),(r,j), with i,j positive odd, 0≤r<i, ij≤50. Here ord(t)=i and ord(u)=ji/gcd(i,r). Membership of (a,b) is equivalent to j dividing b and i dividing a−(b/j)r. These tests give the exact in-box relations. If either generator itself is zero this case does not model two active endpoints.

For an order m known from the preceding classification, the local circuit lengths through an endpoint's twisted edge supply a second test. Going around the m successive sheets allows arbitrary simple paths between its twisted-edge endpoints in the corresponding individual sheet. This produces each value in the m-fold sum of the local length set as a simple cycle. The four possible primitive length sets are {3,5,6}, {3,6,7}, {5,6,7}, and [9,15]. The finite proof only uses an order exclusion when it gives explicit counts of these lengths summing to a dyadic.

## Independent verification

OddWindingChecks.lean is a separate, redundant Lean 4.33.1 model-classification check. The much shorter algebraic argument above is sufficient. It verifies literal circuits, stems and connector paths; computes the relation grid from all raw free/line/Hermite models; validates every selected winding pair; verifies local m-fold sum witnesses; and checks that a valid dyadic winding choice or a local power is available for every one of the 550 geometric cases and every applicable model. Cases run over all unordered endpoint types and all 0≤s≤r≤3. Endpoints can be interchanged since every marked group model is tested. The model compression preserves the full in-box kernel and any separate generator order used for a local exclusion.

verify_odd_winding.py is independently implemented in standard Python. Its rank-two models come from invariant factors C_a×C_b with a dividing b and ab≤50, not Hermite forms. It computes actual same-location visits for every short and long word and checks all pairwise collisions directly, without using the rectangle criterion from the Lean verifier. It recomputes all attainable one-way connector lengths from the individual intermediate-pole intervals and uses twice the same length. Both approaches give 231 relevant box/order signatures and ten endpoint types.
