# A price tail for two adjustable bare routes at the same tips

30 December 2026 UTC. This is a quantitative extension of [the nonbare return cut](narrow_return_cut.md) to [the stopping rail](far_bare_returns.md#1-result-and-placement). It addresses true bare alternatives, including two-unit changes. The allowable lower price threshold can be much smaller than every fixed power of m.

## 1. Conclusion

Use A, the original domain and the exterior reservation from [the placement](far_bare_returns.md). Write n for b at level zero and m at a nonzero stop. We have \(m\le n\le m\log^{O(1)}(2m)\) by [the reserved route](rigid_width_rank.md#1-choice-of-route) and the subsequent maximization. Fix a sufficiently small constant \(\kappa>0\) with both w and the nonbare path bill off Z bounded by \(n^{1-\kappa}\). Here w is the greatest consecutive terminal width in B. Every simple path in the domain has score at most \(C_0n\) by [the local path bound](far_bare_returns.md#2-passing-the-nonbare-cut-to-a). At a nonzero stop the whole true price is used, and exceptional slots exceeding the region's actual through prices are never needed. In either case one can protect the ends of Z as in that bound. Enlarge \(C_0\) to absorb finite constants.

A record has two distinct tips on A. It consists of the following actual choices, in the domain, with no other visit to A and using no A edge.

* One designated proper return, realized at the maximum of every one of its actual slots, at price p.
* Two proper returns of prices at most p at the **same two tips**, differing by one or two. They can have different logical projections. Their interiors need not be disjoint from each other or from the designated return of this same record.

Different records have mutually disjoint logical supports including all tips. Require avoidance of the protected ends (those of Z, the reserved step if on A and the boundary or marker contacts). These cost a bounded number of records if originally present. For the maximum number \(F(T)\) of such simultaneous records with \(p\ge T\), there is an absolute power saving for the fixed input exponents,
\[
                    F(T)\le C n\,T^{-\xi}\log^{10}(2n),
               \qquad 2\le T\le C_0 n,
               \qquad \xi=\kappa/10^6 .                         \tag{1}
\]
In particular one can take \(T=2^{(\log_2 m)^a}\) for **any fixed** \(0<a<1\) and get \(O(mT^{-\xi/2})\). All three returns can be bare. An arbitrarily expensive third passage must be counted provided it is private against the other records, even if the two adjustable passages themselves are very cheap. We assume neither an adjustable slot nor a lower bound on one of the two short prices.

This result does not claim a sparse transversal of the three-path witnesses. It is an upper bound on simultaneous disjoint occurrences.

## 2. Two charges at the appropriate scale

Fix a class \(D\le p<2D\) with D dyadic and \(D\le C_0n\). We may assume \(D^\xi\ge\log^5(2n)\), since for smaller D the eventual estimate is trivial. Use
\[
               \beta=\kappa/100,\qquad H=n/D^\beta,\qquad L=\lceil D^\xi\rceil.
\]
Split A at the bounded protected steps and greedily into bins of score diameter H, skipping an edge on overflow. Working on A alone, there are \(O(D^\beta)\) bins, with physical realizations at the given scores. At level zero f is protected throughout. At a nonzero stop use the fixed exterior with its reserved unit.

For each two distinct bins, apply [the two-interval transversal](two_rail_tails.md#2-cut-at-every-scale-before-projecting) to the **designated** returns between them. A simple path can use only \(O(n/D)\) whole designated returns because of its total score. Thus \(O(n/D)\) cut sites suffice, at most that many records lose a tip, and after further subdivision to price D there is at most one surviving record per piece pair. On this simple bin graph retain the **two adjustable choices** and apply [adjustable projection](adjustable_projection.md) at \(2D\). All choices are on private physical supports relative to the other records. Summed over bin pairs the cost of all records between distinct bins is
\[
                     O(nD^{2\beta-2/9}\log^5(2n)).               \tag{2}
\]
In any one remaining bin, replacing the intervening subarc preserves the protected ends and the maximizing comparison. So the designated price is at most its span there, in particular \(D\le H\) if such a record exists.

Use the following numerical bound on any disjoint sections in the bins with menus \(K_I\) of diameter \(O(H)\). All choices across sections must be simultaneous on the terminal route with its **additional** reserved unit still free. Assume the difference gcd in each nonconstant section is one or two. Then
\[
             \sum_I (|K_I+K_I|-1)=O(H\log^3(2n)).                \tag{3}
\]
Indeed treat one gcd at a time and normalize each menu by subtracting its minimum and dividing by the common gcd. Take one dyadic size class \(q\le |2K_I|-1<2q\). Group the sections in batches of \(r=\lceil 3\log_2\log_2(8n)\rceil\), losing \(O(rH)\) for a last incomplete batch. Each full sum has cardinality minus one at least \(c q\) by the [iterated doubling bound](narrow_return_cut.md#2-one-terminal-path-and-small-sections), and gcd one. Its diameter is \(O(rH)\). If their total cardinality minus the number of batches exceeded a sufficiently large constant times \(rH\), [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) would give an interval of width at least half the summed diameters. On undoing the normalization, use the extra unit to fill both parities if needed. This contradicts \(w=o(H)\). Sum the \(O(\log(2n))\) classes. Neither the use of \(2K_I\) in (3) nor the doubling inequality requires traveling through a section twice.

## 3. Ordered lists and isolated pieces

Within the original bins subdivide at diameter \(D/128\), retaining the greedy rule. There are \(O(n/D)\) small bins. One representative on each pair of multiplicity at most three gives the same projection bound as in (2) without the \(D^{2\beta}\) factor. For the other pairs use [the ordered list proof](narrow_return_cut.md#3-ordered-lists-in-one-price-range). The two- and four-rung improvements use just the designated projections and drop gaps inside the small bins, so they preserve the protected steps. After trimming the extremes of each list and dropping lists of bounded size, costing \(O(n/D)\) records, the two hulls of every list are disjoint from every other hull. On each list the tips are in reversed order around the opened path. We use **whole** hulls of score diameter at most \(D/128\).

In every original bin bisect its small-bin list recursively. At a node take the span of its bins. For that section allow the straight realization, and all single substitutions from records assigned here at first separation, including the adjustable choices and every slot price of the designated route. These simultaneous menus have diameter \(O(H)\), with gcd one or two at every used node. As in [the numerical overlap proof](narrow_return_cut.md#charging-large-counts-of-local-prices), each one-list charge in \(2K_I\) from two such designated substitutions lies within \(O(D)\) of twice the old price minus twice the separation of the first sites of that bin pair. Each integer is charged by only \(O(1)\) lists assigned to the node, by the noncrossing order and the greedy separation. The sections at any fixed depth can be used independently. Thus the sum of the counts of such distinct charges per list, over all lists and depths, is \(O(H\log^4(2n))\) by (3). A designated route of fewer than \(D/2\) logical edges already supplies \(\Omega(D)\) such charges using that single record in the doubled menu, by the nonbare contribution and [linear counting](rigid_width_exit.md#2-a-bounded-number-of-real-splits). Discard the whole list whenever this occurs, at cost \(O(H\log^4(2n))\) in records since each list has at most D tips per side.

We spell out which isolation data from [the sparse cut proof §4](narrow_return_cut.md#4-finding-the-exterior-contacts-without-cutting-the-rails-into-tiny-pieces) are used. Work in the **original** domain, with no preliminary sparse deletion. Read A cyclically by the unavailable formal edge at its ends only for counting circuits. This gives a score bound \(O(n)\) on every circuit, since one containing the added edge opens to a simple path. All score comparisons are those checked in [the stopping-rail transfer](far_bare_returns.md#2-passing-the-nonbare-cut-to-a).

1. Designated rungs on one list cannot be joined internally off A, by the short same-rail comparison. At most \(O(n/D)\) whole rungs lie on one simple circuit. Thus the [ordered-link cut](mixed_rim_localization.md#2-a-cut-for-cost-ladders-without-bounded-degree) separates the designated interiors into different components E off \(A\cup S\) meeting only their own two rails on \(A-S\), for \(|S|=O(n/D)\) with \(O(n/D)\) discarded records. Include all protected ends and outside contacts in S. Discard any record whose **whole support** hits S, including either adjustable route.
2. On either rail the contact hulls of these components have disjoint interiors in rung order. Keep a constant fraction with disjoint closed hulls. Lose another \(O(n/\sqrt D)\) records to make individual hulls have score at most \(h=\lfloor\sqrt D/20\rfloor\), without adding those discarded records to S. The three-fan test through the middle of a designated rung of at least \(D/2\) steps now forces an incidence to S. These checks use the original 3-connected host, with every missing incidence of the domain directed to S.
3. Let \(u_E\) be the greatest true price of any proper passage through E between different surviving A contacts. No adjustable option of another retained record can enter this E, since its open part would have to be in E and its tips in the same contact hulls. This applies **separately** to both adjusted routes, including if one is a single chord. A passage attaining \(u_E\) must have opposite-rail tips. Changing its tips back to the designated tips loses at most \(2h\) by the first-hit comparisons.

Any retained record with \(u_E>D^{1+\xi}\) can therefore be upgraded at the old tips, leaving both adjustable paths in place. Use the new designated route at all its slot maxima. The entire bank of upgraded records in this pass remains mutually private. Consequently its size is at most
\[
                             F(D^{1+\xi}/2).                      \tag{4}
\]
We do not require its new paths to miss discarded records from other classes. This is why F is taken over **all** families in the fixed domain. In what follows retain just the other records, so \(u_E\le DL\).

## 4. The parity check with actual endpoint arms

Apply [the individual fold and end description](narrow_return_cut.md#5-real-options-to-a-sparse-set-of-labels) including the splits at S. Failed folds lose \(O((n/D)\log(2n))\) records. Duplicates and new dyadics open between two different original S sites, with private interiors and \(O(\log n)\) possible powers. The order comparison uses N only. Along a growing sequence of these ordinary bodies below N we have \(N=\infty\), so the separate fresh donor comparisons are licensed.

In the \(O(n/D)\) split lists, form consecutive packets of \(\lceil D/L^{12}\rceil\) rungs, losing \(O(n/L^{12})\) on remainders. From a first-rail tip use the real arm in its own E to a label of S. Its prefix costs at most \(2DL\). A direct unit completes a short arm, or [the individual donor comparison](folded_t3_count.md#2-a-finite-end-test) with \(T_0=\lceil D^2/L^{25}\rceil\) supplies the other alternative below. For a fixed donor order v, each record thus supplies a chosen actual length of one of these forms,
\[
               a_i\le 2DL+1,\qquad
          \text{or}\qquad a_i=Q_i-\sigma_i,\quad
              T_0/2\le\sigma_i\le(v+1)T_0,
\]
where \(Q_i\) is dyadic. Indeed \(DL=o(T_0)\). The actual arm costs \(O(b^2)\) by the physical path bound in B. Since b is polynomial in n, there are \(O(\log n)\) possibilities for Q. The final S label is the genuine endpoint.

In each packet take \(O(\log n)\) evenly spaced candidates, more than twice the total number of possible types (short or a specified Q). Two have the same type and the same parity of arm price plus first-rail coordinate. Reserve their two arms. Between them there are enough intervening records for \(j\ge D/L^{16}\) disjoint successive pairs, since \(L\ge\log^5(2n)\). Keep the first rail, or go to the second rail and back at the two members of a pair. The second-rail portions are disjoint. All choices have the same tips at each rung and every open part used avoids both outside arms. The prefixes are in their own components, meeting A only at their chosen starts. Unknown positions of labels on A cause no extra visit because the split rails avoid S.

Each pair offers zero and detour gains in \([-D,13D]\) with gcd one or two, by varying just one record between its two offered prices. The distinguished gain using both designated routes is in \([D/2,13D]\). If none of these distinguished gains occurs more than \(D/L^{110}\) times, [the batch lemma](batch_gains.md#1-an-integer-lemma) gives every **even** increment between a nonnegative \(O(D^2/L^{30})\) and at least \(cjD\). Its size hypothesis \(D\ge L^{170}\) holds. For two short arms the baseline is even and \(O(DL)\), and the resulting even interval covers a power. In the other case the needed increment to reach \(2Q\) is
\[
                       \sigma_i+\sigma_{i'}-a,
\]
where a is the original rail separation. It is even by the tags, at least \(T_0-D\) and at most \(2(v+1)T_0\), inside the interval. Equal actual labels close a physical dyadic. At different labels we have a power path. Their interiors are private across packets, so at most \(O((n/D)\log(2n))\) packets can be treated this way by the same fixed-power projection. This costs \(O(n\log(2n)/L^{12})\) records.

For each original list with a repeated gain of the indicated multiplicity take **one** packet witnessing repetition. Write \(x_i,y_i\) for the two coordinates in order on A, \(s_i=y_i-x_i-p_i\). At consecutive paired records in increasing x order we have
\[
                      g_{ij}+s_i+s_j=2(y_i-x_j).
\]
The right side decreases strictly over these pairs. Thus the repeated value gives \(>D/L^{110}\) different charges to the doubled menu of the corresponding node in §3, using only single substitutions at the two designated prices. The whole list from that original bin pair has at most D records, even before any splits or packets. Its contribution is therefore paid with a factor \(O(L^{110})\) per charge. Summing costs \(O(L^{110} H\log^4(2n))\) records.

## 5. Summing the upgrades

By (2)–(4) and the remaining charges, the original number in one class is at most
\[
          C_1\{ nD^{-2\xi}\log^6(2n)+ F(D^{1+\xi}/2)\}.
\]
Here it is important that H was chosen afresh for the class. The entire cost of the fixed-fraction thinning is in \(C_1\). For large D the argument of F is at least \(D^{1+\xi/2}\). Take T dyadic and sum over dyadic \(D\ge T\). Induct downwards on T, taking F zero beyond \(C_0n\). In using the induction hypothesis round the new argument down to a dyadic, which is still larger than D. The new F terms in units of the desired bound in (1) total at most
\[
         \frac{C_1 2^\xi}{1-2^{-\xi(1+\xi/2)}}T^{-\xi^2/2},
\]
below one half for T above a fixed constant. The other terms fit in the other half on enlarging C. For \(T^\xi<\log^5(2n)\), or T bounded, use the number of sites of A directly. This proves (1), rounding once more for other thresholds.

At a threshold \(T=2^{(\log_2 m)^a}\) one may also discard any disjoint family of **short** records with both tips in the same original bin made at diameter \(n/T^\beta\), provided their adjustable choices cost at most \(T^{\beta/4}\). Within each bin use the two choices and the old rail. All simple paths built from this rail and these choices between its ends have diameter at most the bin length by maximality. Each bin with records has gcd one or two. Choose at each record one of the two prices different from its span. By [short changes](short_path_changes.md#1-bounded-changes-at-distinct-positions) and (3) at scale T, their number is \(O(n T^{-3\beta/4}\log^3(2n))\). This last observation leaves the case of cheap records across separate long bins, and leaves records with no such change. A proper return of large span need have neither a large price nor a switch. The proof is written, with the finite controls of its dependencies.
The [synthetic tests](check_adjustable_bare_tail.py) and [receipt](check_adjustable_bare_tail.txt) verify the endpoint parity arithmetic and enumerate local traces allowing the designated route and the two shorter choices to be different. They do not certify the asymptotic estimates.
