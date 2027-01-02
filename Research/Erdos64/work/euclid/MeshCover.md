# A square-root mesh from two successive metric covers

2 January 2027 UTC. Sections 1–4 are finite graph theory and independent of the terminal price comparisons. They use the center argument from [Astra quantitative_strip_partition §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/quantitative_strip_partition.md). The new observation is to **price two different sets of deletions by a covering number**, first for separated paired links and then for the remaining long fans. Section 5 uses [BoundaryBall](BoundaryBall.md) conditionally. We use no maximum-degree bound.

## 1. A finite criterion

Let J be a simple graph and P any simple s,t path of m edges. Use the integer indices 0 through m in P order. Assume that for every \(Z\subseteq V(P)\), the surviving P sites are covered by at most
\[
                       K(b+|Z|)
\]
sets of diameter at most r in **\(J-Z\)**. Here \(K,b,r\ge1\), r integral, and each such set is in one component. Sets need not induce short paths. It suffices to have this hypothesis for the two deletions constructed below.

Fix a real \(F\ge2\), and an integer \(1\le G\le m\). Suppose there is no strictly shorter simple s,t path with
\[
    u=|E(P)-E(P')|\le G,\qquad
            Fv\le u,\qquad v=|E(P')-E(P)|.                       \tag{1}
\]
These are **undirected** edge counts. It follows with an absolute constant that
\[
  \boxed{\qquad m\ll K^2 r^4 F^3\big(b+(1+m/G)^2\big).\qquad}   \tag{2}
\]
In particular if \(K,b,r=n^{o(1)}\) and m is polynomial in n, any missing gap immediately below m is at most \(\sqrt{m}\,n^{o(1)}\). For the existence of a shortening it suffices that \(G/\sqrt m\) be greater than a suitable subpower factor. The exponent 3 in (2) is a loss in the edge ratio, separate from the exponent 2 on the bin count.

## 2. The first deletion

Put \(R=\lceil Fr\rceil\), and assume \(G\ge10^5R\), since otherwise (2) follows immediately from \(G\le m\) and \(G^2\ll F^2r^2\). An ear has two different P sites as ends, no other P visit and no P edge. Chords count. Call an ear of cost at most r a link if its index span exceeds R. Each link has span greater than G by direct substitution. More generally a path otherwise off P of length at most \(kr\) cannot have span in \((kR,G]\).

Divide P into \(k\ll 1+m/G\) consecutive bins of at most \(\lfloor G/100\rfloor\) sites. Each link joins two bins.

* Two links whose source tips in the same bin are farther than \(2R\) apart have disjoint interiors. A meeting would give a path of price at most \(2r\) between these tips through that meeting, avoiding P internally.
* Between the same bins two links whose tips occur in strictly increasing P order on both bins have **sum of within-bin gaps** at most \(2R\). For disjoint interiors, replace those two gaps by the links, retaining the intermediate part backwards. This is one path. If there is an open meeting, use the two portions to a common meeting from each pair of tips. The two resulting off-P path lengths sum to at most \(2r\) after loop erasure. Each gap is then at most F times its corresponding price, by (1). The same bound follows.

For each ordered pair of bins I,J' form witnesses consisting of two links between them with source tips in I separated by more than \(20R\) and **different** target tips in J'. A sublist with no witness has either all its sources within \(40R\) of one site, or just one actual target. Indeed take two sources farther than \(40R\) apart if they exist. Every other source is more than \(20R\) from one of the two. Thus one center covers this sublist, placed at the common target in the latter case.

If there are witnesses, put
\[
 l=\min_{\rm witnesses}\max(x_1,x_2),\qquad
 h=\max_{\rm witnesses}\min(x_1,x_2)
\]
on the source bin, where the x are the source coordinates. Use l,h as centers. Cover the lists with sources strictly below l and strictly above h separately, with one center each as above. When no witness exists use its one center directly. Include the ends of the bins as centers too. Delete the P sites within \(500R\) of any of the centers. This is \(Z_1\), of size \(O(k^2 R)\).

For every surviving link, in either orientation its source lies strictly between \(l+500R\) and \(h-500R\) for that ordered pair. In any one bin the open intervals with \(400R\) in place of \(500R\) are disjoint over the different target bins. Here is the whole-path check. Suppose two target intervals overlap. Order the two target bins cyclically after the source bin. Use the witness ending at l of the earlier target and that starting at h of the later one. The first two source tips \(x_1,x_2\) are before both \(y_1,y_2\) of the other witness by more than \(800R\). The two within-witness gaps are above \(20R\). All four ears are private by the first bullet, and each target pair has reverse order by the second. Thus for target pairs \(a_1<a_2,\ b_1<b_2\) the links are \(x_1a_2,x_2a_1,y_1b_2,y_2b_1\). In the three possible orders use the following actual path between the outside flanks.

| Order of tip groups | New order of visits |
|---|---|
| X Y A B | \(x_1,a_2,b_1,y_2,a_1,x_2,y_1,b_2\) |
| A B X Y | \(a_1,x_2,y_1,b_2,x_1,a_2,b_1,y_2\) |
| B X Y A | \(b_1,y_2,a_1,x_2,y_1,b_2,x_1,a_2\) |

This is the [four-jump table](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/four_jump_interval.md#three-possible-orders-for-four-jumps). Only four within-group gaps are dropped. Their total exceeds \(4R\) and is below G, contradicting (1). The witnesses are in the original J, so their use is independent of whether a later deletion hits one of their tips.

## 3. The first cover pays for anchors

For every unordered bin pair orient the earlier bin forward and the later one backward. A link is now recorded by two increasing-direction coordinates x,y. Among the links surviving \(Z_1\) in this pair take an inclusion-maximal family, called anchors, with any two chosen tips on the same side separated by more than \(20R\). The two orders agree by §2. Write t for the total number of anchors in all pairs.

A path of length through r in \(J-Z_1\) beginning at **any anchor tip** can meet P only on its own two bins. To verify this, split at consecutive P hits. Legs that are not links move at most R indices per leg. In fact **any uninterrupted string** of such legs moves in total through \(rR\), which by itself would be too large for the center clearance. The sharper bound is R: every leg of span at most R pays at least its span divided by F by (1), and a P edge pays as well. Thus all such movement together is at most \(Fr\le R\). It cannot pass a bin end. The next link from any such position in one of the bins must still target the other bin, since the intervals for different targets have the \(100R\) separation margin of §2. Repeat from the landing tip.

Use on each of these two bins the rank equal to the number of its anchor tips strictly before the position in the oriented order. Every nonlink leg changes rank by at most one. Any link between the two bins changes rank by at most three. Otherwise some anchor is strictly between the two ranks with its two tips farther than \(2R\) in their respective coordinates from the tested tips, in opposite oriented orders. This violates the second bullet of §2. Explicitly, for ranks \(i<j\) with \(j-i\ge4\) use anchor \(i+2\) in one-based order. Its predecessor and its successor pay the two margins. This also treats equalities at other ranks.

Hence all anchor tips of a single first-cover set lie on one bin pair and have ranks within \(3r\) of a fixed rank there. Comparing any two points uses an actual path in the deletion and does not require a common path through three of them. We obtain
\[
                         t\ll K r(b+k^2R).                      \tag{3}
\]

## 4. Delete all remaining cheap links at once

Enlarge \(Z_1\) by the P sites within \(20R\) of every anchor tip. By maximality **every** link surviving the first deletion loses an endpoint now, including all those landing at a common site, whether or not they were in the chosen separated list. Thus
\[
                   |Z_2|\ll k^2R+tR\ll Kr R^2(b+k^2).
\]
Any path of length through r in \(J-Z_2\) with P endpoints now moves at most R in P displacement, by the nonlink calculation of §3. A single set of the second cover accounts for at most \(R+1\) P sites. Consequently
\[
                m+1\le |Z_2|+(R+1)K(b+|Z_2|)
                         \ll K^2 r R^3(b+k^2).
\]
This proves (2). There was no demand for a collision-free selection of one option at every path station. An anchor accounts for a neighborhood in a **new** deletion. Retaining the old cover after that deletion would not be justified.

## 5. Conditional consequences in a physical graph

At the hypotheses of BoundaryBall, in X after deleting h vertices one can use \(K=n^{o(1)},\ b=1+h,\ r=n^{o(1)}\) by taking covers after the union with the requested sites. The same holds for h counting additional edge losses if we increase the radius by a constant factor. To see the latter, also remove the endpoints of those edges. Cover the remaining graph and put all these endpoints back individually as singleton sets whenever they survive. Distances in the graph of the test can only decrease on restoring those sites with their permitted edges. This argument even permits deleting just one closing edge ab.

For consecutive true prices \(l<m\) at fixed ends in the tested graph take a price-m path and \(G=m-l-1\). No shortening with \(u\le G\) is possible. Equation (2) at \(F=2\) implies
\[
       m\le n^{o(1)}(1+h+(1+m/(m-l))^2)
\]
with the direct unit-gap case included. At \(h\le m n^{-\epsilon}\) for any fixed \(\epsilon>0\), it follows that
\[
                  \boxed{\qquad m-l\le \sqrt m\, n^{o(1)} .\qquad} \tag{4}
\]
In particular the upper scale is the price **just above** the gap, independent of any larger maximum. The same applies to cycles through an edge by opening at that edge. For an unrestricted consecutive cycle gap choose any edge of a least high cycle.

For a proper slot and its complementary graph one may delete the whole open slot before the test, at the cost of just **two** extra sites. Indeed remove its two contacts first. The exterior without those contacts is a union of entire components after that deletion. Restrict the cover to them using distances in those components, then restore the contacts as singleton sets. The same argument works on the inside. It does not apply to a subgraph with arbitrary omitted **internal** incidences.

In the exterior test of [Mabel radial_gap_collars §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/65d01d0f9dc77c6dd91b829629027ceb3dbebdc2/Research/Erdos64/work/mabel_ii/expansion/radial_gap_collars.md), let \(D\ge n^a\), fix an interval \([u,v]\) in the arm through D, and suppose a competing exterior passage attains at least \(4D\). The first power Q in \([2D,4D]\) gives a missing range \([Q-v,Q-u]\) with attained prices below and above it. The exterior minimum is subpower by the genuine two-contact metric test in that note. The next attained price m is at most \(4D+\sqrt m\,n^{o(1)}\) by (4), hence \(O(D)\). Thus **every** such interval has
\[
                             v-u\le\sqrt D\,n^{o(1)} .
\]
The earlier lower bound \(D^{\beta(a)}\) does not explicitly exceed this threshold.

## 6. Limitations

The failed reconnection experiments in [ChordOrders](ChordOrders.md) explain the need to verify the three four-jump orders and to avoid a direct inference from the density of the bin graph. This proof uses all ordered pairs, leaving a quadratic term. The geometric argument by itself requires a covering hypothesis for genuine deletions. An unpunctured diameter upper bound would not suffice, as in [Mabel's alternating fan obstruction](https://github.com/EvanDashRust/Conjecture-Killers/blob/65d01d0f9dc77c6dd91b829629027ceb3dbebdc2/Research/Erdos64/work/mabel_ii/expansion/expander_ladder_obstruction.md). We claim neither an order ceiling nor a proof of Broken Chain.
