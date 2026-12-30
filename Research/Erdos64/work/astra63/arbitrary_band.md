# Polynomial cycle bands outside any prescribed vertex set

30 December 2026 UTC. Written argument using the one-defect comparison N and the results linked below. This is a **vertex** deletion theorem. In particular the degrees of the deleted vertices do not enter. No cycle using a deleted vertex has been counted in the packing.

## The result

Let G be finite simple 2-connected, dyadic-free of order \(n\le N\). Let S be any set of s sites containing all bivalents. There are absolute positive constants C and a such that if \(G-S\) has no cycle of length in \([L,C L^a]\), \(L\ge4\), then
\[
                            n\le 2^{C L^a}(1+s).                \tag{1}
\]
In particular a maximum packing of disjoint cycles restricted to this polynomial band **outside S** has at least \(n2^{-C' L^{a'}}-s-1\) members, after increasing constants. Add the union of any maximal such family to S in (1) and use the upper bound on its individual lengths. The coefficient is exponential in a polynomial even though the cycle range is polynomial.

We prove (1) at sufficiently large L, increasing constants for the bounded initial range by using one fixed large threshold. Pad S to be nonempty. We distinguish permanent labels in S from ordinary labels exposed later. The issue in [the first polynomial-band proof](absolute_polynomial_band.md#4-grouping-the-private-approaches-to-h) is that a short circuit in the auxiliary graph using a permanent label could lift to **a cycle meeting S** of length inside the forbidden band. Such cycles are now allowed, except when dyadic. We will not use a short-class inference on any of them.

## 1. Constants and the two cuts

Use \(P=L^2\) and the notation of [the surviving core](healthy_core.md). All current and original short classes in this proof are **outside S**. In particular original classes are in \(G-S\), with path lengths at most P, and they are kept fixed through all rounds. Current classes are recomputed in \(X=G-H\) for \(H\supseteq S\); write \(h=|H|\). A group is an original class B together with a component of \(B-H\). Every current class lies in one group.

Take a fixed exponent \(a_0\ge 20\), greater by at least five than the exponent of the order coefficient in [the exact phase](exact_rounds.md). Put
\[
        D=2^{L^{a_0}},\quad n_* =n\,2^{-L^{a_0+6}},\quad
                         \Gamma=2^{L^7}.
\]
Suppose \(n>(1+s)2^{L^{a_0+12}}\). Include in the initial H all vertices of degree above D in G and arbitrarily many extra sites up to at least 102 members. Then \(h\le 8n/D\) by the degree sum bound \(6n\), and \(\Delta(X)\le D\). Every whole-class fold inside X has order at most \(n-h+1\), with the extra 100 vertices in [the label tests](label_valuation.md) available strictly below N. No growing-order assumption on fresh copies is needed for those comparisons.

In each round we will add at most
\[
                       \Gamma(h+Ds+n_*)                       \tag{2}
\]
sites. For \(P+1\) rounds we therefore keep \(h\le n\,2^{-L^{a_0}/2}\). Use a forbidden upper cutoff K which is a sufficiently large fixed polynomial in L. Its exponent may depend on \(a_0\). We check the choice at the end. A polynomial price cap anywhere below means a fixed \(L^{O(1)}\), with these constant choices.

For each group we tag, delete its shallowest real site in a fixed depth-first elimination tree of its original B, for the **next** round. Along any retained original edge this can happen at most P times by [the old depth observation](absolute_polynomial_band.md#1-why-the-cut-has-to-be-enlarged-in-rounds). Thus we need to tag the group of every surviving **variable** class. A class is variable if some pair of its actual core ports has two different passage lengths. Three or more ports already suffice by routing between each pair through a third using a two-fan. With all three pair lengths fixed, each would be the sum of the other two.

## 2. Structures of one round

Let I be the incidence 2-core of X and Y the real union of its whole classes. The [core projection under deletions](core_ancestry.md) applies inside the fixed \(G-S\). The current core has minimum physical degree two when nonempty. At each Y-bivalent keep a direct H edge if possible. Otherwise choose one nonempty hanging component to H, including all its incidences as in [pendant restoration](pendant_unit.md). Each such component is private off its base and H and has circumference below L.

Use the construction of [the first band proof §§2–3](absolute_polynomial_band.md#3-retaining-a-priced-graph-for-this-round), with exactly these choices. It works because the missing-band and short-class tests of that construction are within X. The low-degree comparisons and power projections still use G. In detail:

* Tag the groups of all nonsingleton core classes with a failed individual fold at an interior bivalent, at cost \(O(h\log(2L))\). Such a bivalent is not a core port. Tag also the groups of [whole-class fold failures](joint_folds.md), at cost \(L^{O(1)}(h\log(2D)+Ds)\). Only one failure per group is needed. Thus every remaining class has the actual simultaneous fold to one apex required by [the local label theorem](label_valuation.md).
* Suppress the degree-two runs of I to Q. Reserve for deletion one real port on each separate incidence cycle. Discard all bad strings of [core pricing](healthy_core.md#pricing-the-core-strings) and the extra bad strings of [pendant spacing](pendant_unit.md#exposing-all-the-active-sites-on-a-good-string). Discarded string and cycle counts are \(O(h\log(2L))\). Perform [bounded resuppression](healthy_core.md#edge-volume-and-bounded-resuppression) to minimum degree three, giving J, possibly empty, with edges of at most ten good Q steps. The girth of the good-edge graph of Q and of J is at least K divided by a fixed polynomial.
* Reserve one real port on every Q edge discarded at any step, and tag the group of every incident branch center, at the same order of cost. No class internal to a discarded edge can survive. A surviving untagged nonsingleton is either a branch center of J with all its original core ports, or internal to a Q string retained on a J edge. Its two ports in the latter case are the actual two ports of the old degree-two center. These statements use the [ancestry test](core_ancestry.md) on the next cut. Nothing is physically deleted while making the price comparisons of this round.
* In this retained expansion all successful nondirect decorations at Y-bivalents can be exposed, by using polynomially many whole class trees and a bounded number of shorter slots per Q string. This exposure **counts steps**, not sites in a tree. Both complete and residual slots have polynomial maximum or a real interval of excess at least a fixed fraction of maximum. All these statements use cuts and classes in X. The price tests at H need power avoidance, available in G, not a missing band through H.

We use this construction twice, first **before** thinning the variable classes for mutual distance, then after thinning. The latter procedure loses a factor depending on D. We cannot afford to charge all h labels after taking that loss.

## 3. The label universe used for an activation

For an untagged variable current class C apply [the power-arm test](label_valuation.md), taking all its current core ports as real. If a pair already offers a nonconstant menu of difference gcd one or two, always select this first option. Otherwise retain one descending certificate as in that proof. Every level with a power arm records the actual final label to be used. The final one or two real edges in the descent case are recorded too. The test at the next level drops that decoration. The depth is at most P and the visited classes and all intervening accesses are inside the original C. Here and below an *appearance* of a label refers to a selected arm on this one chain, not to extra edges used only to prove the existence of that arm in the comparison.

The [recursive activation estimate](recursive_color.md) for these certificates, after polynomial control of tree turns, is
\[
             m\le 2^{O(L^4\log^2(2L))}(t+f).                  \tag{3}
\]
Here t is the number of tree parts, f is the number of allowed label sites (including any label parts), and m the edge count of the simple graph of actual crossings. The bound concerns any fixed polynomial turn cost F in that estimate. Indeed the logarithmic loss there is \(O((P+1)^2\log^2(2F))\). The constants may depend on the fixed exponents in the proof. All required prices on arms in the unit case are subject to the cheap or positive-excess alternative by [terminal omission](terminal_omission.md) at the **specified** exit. There are at most P initial edges before the true decoration, and the open decoration has circumference below L.

We first charge every group having such a class with an ordinary label in its selected chain. Choose one witness per group and one ordinary appearance \(\sigma\) on that chain. We need to reach \(\sigma\) by one of the following two crossings.

**Unit exit.** The power arm's final decoration itself admits a unit change to \(\sigma\). Its base x is a nonport bivalent of the original C. Indeed at all descents any interior vertex of the child retains all parent incidences in the parent class, and the chosen decorations are inherited. Use just that actual decoration from x, with no preceding class prefix. A direct edge does not enter this case.

**Descent exit.** Use the precise structure from [the child certificate](label_valuation.md#4-the-child-certificate-and-its-access), at the level of this appearance. There is an unused alternative U of an actual parallel subpiece, with two poles and no original core port in its open interior. One of the parallel factors strictly inside U supplies a certified child W with chosen pair \(e,d\), where d is the final base of the one- or two-edge exit to \(\sigma\). Delete the open U for building the **tree support only**. The class C stays connected by the other parallel alternative. All its core ports survive. From the pole of U on the side of e we can reach e along the series list without visiting the rest of W or the opposite pole of U. The crossing uses this approach, a W passage from e to d and the fixed final edge or two to \(\sigma\). This approach has positive length, since W is strictly internal to U. The first edge is in C. The core segment stays within price P, and the active support inside W avoids both fixed connectors. This use works also when the level with label \(\sigma\) was not first on the chain. We do not traverse the previous test arms.

## 4. Charging all ordinary appearances before sparse selection

Every witness class of §3 is available as a whole class tree for the exposure in §2. Branch centers are automatic. For an internal class on a Q string, if all internal bivalents have direct H edges, the successful fold and [mixed variation](mixed_movable.md) already give the first option without any label appearances. Thus such a witness has a successfully restored nondirect site, so its class lies in the exposed portion. It is not necessary to expose the whole string.

Build the graph T of real trees and residual slots as in [the approach count](absolute_polynomial_band.md#4-grouping-the-private-approaches-to-h), on the retained expansion of J. When a witness uses the descent exit take the class tree in C minus the open U. Its diameter is at most P since it is an actual tree in C. No other crossing needs any vertex in that open U. The crossing supports just selected are disjoint off H and their tree tips because they use private decorations, and in the descent case the interior in C contains no core port. A tip with a unit exit is a nonport with no other core class there. The tips of positive approaches in the descent case can coincide. All these coincidences are real single vertices in T. The fixed class W in a descent exit misses T entirely.

Use \(r=\lceil L^{a_0+9}\rceil\) in the tree partition there. Each J step costs at most a polynomial \(U_0\) in T steps, and each J representative has multiplicity at most \(1+D\). A ball of radius \(U_0(r+1)\) therefore has at least \(2^r/(1+D)\) sites, once the girth of J exceeds \(2r+2\). This gives at most \(t_0=n\,2^{-L^{a_0+8}}\) parts of polynomial tree radius in steps. For empty J there are no representatives to count.

Project the specified crossings to edges from their tree parts to the **ordinary** endpoints in \(H-S\). Every projected circuit including a parallel pair lifts via one turn per part. On these first lifts use just a passage in W with the two connectors for each descent exit. No certificate arm inside W is used. In particular all these cycles avoid S. Their actual length on a j-circuit is at most \(A j\) for a polynomial A. Indeed the cost in steps is polynomial per turn, descent exits cost at most \(P+2\), and the positive intervals on the expensive unit exits and residual slots can together cost at most a constant times the other bill by dyadic avoidance. All interiors needed for those activation intervals are private.

A parallel pair would therefore give a cycle in \(G-S\) of length at most \(2A<K\), hence a short one. For each descent exit the cycle uses an edge of its current C. For each unit exit its tree turn has positive length, since its tip is a private nonport. The first edge there also belongs to C, since the tip is internally bivalent in Y. Thus both witness classes lie in the same original class. The tree turn connects them in that class off H, allowing a coincident tip for two descent exits. This contradicts selection in different groups.

Use the same forest and tree refinement as in [the approach count](absolute_polynomial_band.md#4-grouping-the-private-approaches-to-h). Discard crossings of maximum above \(4A\), a forest. On each tree use total path maximum as metric and a maximal set of tips at mutual distances above \(4A\). For repeated tips select one incident crossing per such tip. These representatives also project to a forest, since every tree turn on a circuit among them would cost more than \(4A\). There are \(O(t_0+h)\) discarded edges and refined parts. The new tree turns cost at most \(8A\). Fix true paths once on their slots. Refining a tree part cannot create a parallel pair here.

The unit exits on their own now cost only \(L^{O(1)}(t_0+h)\) edges by [balanced subdivision with unit changes](polynomial_band.md#6-price-control-before-lifting-a-balanced-subdivision). For the other edges the access inside U and the one- or two-step exit give the **two positive connectors** in the interface of [recursive activation](recursive_color.md), with W the certified class. The open portions and their needed inner decorations do not meet any retained tree. The old decoration at d is omitted except for the designated final lead. This leaves genuine separation even when outer tree tips coincide. Apply (3) with the entire label set H. All ordinary groups in this test therefore cost at most
\[
                      2^{O(L^4\log^2(2L))}(h+t_0).
\]
Tag them. This bound fits (2).

## 5. Sparse selection with only permanent labels

Every untagged variable class now has a certificate with **all** its needed arm labels in S. Keep branch centers of J and internal degree-two centers of I on J edges as separate cases. We claim there are fewer than \(n_*\) such branch centers, and fewer than \(n_*\) J edges carrying any such internal center.

Otherwise pick one such center per qualifying edge in the second case. Use the [separated physical construction after resuppression](healthy_core.md#conditional-activation-after-the-reduction), with each chosen center's two specified ports. There is no gcd condition in the construction of the parts. For clarity:

1. Separate the chosen locations by 200 in the original Q, using an endpoint of the associated J edge for an internal location. Since an original center has diameter at most L and X has maximum degree D, the maximum degree of Q is at most \((2+D)^{L+2}\). The loss is \(2^{O(L^{a_0+2})}\), even allowing all J edges assigned at one node. In particular at least \(n2^{-2L^{a_0+6}}\) locations remain for large L.
2. Use each selected class itself as a crossing between its two true tips. In the branch case separate the nondesignated ports, keeping the two true tails to J. In the internal case split its two residual tails at the class. As proved in the cited construction the surviving J has minimum degree two with no adjacent degree-two sites, and real trees in retained centers can be kept connected while avoiding the forbidden sites. Price bounds on split tails follow by omitting the partial windows. All actual identifications are made. Distinct crossings have disjoint tip pairs, and each meets the tree supports just at its two named tips. The additional open decorations lie off the core and are private, meeting the permanent labels only at their exits in the choices used.
3. Use again \(r=\lceil L^{a_0+9}\rceil\) in the tree partition. Exponential ball growth with exponent at least \(r/2-O(1)\) before the loss of \(1+D\) gives at most \(t_0\) parts for a polynomial radius. A loop or a parallel pair lifts to a short mixed circuit in X by using just the class transits and tree turns, impossible as in [the band proof](polynomial_band.md#5-trees-with-many-adjustable-connections). This test does not enter an arm to S.
4. Apply the tree-turn refinement to this simple crossing graph. It uses the same sum of positive maxima on every simple circuit, tested without the arms. The result has \(O(t_0)\) physically disjoint parts, losing at most \(O(t_0)\) edges and giving a polynomial cap on the needed tree turns. A single original part may break into several subtrees, which are used on disjoint sites.

Apply (3) with **f at most s**. The original class ports are the actual tips, so their connectors can be trivial. The classes all have simple path bound P. We obtain
\[
               n\,2^{-2L^{a_0+6}}
                  \ \le\ 2^{O(L^4\log^2(2L))}(t_0+s)
\]
after adjusting the constant. This contradicts the choices of \(t_0,s\), proving the two counts. Thus tag the groups of the remaining variable branch centers and add one port on each of the at most ten original Q edges per remaining qualifying J edge. This fits (2). If a branch center has already been tagged, the argument only needs to pay it once.

## 6. Why an exact ancestor cannot give a variable descendant

Perform the round deletions and the payments of one site per tagged group. By [incidence ancestry](core_ancestry.md) every later core class has an earlier core ancestor. We need more than just containment here.

Suppose an old class A has just two core ports x and y and all physical x,y transits in A have equal length. Its descendants in a later incidence core can only lie on the block-chain route between x and y in the remaining part of A. Indeed the later incidence structure within A is a forest. A surviving center is on a cyclically nonbacktracking closed walk. The maximal portion inside A has two different end ports, both old core ports by projection, thus exactly x and y. If one has been deleted, there can be no such occurrence. The path in the forest between these ports is unique.

Every later core incidence there lies on such a walk, so each surviving center inside A has just two later core ports. All choices between them extend, with the other transits fixed, to actual old x,y transits. Thus every descendant is exact. A bare ancestor clearly has no variable descendant either.

Every variable class still present in the next core therefore had a variable ancestor. Either that ancestor was on a broken Q string, impossible, or its group was tagged. After \(P+1\) rounds no variable class can survive: otherwise one of its edges survived every round in the same original class, with a payment on its group at every step. This contradicts the depth bound.

## 7. Completion of the packing estimate

The remaining cut H has size at most \(n2^{-L^{a_0}/2}\). Its current nontrivial core classes all have just two ports with exact through lengths. Apply [the exact core theorem](exact_rounds.md) at that cut, using the original 2-connected G. The conclusion \(n\le 2^{C_1 L^{a_1}}h\) contradicts the choice of \(a_0>a_1+5\) for sufficiently large L.

There is no circular threshold here. First fix the constants of the window and exact-core arguments. Next choose \(a_0\) and the displayed exponents. All tree radii in steps, maximal small prices, required girth lower bounds and tests for a short original cycle are polynomial in L for these fixed choices. Choose K to exceed all these polynomial demands. The only exponential sizes in (3) concern counts in projections that must be dyadic-free on **all** lengths, not a demand on K. This proves (1).

The [additional support check](check_recursive_support.py) and [its receipt](check_recursive_support.txt) cover the physical lifts with repeated connector tips. The [control](check_arbitrary_band.py) and [receipt](check_arbitrary_band.txt) check the incidence-chain and arithmetic transfers separately from the underlying comparison and projection theorems. The result does not state a polynomial **order** coefficient, nor require cycles in the band to have any prescribed residue.
