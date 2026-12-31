# Uniform switch rank on every long cycle with a short reserve

31 December 2026 UTC. [A fixed outside pairing](fixed_pairing_rank.md) and [reserved arcs](reserved_arcs.md) turn a large switching rank anywhere on a sufficiently long cycle into an adjustable region of incompatible width. This includes arbitrary ordering of triples of short unit rungs, with no premise that the reference cycle is close to a power. A clustered rank can involve switches that are individually unusable, so we localize a rectangular block of the **matrix**, not just a list of tips.

## 1. Setting

Keep the physical hypotheses of [polynomial switches §1](polynomial_switches.md). In particular \(n\le2N\), and z, the number of original low sites, and t, the number of deleted vertices plus the size of a cover of removed edges, are \(O(n^{1-\epsilon})\) for a fixed \(\epsilon>0\). We work in the actual residual graph F. Choose \(0<\lambda\le1/4\) for the [original block diameter](many_prescriptions.md#2-two-distance-observations) bound \(D=O(n^{1-\lambda})\), and write
\[
                 \alpha=\min(\epsilon,\lambda)/2000.
\]
Take **any** simple cycle C of length \(m\ge n^{1-\alpha}\). It has a private reserve, a subgraph meeting C exactly in a closed arc, giving all integer prices in an interval of width H between the ends of this arc. Its order is at most \(n^{1-20\alpha}\). When H is zero one edge suffices.

Each switch uses two vertex-disjoint nonempty closed arcs (distinct ends on each). Its support meets C exactly in those arcs. The other pairing of their four boundary contacts used here is fixed for that switch. Each offered choice realizes this pairing by two disjoint paths inside the support. All supports are mutually vertex-disjoint and miss the whole reserve. All graphs in these conditions are physical subgraphs of F. Write \(S_i\) for the nonempty set of integer savings at the changed pairing, relative to the sum of the two arc lengths. Negative savings are permitted. Use the [binary matrix](turn_switches.md#circuit-count-from-a-binary-matrix) at these switches, relative to C.

## 2. Uniform rank result

The binary rank is \(O(n^{1-\lambda/4})\) under either of the following assumptions.

1. At every switch one can select a single saving of the same strict sign throughout and magnitude at most \((H+1)/4\).
2. Every \(S_i\) contains at least two prices. Let \(d_i\) be the positive gcd of all differences within \(S_i\). Fix one sign \(\sigma\in\{1,-1\}\) for the whole system. At each switch with \(d_i>H+1\) require a positive integer \(c_i\le(H+1)/4\) with
\[
                     S_i\subseteq \sigma c_i+d_i\mathbb Z .     \tag{1}
\]
There is no sign condition when \(d_i\le H+1\), and no size bound on the prices of the original switches.

In particular no joint selection with more than \(O(n^{1-\lambda/4})\) changes makes one cycle, since such a selection gives a nonsingular principal block. No restriction on the order of the contact pairs is used.

**Three direct rungs.** Given two disjoint arcs on C having three distinct tips each, with three direct chords matching their tips monotonically after orienting the arcs separately, take the spans from first through last tips as the two intervals. With a and b the sums of the two first and the two second spacings, using any two of the rungs gives the same new pairing and the three savings
\[
                            a-2,\ b-2,\ a+b-2 .
\]
These have difference gcd \(\gcd(a,b)\) and residue \(-2\) modulo that gcd. Thus **eight consecutive reserve prices** suffice by the second criterion. Each cap takes a distinct chord, so the two passages are disjoint. This uses the three-price identity of the near-power switch calculation. The consequences here apply with no bracketing assumption at the reference length. The two arcs of each triple must still be disjoint from those of all the others.

## 3. Prices along a chain with fixed boundary

Here is the arithmetic for switches with \(|s|\le B\) at every \(s\in S_i\), \(B\ge2\). Take a chain of length l as in [fixed pairing rank](fixed_pairing_rank.md), with at most four new switches per step and compatible price choices. Add the common exterior reserve, still independent of every choice. For \(l/B^4\to\infty\), either criterion in §2 gives an interval of width \(\Omega(l)\) in the available total prices **in this one pairing**.

For the single saving criterion simply read the full changes of price in order. Successive magnitudes are between one and \(H+1\), so the reserve makes the translates touch or overlap.

For the other criterion, fix all switches present at the beginning of the chain, using one price each. Work with the new switches as they enter. The argument below is in savings, so the contribution of the exterior reserve can be reflected. At a stage call a positive difference \(e\le2B\) frequent if at least \(100 B^2\) switches already entered offer two choices at distance e. Call a step irregular if some new switch offers a positive difference that was not frequent before the step. There are \(O(B^3)\) such steps, by counting at most \(100B^2\) introducing steps per difference. Hence in the last half of the chain there is a run of at least \(2B\) successive regular steps, taking B integral. Consider the core of switches entered before that run. There are \(\Omega(l)\) of them. At most \(O(B^3)\) core switches offer any positive difference not yet frequent. There is at least one frequent difference, since every entered switch has a nonzero difference.

Let d be the gcd of the frequent differences and choose a frequent one A. For each frequent difference e set aside \(10B\) switches offering that difference, disjoint over e. There are enough by the threshold. At each of these use just the indicated lower saving or that saving plus e. Modulo A every multiple of d is a nonnegative sum of the available differences with fewer than A terms, by taking a shortest walk in the generated subgroup. Indeed all inverses are positive multiples in this finite group. The cost of this walk is at most \(2AB\). Add enough copies of A to obtain every multiple of d between \(2AB\) and \(4AB\). This uses at most \(4B\) such copies in addition to the walk, within the set-aside counts. Hence there is a translated d-grid of span at least \(2B\) among these savings.

Hold fixed all remaining core switches having any nonfrequent positive difference, using one saving each. Every other core switch can contribute its full span to the grid by overlap, since its differences are multiples of d and its diameter is at most \(2B\). Only \(O(B^3)\) switches were set aside or held fixed. Thus the grid has span \(\Omega(l)\).

If \(d\le H+1\), the reserve finishes. Otherwise every new switch in the run has all its differences multiples of d. No new frequency appears within the run. In particular its \(d_i\) is a multiple of d and its savings meet (1). Take any one value when each switch turns on and keep it thereafter.

Across the first \(2B\) steps, these partial sums displace the grid by at most \(8B^2\) in absolute value. Modulo d they follow the signed cumulative sums of the \(c_i\)'s. Those sums advance in one direction by between 1 and \(H+1\) at each step, and their unsigned final value is at least \(2B\ge d\). Including the initial zero, the residues plus the common interval of width H therefore cover the full residue group. Throughout the common interior of the shifted grids, after allowing for H more at each end, every desired price can be taken on its corresponding grid and reserve choice. Here \(H<d\le2B\). This gives the asserted interval. Only a single chain position is used at a time.

## 4. Localizing the rank

Set \(B=\lceil n^{\lambda/4}\rceil\), \(U=\lceil n^{1-20\alpha}\rceil\). Discard supports of order greater than B. There are at most \(n/B\), so deleting their rows and columns loses at most \(2n/B\) in rank. Every remaining saving has magnitude at most B. Suppose the remaining rank is at least \(n^{1-\lambda/4}\).

Remove the reserve arc from the cyclic list of sites. On the complementary open part give each of the two arc occurrences of each remaining switch weight equal to its **whole** support order, treating such an arc as a single item. Give every other site weight one. These weights sum to at most \(3n\). Each item has weight at most \(U/2\) for large n. Group consecutive items greedily into blocks of weight at most U. There are \(O(n/U)\) blocks. Label a switch by the pair of its blocks, allowing equality.

By rank subadditivity over all ordered pairs of labels, some rectangular block of the matrix has rank at least
\[
                     c n^{1-\lambda/4-80\alpha}.
\]
Thus the principal restriction to the union of those two labels has at least this rank. These switches occupy at most four blocks. Take the corresponding closed arcs of C, merging directly consecutive ones if desired. They form a region consisting of the arcs with the selected supports. Its order is at most \(4U\), by the weights. No unselected switch is changed and no weight or varying price on one is used. The complementary paths are at most four fixed outside strands, with the original reserve arc still in one of those strands. They can be as short as one edge. Cutting one point per outside strand determines exactly the pairing required at our region.

Apply [the fixed-pairing chain](fixed_pairing_rank.md) on this restriction. There are
\[
             l=\Omega(n^{1-\lambda/4-80\alpha})
                  \gg B^4
\]
steps, with diverging ratio in this last comparison. Indeed \(80\alpha\le .04\lambda\) and \(\lambda\le1/4\). The resulting common pairing may differ from that of the original C. Each selection uses only disjoint internal paths at the chosen switches together with the remaining fixed arcs in the region. The pairing gives no extra closed component, since the whole circuit is connected. Thus §3 gives **width \(\Omega(l)\)** in the sum of the price menu for this one region with the separate reserve prices. Every use of that menu respects one fixed pairing of the region ports.

## 5. Use the new pairing

Take one resulting physical cycle \(C'\), using the original reserve passage on the unchanged outside strand. It has length \(m'=m+O(U)\sim m\). The ports now delimit at most four disjoint arcs of \(C'\) in the region, **paired as required**, plus the single separate reserve arc. The region meets this cycle in exactly the new arcs. Since \(C'\) and C share outside edges, their ambient block is the same. Use [the private-region bound](reserved_arcs.md#1-holding-private-regions) at \(x'=m'/n\). In its notation,
\[
  W'\gg n^{1-18\alpha},\qquad
  g'=O(n^{1-\lambda/2+8\alpha})=o(l).
\]
The latter follows by using \(m'=nx'\) in the formula for the price cutoff. All the low-site and erasure conditions hold by the choice of \(\alpha\), \(g'=o(m')\), and the two regions together have order at most \(5U=o(W')\). We therefore cannot have the interval of §4. This proves the uniform bound.

This proof does not mix the original pairing and the activated pairing in a sum of prices. It also does not bound the total number of candidate switches when their rank is small. An independent review checked the pricing, localization, and use of the new pairing. The [local controls](check_uniform_switch_rank.txt) check the stepped residues, variable palettes, localization and activation. They do not give a numerical threshold for the asymptotic estimate.
