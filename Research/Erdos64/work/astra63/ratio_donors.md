# Interior replacements exist at every sufficiently large ratio departure

Here is one unconditional source of the substitutions in [the balanced test](balanced_departures.md). All comparisons used to select the ratio parameter precede its use in the [finite departure search](first_departure.md). The conclusion is a restriction on a family of actual obstructions. It does not assert that one substitution on its own preserves avoidance.

## Fix the donor before the gap threshold

First obtain a bound b on the orders of entirely bare rigid leaves below N by the [arbitrary-degree regional procedure](regional_rounds.md), at the fixed input \(J_*=1,\delta_*=1/2,\Lambda=3\). An empty round s gives \(b=\max(4,60s^5)\) as usual. Only the all-bare case of this prior result is needed. Every edge in a bare leaf has maximum one, so there is no positive-proportion demand on a nontrivial slot. The opening is the body itself, and its marker ends are the two incidences lost from the simple 3-connected host. This b does not depend on any relative gap parameter. One may instead use any other certified cap on these leaves. No empty round is claimed computed here.

A finite least failed (W) body has a finite physical derivation, whose openings are all rigid, by the smaller-order tests. Take any leaf P in it. It has \(|P|=v\le b\) and raw minimum d and maximum p with \(1\le d\le p\le v-1\). In particular whenever a proper occurrence is under consideration, this is an actual donor, available even if P itself lies inside the piece to be replaced. Copies in a comparison are freshly built and independent. There is no identification of vertices of the original copies in the host.

Fix the test ratio
\[
                               R\ge 16b
\]
before the remaining departure rounds. More generally the construction below works for any actual host having an ordinary donor of order at most b, whether or not it is this leaf.

There is a useful option to **change the second local test** in the first-departure proof. Require the ratio of the full raw maximum to the full raw minimum to be at most R. Passing this stronger test implies the required consecutive-gap inequality in every proper descendant, and consequently in every slot assembled from them. The subtree and one-last-transition bounds of that proof therefore hold without changing any later constant. Every departure in this modified price test has the whole-hull donor below, whether or not its prices have a large jump. No comparable implication is claimed for a departure in the linkage test only.

## A donor in the actual hole

Let a proper ordinary occurrence Y have consecutive raw prices \(x<x'\) with \(x'-x>Rx\). Put \(g=x'-x\) and \(k=\lfloor x'/(2b)\rfloor\). Insert k fresh copies of P in series, joining successive copies by one edge. Keep the original poles of Y as the two outer poles of this chain. Keep **both old outside joins exactly as they were**, including identifications. In particular the new chain contributes two actual incidences at each pole. Its raw transit menu is
\[
                   B=k(1+L(P))-1 .
\]
Here k-fold addition means independent copies. The new order \(kv\le x'/2\) is strictly less than \(|Y|\ge x'+1\). A chain is connected, has no dyadic since cycles stay in a single copy, and all its nonterminal stars are full. The outer poles are not adjacent since \(k\ge2\). No edge duplication is introduced. The two original paid costs, if present, shift all tested old and new prices equally.

The new prices are strictly inside this *one actual gap*, with large clearance on both sides:
\[
  \min B\ \ge x'/b-3\ \ge x+x'/(2b),\qquad
  \max B\le x'/2-1\le x'-x'/(2b).
\]
Indeed \(x'>16b x\) and \(x\ge1\). Thus each new value is a genuine previously missing price and every passage gains at least \(x'/(2b)\) over the old minimum, and loses at least this much from the old maximum. One may use the largest x' giving a departure. If it is preferable to control the **whole hull**, use the same formula with \(p_Y=\max L(Y)\) in place of x'. Its proof is unchanged with \(\min L(Y)\le x<p_Y/(16b)\), though it no longer claims every replacement price lies in a single gap.

