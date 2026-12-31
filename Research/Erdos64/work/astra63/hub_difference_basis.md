# A difference basis forced by the two directions at many real exits

31 December 2026 UTC. [Vivian 602 and its countercontrol](https://github.com/EvanDashRust/Conjecture-Killers/blob/9b3258a7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-602-Addendum.md) leave a concentration on even one actual exterior label. They illustrate the difficulty of a single station residue modulo seven. Here the **simultaneous availability of many positions in the central links** forbids that modulus. The proof does not assume polynomial physical volume.

## 1. Necessary system

Use the fixed-rate expanding logical graph of [weighted exclusion §5](weighted_linear_closure.md#5-a-stronger-consequence-inside-a-common-ordinary-derivation), with common logical circumference \(M=O(n)\) and all the private physical and strict one-defect comparisons there. We work on a growing sequence. In particular the ordinary slot maxima are polynomial, but no order bound in terms of their prices is used. The hypotheses allow unbounded logical degree. Use \(t=\lceil\log_2^4(2n)\rceil,\ R=\lceil3\sqrt{t}\rceil\).

Apply weighted pruning, restore a fixed expansion rate by further pruning, and use [linear prescribed prices](linear_prescribed_anchors.md) as in [the fixed-expansion argument](weighted_linear_closure.md#2-a-linear-family-with-long-powers). Write E for the resulting stable graph, K for the omitted sites, T for the central skeleton of E, H for the resulting fixed modulus after taking a subsequence and \(\phi\) for the anchor potentials. All T-to-T paths in E are genuinely bare. Every link, with its attached pieces at internal sites, has a bounded **logical** number of vertices. Here and below constants can depend on the fixed expansion rate. We have \(|K|=O(R^{325})\). For a constant \(c_*>0\) the actual prescribed range extends from \(R^{40}\) to \(c_* n\), with the stated endpoint escape condition. No physical cycle can use a label twice.

Put
\[
          d=H/\gcd(2,H),\quad
          \mathcal P_H=\{r\bmod H: 2^k\equiv r\bmod H
                                      \text{ for infinitely many }k\}.
\]
We have \(d\ge3\), since H has an odd factor greater than one. The following condition is necessary. There must be a set \(B\subseteq\mathbb Z/H\) with
\[
 \begin{split}
   (B+B)\cap\mathcal P_H &=\varnothing,\\
   B-B &\supseteq \{2j\bmod H:j\in\mathbb Z\}
        \quad\text{except possibly }H/2\text{ when }4\mid H .      \tag{1}
 \end{split}
\]
In particular **\(H\ge21\) and \(d\ge12\)**. Also H cannot be \(2^a q\) for \(a\in\{0,1,2\}\) and q an odd prime power for which 2 generates the group of units. The finite check in §5 gives further exclusions. The set B need not consist of prices at one label. Its proof uses one traversal per label on a physical cycle.

## 2. Consecutive exit positions

In E discard each originally low anchor and both poles of every link with an originally low internal site. There are \(O(n^{.98})\) such deletions. A depth-first search through the remainder, stopped when a quarter of E has finished, gives a stack of order \(\Omega(n)\) by fixed expansion of E. Trim to first and last anchors, losing bounded order. This gives a path on \(\Omega(n)\) whole links of T, with disjoint open parts and no shared poles except consecutive joins. A passage uses one actual expansion between its anchors. No link can be a unit since every through price is a multiple of d.

Use the individual K folds of [receiver mass §2](weighted_receiver_mass.md#2-power-routes-to-actual-labels), including the full private slots on each link and its actual exits. Only \(o(n)\) of the links need be discarded as sources. Indeed a failed fold gives a physical power opening between two different K sites with \(O(1)\) logical steps, hence only \(O(\log n)\) possible powers. Alternate links supply disjoint closed supports off K. The fixed-power projection gives \(O(|K|\log n)\) failures. For a bounded multiple of one support order to be strictly below N, discard also the boundedly many large exceptions as there. These discards concern the choice of stations. The through paths of all the links stay in the long path.

At each remaining link use [the exact series section](nested_power_spokes.md#pole-degrees-and-the-first-long-series-piece) **before choosing one large spoke**. Its hypotheses hold in the individual successful fold because the entire through graph is bare with prices congruent modulo H and divisible by d. It supplies a through path P with a series section of constant transit length \(l\ge d\), and at each of the \(l-1\) consecutive internal positions there is an actual path to K off P. This last assertion uses [the construction at every position](nested_power_spokes.md#supplying-every-position), not a single position from its final numerical test. The path can start through an unused alternative. Its true unfolded endpoint is a site of K. It lies in the expanded link with its hanging material and its actual edges to K. It projects to a simple logical arm of bounded length through whole slots ending at that same label. No other K vertex occurs.

Fix P and these particular logical arms, one per indicated position. At all discarded links choose arbitrary through paths. This gives one simple bare reference path in E. We never use two positions from the same link simultaneously, so within-link conflicts caused by unused alternatives are harmless.

## 3. All necessary positions admit cheap prices

On each fixed logical arm take its full physical price menu U with independent choices. If \(e(U)=\max_{[a,b]\subseteq U}(b-2a)\) is at least \(R^5\) on more than constantly many of these records at the same actual label, take two with disjoint closed links. A shortest path in E between the two closed links connects their anchors and has length \(O(R^3)\). It is bare and internally outside both links. With the two bounded approaches, the two arm intervals give an interval of actual cycle prices with positive excess. This forces a dyadic. Thus there are \(O(|K|)=o(n)\) such records. Discard their whole links as sources.

On all remaining records \(\min U=o(n)\) uniformly. The [slot estimate](shadow_prices.md#1-results-and-scope) gives \(e(U)\ge c\min U-o(M)\) by adding the attaining intervals over a bounded number of steps. Now \(R^5=o(n)\) and \(M=O(n)\). This uses the signed estimate even if the original opening is not itself enclosed. No uniform bound on individual ratios of maximum to minimum is needed.

## 4. A sum across distinct labels

At a position i measured from the first anchor x of its oriented link with last anchor y and chosen total p, let a be its cheap exit price. Give the label z of that exit the two residues
\[
               a+i+\phi(x),\qquad a+p-i+\phi(y) \pmod H.        \tag{2}
\]
Their difference is \(2i\), using \(p\equiv\phi(x)+\phi(y)\) and \(2\phi(y)=0\). A residue carries a specific direction of approach. Keep it at z only if the same residue and direction occur at least \(R^{40}\) times there. There are \(O(H|K|R^{40})=o(n)\) deleted occurrences. Discard all links with such a loss for the choice of one link below. When using the retained residues as contact pools, keep all their occurrences on the path before this last discard. A single link has boundedly many occurrences.

Fix one entirely surviving link. Take the labels z from one exact section there, and let \(A_z\) consist of all retained residues at that label, forgetting direction only after recording how to realize each value. There are only boundedly many chosen labels, with multiplicity suppressed. For **any nonempty subset** I of those labels,
\[
                   \left(\sum_{z\in I}(A_z+A_z)\right)
                                  \cap\mathcal P_H=\varnothing. \tag{3}
\]
In this formula the two residues assigned to the same label can coincide and can request the same direction.

To prove (3), use the real cyclic connection program of [receiver mass §3](weighted_receiver_mass.md#3-a-cap-on-frequently-used-labels-for-small-powers). We give the details that permit this more general choice. Place the labels of I in cyclic order. At each label prescribe its incoming and outgoing values independently. Choose records at distinct occurrences, always on disjoint closed links. For all but the final connection, a departure record and the next arrival record are chosen at that step. Delete all earlier closed links and paths in E and prune back to expansion \(\Omega(R^{-2})\). This omits \(O(R^8)\) sites or fewer since earlier connectors cost \(O(R^4)\) each and there are boundedly many visits. Each desired pool has at least \(R^{40}\) members. Require the two whole links and the length-\(R^{16}\) outward continuations of the bare reference path at the requested anchors to survive, far from the two ends of that path and far from each other. Each missing site spoils at most \(O(R^{16})\) records, by the path coordinates and boundedly many positions per link. Separation by \(3R^{16}\) from the first selected occurrence costs the same order. No step requires both occurrences at a label to be selected before its first connection.

Delete the two closed links except for the requested anchors and prune this last expander once more. At most \(O(R^4)\) further sites are lost. The two continuations therefore reach the new graph in \(O(R^4)\) steps and give an actual short connection there, after erasing loops. It is bare by its two anchor ends and avoids both links off the requested contacts. The continuations themselves are never reserved for later use. At the last connection choose two more properly spaced records by the same rule. The earlier paths and links and both final links off the selected anchors have total size at most \(R^{10}\). Even after one further deletion one of the outward segments remains connected to its endpoint and is too long to lie off the giant, proving the endpoint test in the stable theorem. This also works with just one label and no earlier joins.

All the fixed short material has cost \(o(n)\), including the chosen real arm prices. The sum in (3) is exactly the total residue after closing, because each anchor connection contributes its two endpoint potentials. If that residue were in \(\mathcal P_H\), choose a dyadic of that residue below \(c_*n\) and above \(c' n\) for a sufficiently small fixed \(c'>0\), possible by the bounded modulus and eventual periodicity. Subtract the actual fixed cost. The remaining request is in the correct endpoint class in \([R^{40},c_*n]\). The final prescribed connection therefore makes one simple physical dyadic cycle, a contradiction. Distinct physical arms intersect only at their required common label. No vertex of K is used at two visits.

Take \(B=\sum_z A_z\) over the distinct labels from the chosen section. Equation (3) gives the sum exclusion. For any one occurrence of (2) there, keep the same summand at every other label in two points of B. Their difference is \(2i\). The consecutive internal indices cover at least \(d-1\) consecutive classes modulo d. Doubling maps these to all but at most one element of the subgroup of doubles modulo H. Differences also include zero and are closed under negation, so only a nonzero self-inverse element of that subgroup can be missed. This proves (1).

## 5. Consequences and an arithmetic limit

One can keep expansion \((1-o(1))\alpha\) in E for fixed initial rate \(\alpha>0\). After the deletion in [bare pruning](bare_expander_core.md) start from the original graph with that entire missing set and prune at loss fraction \(1/\log n\) by [stable pruning](stable_expander.md#pruning). The removed order is \(O_\alpha(t^{145}\log n)\), still \(O(R^{325})\). The new graph is inside the previous bare remainder. Use its current rate in every accepted modulus trial, losing only a further \(O((\log R)/R)\) fraction. All uses of bounded expansion above still apply.

In particular (1) forces **\(\alpha\le1/11\)** for the original fixed rate. Indeed each link has at least \(d-1\) interior sites since every through length is divisible by d. T has unbounded order and \(O(n)\) edges by disjoint interiors. A minimum-degree anchor has degree \(k=o(n)\). Take it, its own hanging parts and all the open link parts at its k neighbors, including the hanging parts inside each link. This set has order \(o(n)\) by the constant bound on each part, has at least \(1+k(d-1)\) sites and has at most k exterior neighbors in E. Apply the retained expansion and \(d\ge12\), proved below. This conclusion allows arbitrary growth in the orders of the physical slots.

Suppose \(H=2^a q\), where \(a\le2\), q is an odd prime power \(p^r>1\) and 2 generates the units modulo q. Then \(\mathcal P_H\) consists exactly of the multiples of \(2^a\) not divisible by p. At \(a=0\) or 1, testing twice each element of B forces every element to be divisible by p, contrary to the required difference 2. At \(a=2\) it forces every even element to be divisible by p. The difference 4 must occur, so there must be two odd members in the same class modulo four but in different classes modulo p. There can be no member in the opposite odd class, since its two sums with this pair cannot both be divisible by p. Now the required difference 2 must use two even elements, also impossible. For \(a=2\) the only possible missing difference is \(2q\ge6\), so both tests used were required.

For the [finite test](check_hub_difference_basis.py), keep only residues b with \(2b\notin\mathcal P_H\). Join two different residues when their sum is outside \(\mathcal P_H\). Any B satisfying (1) extends to a maximal clique in this graph, and adding compatible residues cannot remove a realized difference. The enumeration stops at the first surviving clique on each positive row and exhausts the negative rows for all H through 64 with odd part greater than one. The surviving moduli are
\[
           21,\ 24,\ 28,\ 30,\ 31,\ 35,\ 40,\ 42,\ 48,\
           51,\ 56,\ 60,\ 62,\ 63.
\]
See the [receipt](check_hub_difference_basis.txt). These are only survivors of the necessary system. In particular \(H=7\) and \(H=14\) are both excluded, despite the example with one fixed spacing in Vivian 602. There the stations miss the consecutive internal positions required by §2.

The obstruction cannot be finished by (1) alone. Already at \(H=21\),
\[
                            B=\{0,3,6,7,12,14\}
\]
has every difference and avoids every recurrent power in its pair sums. For every position i there is an arithmetic cost c with \(c+i,c-i\in B\), by choosing a pair of difference \(2i\). This even realizes the directional condition with a single label if no other price properties are imposed. A positive representative can always be taken. Neither these costs nor (1) enforce the full physical stars. In particular a family of *genuine ordinary* menus with that cheap support has not been constructed.

The finite comparisons above are reproducible arithmetic checks. The physical reduction uses the cited written expansion, pricing and local spoke arguments. A fixed expansion rate is required in the proof. There is no unconditional bound on the stable modulus for a family of diminishing rates.
