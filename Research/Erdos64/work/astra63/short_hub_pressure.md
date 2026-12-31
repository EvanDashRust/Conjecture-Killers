# The short common-endpoint pair also forces a large off-path neighborhood

31 December 2026 UTC. This completes the incidence conclusion of [common receiver pressure](common_receiver_pressure.md) when the maximum at the prescribed pair is sublinear. The new element is to measure separate counts in small consecutive sections of a different path. If their sum is large, a progression of bounded difference meets the menu of a single large slot in a genuine cycle closing through y.

## 1. Result

Use the two large slots \(g=ya,\ h=yb\) and the threshold \(D-o(M)\) of [two large slots](two_large_slots.md). The proof with the formal third edge has already disposed of disjoint large slots. Take the maximal price m of an a,b route in the deletion of y, allowing the marker e at formal price one as in [residual hub returns](residual_hub_returns.md). In that test \(k=o(M)\) different lengths occur. Assume \(m=o(M)\).

Then on a path L of \(\Theta(M)\) sites in the **real** logical graph missing y and e, some set \(S\subset V(L)\) of size \(o(M)\) has the following property. In \(\Omega(M)\) different components outside L and y, each with a different assigned L contact, there are uniformly diverging numbers of distinct logical sites adjacent to \(S\cup\{y\}\). All adjacency charges may be made in the original graph without e. One may still omit any fixed r members of S per component, as in [the linear-m case](common_receiver_pressure.md#4-the-incidence-charge).

In particular, combining the cases \(m=\Omega(M)\) and \(m=o(M)\) by subsequences, any pair of slots meeting that price threshold under this width failure requires logical order \(n/M\to\infty\). The growth must occur even among the off-path neighbors of such a sparse set together with y. Neither a large maximizing path through the two specified slots nor a linear degree bound is assumed in this part.

## 2. A long real path with no long return

Restore the logical marker with cost one for the auxiliary a,b test only. The graph \(R-y\) is 2-connected and each of its remaining real edges lies on an a,b path. Thus every remaining real slot has maximum at most m. Write F for the real physical expansion with y and its incident slots omitted and e absent. Its circumference is at most \(2m\). Indeed an actual cycle can be approached from a,b by two disjoint paths in the 2-connected expansion with the formal step, and the longer arc can be used. Equivalently, use the weighted logical cycle directly and bound cycles inside a single slot by twice its maximum. Only the bound on a,b path lengths uses the formal step here. The graph F is connected since e is not a bridge of \(R-y\).

The long marker-free circuit in the opening must pass through y. Let its two incident slots there have other endpoints u,v. Take a longest physical u,v path P in F; let L be its logical projection. The original complementary arc gives \(\Omega(M)\) steps. On every simple logical path off y, the total nonbare maximum cost is \(o(M)\), since at most constantly many terms exceed w, each at most m, and the others sum to \(O(w)\) by [width rank](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). Thus P and L have lengths \(O(M)\) differing by \(o(M)\), and each length is \(\Theta(M)\). Every proper P ear has price and P span each at most \(2m\), by closing it on P. Its span is at least its price by longestness.

## 3. The local counts sum to little

Choose integer \(B=o(M)\) with \(m+1=o(B)\). Divide P into consecutive vertex bins of B sites and one possible final shorter bin. For each bin use its physical subpath, its real chords, and all open components of \(F-V(P)\) having all contacts in that bin, with their edges to it. Let \(k_j\) be the number of different lengths of paths between the ends of this bin in that system. Its path length is a maximum by substitution. These systems have disjoint vertex sets. In particular their menus can be added independently with the intervening P edges fixed. We claim
\[
                             K=\sum_j k_j=o(M).               \tag{2}
\]

Suppose otherwise. There are \(\Omega(M/B)\) whole bins with \(k_j\ge\delta B\) for a fixed \(\delta>0\) on a subsequence. Each such menu has difference gcd bounded by \(2/\delta\) since its diameter is at most B. Keep \(\Omega(M/B)\) with one common gcd l, fixed after subselection.

Join a in F to the union of P and these bin systems, stopping at the first visit. A trivial approach is permitted. If this visit belongs to a component off P in some bin, continue inside that component to a first P contact. The resulting approach ends at a P site q and its open part avoids P and all used bin systems except possibly this one. Omit the bin containing q from use for changes. On one side of q there are still \(\Omega(M/B)\) of the retained bins. Follow that side to its outside end \(z\in\{u,v\}\), varying only the indicated bins there. The approach and every resulting continuation give one simple a,z path in F. The chosen z differs from a: if a already lay on P the approach ended there, and the chosen side has positive length.

On the chosen side subtract the minimum in each retained bin and divide by l. The normalized integer menus contain zero and have gcd one, maximum at most B and total excess cardinality \(\Omega(M)\). By [uneven interpolation](uneven_sumsets.md) their sum contains a consecutive interval of width \(\Omega(M)\). Indeed the sum of diameters dominates that total cardinality and the loss at each endpoint divided by total diameter is \(O(B/M)\). Undo the division, pay all fixed portions, and add the real \(z,y\) slot at its minimum. We have a full physical progression
\[
                   v_0,\ v_0+l,\ \ldots,\ v_0+J l,
                                \qquad J l=\Omega(M)
\]
of prices of a,y paths, avoiding g and its open interior. Closing by **any** price of g now gives a genuine simple cycle. Every progression price is at most \(D+o(M)\): on the resulting logical circuit the number of bare edges is at most D, the real nonbare contribution inside F is \(o(M)\) as above, and the last slot to y has minimum \(o(M)\) by [the small minimum argument](width_prefix_half.md#7-application-to-individual-slot-arms-at-repeated-labels). This last choice can be made even if \(z,y\) is h.

Write \(H=Jl\), and take the first dyadic Q at or above \(v_0+H/2\). Then
\[
       0\le Q-(v_0+H/2)\le v_0+H/2\le D-H/2+o(M).
\]
Consequently \([Q-v_0-H,Q-v_0]\cap[0,p_g]\) has length \(\Omega(M)\), since \(p_g\ge D-o(M)\). By [uniform windows §1](uniform_windows.md#1-results), this interval has l consecutive actual prices of g, since g has width and own logical scale \(o(M)\). Choose the one congruent to \(Q-v_0\) modulo l. Subtracting it from Q gives an actual entry of the progression. This forbidden physical cycle proves (2). The long arc used for the bin counts was not required to extend as a whole to an s,t terminal route.

## 4. Paying for incidences from the bin counts

Use the logical records of [the common-endpoint calculation §§2–4](common_receiver_pressure.md#2-the-measured-path) on L, with the whole P a real path. Exclude records containing a marker end; these number at most two. On the logical path the two marked contacts of a chord or a component's extreme contacts can always be joined off the path (in a component use connectedness). Thus all contacts of a record are within \(2m\) positions of one another on P, even when the record is excluded this way and has at least two contacts. A component with only one contact has that single site to pay. Every record meeting two bins has all its P sites within \(2m+1\) sites of a bin boundary. The number of these boundary sites over P and the total number of excluded components' feet are
\[
                O((1+M/B)(m+1))=o(M).
\]
All remaining component records and their y-free physical incidences to P are within their own bin system. For a genuine logical interior the restored open part is connected after deleting its exterior poles, by the same slot connectivity as in the common-endpoint calculation. For unused chord slots the different open components, if any, are all within the bin. A pair or a turn through y is never used in a bin test.

The number of active feet in the remaining bins is \(\Omega(M)\). Otherwise mark them all, together with the above boundary and excluded sites, the marker ends, the path ends and the \(o(M)\) vertices on nonbare P slots. Retain P and the exact records confined to their bins. The exact graph has all passages of the full price by [the exact-record argument](common_receiver_pressure.md#3-many-active-feet), with no dummy step needed. Every unmarked internal bivalent has an actual private slot to y. The same narrow-service and access contradiction there applies, since P has order \(\Theta(M)\). This proves the active count.

All further counts are local and may be summed. The tree assignment inequality on a bin costs four per used record plus \(O(k_j)\) assigned sites. Keep one assigned x per active record from the assignment, obtaining a linear list. Maximal disjoint selections of five feet in one record at a time cost \(O(k_j)\) sites there by the same tree bound. Take the union S of these sites; then \(|S|=O(K)\), every record retaining at most four feet outside S. For clarity, several chosen groups in the same component use a single tree for counting all their different assigned positions. No disjointness of the tree turns within one component is presumed.

Take \(T=\lfloor\eta M/K\rfloor\) with a sufficiently small fixed \(\eta>0\). Then \(T\to\infty\). In each bin apply [the active-record calculation](common_receiver_pressure.md#4-the-incidence-charge) with this T, losing \(O(T k_j)\) records in requiring \(b_W>T,\ a_W<b_W\), with the respective maximum bare and nonbare counts of that proof. Every comparison used there is a path between the ends of the same bin, and P on that bin is longest. After summation the loss is small enough to retain \(\Omega(M)\) different W.

Now keep all four possible contacts outside S, the assigned x, the two tips witnessing \(b_W\), and any fixed r further contacts of W in S, allowing fewer if unavailable. Apply [proper counting](proper_terminal_count.md) just as in that calculation. If fewer than \(c_r b_W\) logical sites inside W have incidences to y or to a member of S not so retained, there is a dense proper menu at x to one retained P site, all prices at most \(2b_W\). Those cost \(O_r(k_j)\) records in bin j by the same bounded-divisor dense count. Thus \(\Omega(M)\) records each require at least \(c_r T\) different neighbor sites of the stated kind. This proves the result with the stronger lower bound \(\Omega_r(M^2/K)\) in this case. There is no assumption that K is of order k.

The corresponding variant of [the separate-charge test](common_receiver_pressure.md#6-separating-the-price-into-y-from-the-other-boundary) follows identically, allowing y as an extra true contact. In particular pressure can be shifted away from y unless a linear number of genuine, dense same-label arms from distinct sites to y survive. All of this still permits unbounded physical and logical order in the charged pieces.

## 5. One dominant threshold is enough

The two size assumptions \(p_g,p_h\ge D-o(M)\) in these pressure statements can be weakened to
\[
                           p_g\ge D-o(M),\qquad p_h\ge cM
\]
with c fixed positive. By [combined threshold §4](combined_threshold.md#4-a-single-dominant-slot), the same common endpoint y, degree bound and complementary count \(k=o(M)\) then hold. Only g is used for the progression absorption above. In the linear-m case [common receiver pressure](common_receiver_pressure.md) uses neither slot as a variable addition once the outside count is known.

If the same common endpoint and the bound \(k=o(M)\) are known independently, the short-m proof only requires \(p_g\ge J-o(M)\) at one slot, with J the largest power at most D. To see this let \(w_0=v_0+H/2\). Eventually \(w_0\le D-H/2+o(M)\le2J-H/3\). For \(w_0\le J\) the first dyadic Q at or above it satisfies \(Q-w_0\le J/2\). For \(w_0>J\) take \(Q=2J\), so \(Q-w_0<J\). In both cases the requisite intersection in §3 has length \(\Omega(M)\), since \(|[Q-v_0-H,Q-v_0]\cap[0,p_g]|\ge\min(H/2,p_g)-o(M)\). This more local variant does not assert the common endpoint or the small count merely from this one price bound.

[Finite controls](check_hub_pressure.py) and [receipt](check_hub_pressure.txt) check the prescribed entrance prefix tests on connected small interiors, the arithmetic of approaching from above at the preceding-power threshold, and the use of a chosen side after first contact. They are logical and numerical checks with NetworkX, not formal verification of the asymptotic estimates.
