# Unequal power prices on two paths

**Written theorem.** Join two disjoint paths X,Y by m private paths between the rails. The feet on X are distinct. Feet on Y may repeat. The interiors of the joining paths are disjoint from both rails and from each other. All lengths count edges. Label the two feet of join i by distances \(x_i,y_i\) on their rails from prescribed ends x,y, respectively, and its positive price by \(p_i\). Assume
\[
 |p_i-p_j|\ne |x_i-x_j|+|y_i-y_j|\qquad(i\ne j). \tag{1}
\]
Then the number M of **actual simple x,y path lengths** in this system is at least \(\rho m\), with \(\rho=10^{-18}\).

In particular (1) holds in a simple dyadic-free graph when the prices are any powers of two, allowing one. Indeed equality makes the joins and the two between-feet segments into a simple cycle of length \(2\max(p_i,p_j)\), including when one segment is trivial. The prices would be different, so the maximum would be at least two. No comparison order or longestness is used in this theorem.

The proof adapts [Chen, Hao and Shan, Lemmas 2.1, 3.1 and 3.2, preprint v1](https://arxiv.org/html/2612.39949v1). Their joining edges have unit length. We use their two order-selection lemmas unchanged, applied just to the pairs of feet. The neutral exchanges and weighted length counts need separate arguments. In particular the signed count below uses four choices to eliminate both variable prices. No signed sum is interpreted as a single physical length.

## Selection and induction

For a group of joins use only its two closed rail ranges, the minimal subpaths containing the respective feet, along with those joins. A list of groups is ordered if their X ranges are disjoint in increasing order, and their Y ranges disjoint and in order in a specified direction. A range may reduce to a single vertex.

Induct on m for **arbitrary** specified ends, including rails of length zero. The assertion is immediate for m at most one. Suppose \(M<\rho m\). Each join gives length
\[
                         l_i=x_i+y_i+p_i.
\]
On any list in increasing x-coordinate and weakly increasing y-coordinate these lengths are pairwise different by (1). In particular no Y site has \(\eta m\) joins, where \(\eta=10^{-3}\).

Here are the two selections used below.

1. There are four ordered groups \(F_1,F_2,F_3,F_4\) of at least \(\eta m\) joins each, for some direction on Y. For completeness, partition each rail consecutively, stopping at the first site reaching \(m/20\) incidences each time and keeping any tail. There are at most 21 parts per rail and each has at most \(.051m\) incidences. Keep part pairs with at least \(\eta m\) joins. They account for at least \(.559m\) joins. No nine parts in total can cover them. By König's theorem take ten matched pairs. Their Y order along X contains four increasing or four decreasing pairs.
2. Within a group E one can take ordered blocks \(S_h=\{f_h\}\cup T_h\) for this same direction, with \(t\) blocks and
   \[
                            |E|\le t+4\sum_h |T_h|.
   \]
   Each pivot f is first on X and last on Y in its block, or last on X and first on Y, with equality on Y allowed. This is the cited Lemma 3.2. To see it directly, rank the joins on X and on Y, breaking Y ties by **decreasing** X rank. If all ranks agree, use singletons. Otherwise take a maximum absolute rank displacement d, reversing both orders if needed so a pivot of X rank a has Y rank \(a+d\). At least d later X ranks have earlier Y rank. Use d such joins with the pivot. Their X ranks are at most \(a+2d\) and Y ranks exceed \(a-d\). Recurse on X ranks at most \(a-2d\) and above \(a+2d\). These two sets are strictly before and after the block on both rails by the displacement bound and tie rule. At most \(4d\) ranks were removed. Undoing the reversal preserves the assertion.

We use the integer sumset inequality \(|\sum A_i|\ge1+\sum (|A_i|-1)\). When a translate of \(A+B\) consists of physical path lengths, Plünnecke–Ruzsa gives
\[
 M^2\ge |A|\,|B-B|,\qquad M^4\ge |A|^3\,|3B-B|. \tag{2}
\]
For a short proof choose a nonempty \(U\subset A\) minimizing \(r=|U+B|/|U|\). For any finite D we have \(|U+D+B|\le r|U+D|\). Add the translates \(U+d\) in sequence. If \(U'+d\) consists of the points already present, then the corresponding gain after adding B is at most \(|U+B|-|U'+B|\le r(|U|-|U'|)\). Hence \(|U+jB|\le r^j|U|\). Choose one representation per element of \(jB-B\) and add the same arbitrary point of U to both entries. The pair recovers the difference and then the point, so \(|jB-B||U|\le |U+jB||U+B|\). Use \(r\le M/|A|\) and \(j=1,3\).

## The order increasing from both prescribed ends

Here the four groups have increasing actual y-coordinates. In \(F_1\) take for A the possible total lengths of two vertex-disjoint paths from the two initial rail sites of this group to its two final sites, one on each rail at each end, with either pairing allowed. Trivial tracks are permitted. For B take the lengths joining the two initial sites of the combined ranges of \(F_2,F_3,F_4\) within that system. Connect the tracks to those sites and prepend both initial segments from x,y. Thus a translate of \(A+B\) is physical, independently of the pairing.

Use selection 2 in \(F_1\). The pivots form an increasing list, so \(t\le M\). Drop from each \(T_h\) the joins sharing the Y site of the pivot. All dropped joins together form a weakly increasing list, costing at most M. For each remaining e of this block there is an exchange of the two tracks. If the pivot has smaller X coordinate, follow X to f, cross f and finish on Y. Follow Y to e, cross e and finish on X. The other orientation interchanges the roles of e and f. Strict opposite order of the feet gives disjointness. Relative to the two rails the decrease in total length, possibly negative, is
\[
                  d(f,e)=|x_f-x_e|+|y_f-y_e|-p_f-p_e .
\]
All e with zero decrease in one block form a weakly increasing list. Otherwise a pair in opposite order, both on the same side of the pivot on each rail, would have price difference in absolute value equal to the sum of both gaps by subtracting the two zero equations. This violates (1). Across blocks these lists are again ordered, costing at most M more. Retain the nonzero choices. Their total number is at least
\[
                     (\eta m-M)/4-2M\ \ge\ \eta m/5.
\]

For each nonempty retained block the total-length set has at least two elements by a nonzero exchange. It also has at least \(\rho |T_h^{\rm ret}|\) elements by induction. Indeed use f itself as one track and join the other two corners by the subsystem of retained joins. Its ranges exclude both pivot ends and the other corners are ends of those ranges, after shrinking the block. If the ranges shrank, extend the tracks by the fixed rails. These choices connect independently in order with the unused intervening rail segments. The integer sumset inequality gives \(|A|\ge \rho\eta m/10\).

Fix g in \(F_4\). With a common translation understood, B contains \(l_i\) for each i in \(F_3\), and \(l_g\). For an earlier X site j in \(F_3\) with \(y_j>y_i\), it also contains \(l_g-d(j,i)\), by performing that exchange before closing both tracks with g. Now run through \(F_3\) by increasing X. At weak prefix maxima of y, the \(l_i\) are distinct. At every other site take j attaining the preceding maximum. Then
\[
              l_i+l_j+l_g-(l_g-d(j,i))=2(x_i+y_j).
\]
The right side increases strictly through these other sites. Thus \(|3B-B|\ge\eta m/2\), since it contains a translate of B as well. Equation (2) contradicts \(M<\rho m\), as \((\eta/10)^3\eta/2>\rho\).

## The order decreasing from the prescribed Y end

Now orient the Y rail in the direction of the four groups, towards y. Use for A all lengths in \(F_1\) from its first X site to its last Y site. By induction \(|A|\ge\rho\eta m\). Use for B the lengths from the first Y site of \(F_2\) to the last Y site of \(F_4\), within the ranges of the last three groups. These choices concatenate with fixed rail segments into simple x,y paths.

Use selection 2 in \(F_3\). If there are t pivots in sequence, use consecutive disjoint triples of them. With coordinates u,v increasing in the two chosen directions, a detour off X using pivots i,j of a triple in this order changes length by
\[
                     p_i+p_j+(v_j-v_i)-(u_j-u_i).
\]
These changes cannot all vanish in a triple, since the sum for the two consecutive pairs minus the one for the outside pair is twice the middle price. Follow X up to a fixed join in \(F_4\), finishing on Y. One can use any subset of the resulting nonzero detours, since the triples have strictly separated ranges and are before that join. Thus \(1+\lfloor t/3\rfloor\le M\), giving \(t<3M\). The nonempty \(T_h\) account for at least \(\eta m/5\) joins. Take the odd or even indexed blocks with greater such mass, giving at least \(\eta m/10\), discarding empty choices. Between consecutive chosen blocks is always a skipped pivot.

Within a chosen block orient both ranges, reversing both temporarily if needed, so f joins local X position 0 to local Y position q, where the range lengths are r and q. For a join e at \((i,j)\) we have \(i>0,\ j\le q\). Two path families have lengths
\[
                p_f+q-j+p_e+r-i,\qquad i+p_e+q-j .
\]
The first uses f, runs back on Y to e, then takes e and finishes on X. The second follows X to e, crosses and finishes on Y. Both are simple even at \(j=q\). Include f alone in the second family as well. That family has at least two lengths, since equality with \(p_f\) would violate (1). The difference of the two displayed lengths is \(p_f+r-2i\). The family sets U,V therefore have \(|U-V|-1\ge |T_h|/2\).

Undo any local reversals by traversing the paths backwards. In each family the starting rail and finishing rail are fixed, at the corresponding extreme sites of that block. Concatenate the first families in order, using an intervening skipped pivot when necessary to switch rails. Use the same procedure independently for the second families. The joins in \(F_2,F_4\) allow the first and last switches to or from Y. Each construction has a fixed additional length and stays simple by ordered disjoint ranges. Consequently \(B-B\) contains a translate of the sum of all \(U-V\), so \(|B-B|\ge\eta m/20\). This contradicts (2) since \(\eta^2/20>\rho\). The induction is complete.

## What this counts

On cutting a path P between consecutive sites, the two portions are rails. Any private power ears straddling this cut, one per distinct left tip, therefore force a linear number of actual lengths between the ends of P. Orders and prices can vary freely. Reflection also permits counting distinct right tips. A family of selected ears in **different** full exterior components satisfies privacy. A tree of choices sharing one exterior component need not. The theorem does not divide an arbitrary power projection into a bounded number of forests, or produce a dyadic total in a terminal spectrum.

## Related results and controls

The [grouped proof](shared_power_rails.md) permits overlap within one Y group subject to separate tree witnesses. The [order-sensitive consequence](volume_spectrum.md) gives a single-menu lower bound with arbitrary degrees. Run [the small checker](check_power_rails.py) with Python assertions enabled to reproduce [these counts](check_power_rails.txt). It searches actual unit-edge paths for the weighted exchanges and shared turns, and tests the two median addition inequalities on small sets. These are finite controls on written proofs.