The raw-pole convention allows simultaneous replacement on any antichain of actual body occurrences. In the real decomposition, distinct sibling blocks meet only at identified ends, or have separate ordinary leads. Distinct child slots meet only at their anchors. On descent neither terminal of a body lies strictly inside a proper child because that would require at least three incidences there. Thus incomparable occurrences share no open vertices or edges, and any shared site is a pole in each. Every old join remains. Order drops sum exactly, and disjoint fresh interiors allow lifting one passage per traversed occurrence on an old contact order. This works even at two neighboring blocks in a series.

## Two conclusions for families

Take any antichain of proper ratio departures as above. No bound on their exterior is assumed. Use the whole-hull donors on a shell \(P_*\le p_Y<2P_*\), and put \(H=2P_*\). Define the exterior matrix of [the balanced test](balanced_departures.md) with the true root holes or, at the actual N minimum, with cycles only.

1. The elementary version there works with \(\alpha=\beta=P_*/(2b)\) and one common choice per occurrence. With the elementary endpoint loss \(E=(G-1)(H-1)\), one may take \(k_0=\max(1,\lceil 2bE/P_*\rceil)\) bases. If \(G=1\) an individual replacement already works. Thus for \(G>1\), every nonempty subfamily S has \(|S|<k_0 r(S)\). For the first-departure list, \(p_Y\le |Y|-1<D\) independently of the host. One can use a common H and unit clearance without any shell division.
2. A sharper weighted conclusion follows from [ordinary logarithmic amplification](logarithmic_amplification.md#physical-conclusion-with-arbitrary-sizes), with its own written dependencies. On **any** crossed subfamily T the independent old sum contains an integer interval of total endpoint loss at most
   \[
                           E_H=\lceil C_2H\log(2H)\rceil .
   \]
   Each graph has precisely two bivalents, is below N and has a unit change by (W). All other menu choices on the tested path or cycle are frozen. The old sum is an independent ordinary sum even though the physical sets at distinct poles can touch. A new offense lifts to an old near witness within \(E_H\) by choosing a realizable extremum. It must satisfy
   \[
                          \sum_{i\in T} p_{Y_i}<2bE_H ,
   \]
   since otherwise both extremes have been cleared by at least the total endpoint loss. In particular \(k_0=\lceil 2bE_H/P_*\rceil=O(b\log(2P_*))\) bases suffice in the argument, using radius \(E_H\) for the exterior matrix. This constant is not being used for a numerical cutoff.

The same reasoning forbids a serial bank of \(k_0\) such departures on a single slot, since all these traversal columns are identical on all crossing circuits and root paths. An internal cycle in a single constituent has all bits zero. Equivalently replace the bank and lift every changed transit by the central interval. This conclusion concerns actual occurrences at arbitrary depth in a failed root. The exterior does not have to consist only of bounded advances.

Over several shells one can keep the largest tested radius. Writing \(p_{\max}\) for the largest raw maximum in the antichain, sum the second estimate over \(P_*=1,2,4,\ldots\) up to \(p_{\max}\). Each restricted rank is at most the full rank r at radius \(\lceil 2 C_2 p_{\max}\log(4p_{\max})\rceil\). Thus a family of m such bodies forces \(m=O(b\log^2(2p_{\max})\,r)\). At the least failed singleton the logarithm is \(O(\log(2M))\) by [absolute pricing](absolute_prices.md). The numerical values of the amplification and bare comparison constants are separate issues.

## Scope

At the actual one-defect minimum, the family conclusion applies whenever the given private occurrences meet the hypotheses including the donor. It does not require a least (W) failure concurrently there. A body of smaller order with passing descendants need not itself pass (W) unless this was verified or licensed. In the least failed-root setting the hypothesis on proper descendants is automatic. A nonempty passing proper departure list does not in itself provide a low-rank family. A single such occurrence with a near exterior obstruction is not excluded. A departure in the linkage test alone need not have the required large ratio of through extrema. The same donors do apply whenever that ratio is large, even in the absence of a large *consecutive* gap.
