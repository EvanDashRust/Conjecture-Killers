# Pass 736 — unified unrestricted mixed-cell growth across both bands

1 January 2027 UTC. **Erdős #64 remains OPEN.** We combine Pass 734's 15-, 27- and 30-site cells with Pass 735's 51-, 54-, 57-, 60- and 63-site cells into **one freely mixed palette**, with no condition on actual intercell port distances, no upper bound on exterior vertex degree, and no low-density premise. For an actual induced triangle region U with induced maximum degree at most three whose triangle quotient is tiled by any mixture of these eight induced cycle sizes, we prove
$$
                        \boxed{|N_H[U]|\ge(1+1/21168)|U|.}
$$
This is stronger than merely allowing either earlier palette separately. In particular mixed short/long contacts are no longer an unpriced escape. The proof uses independent random cyclic intervals on the large cells, then a weighted conflict-graph argument on the small cells. Its key new step explicitly transfers expected independent-set weight from old-old contacts to the remaining difficult 9-to-large contacts.

## 1. Actual mixed regions and the forest license

Use the definitions and true order-minimum hypotheses of [Pass 734](Pass-734.md) and [Pass 735](Pass-735.md). H is dyadic-free, U is an induced region partitioned into actual triangles, and the induced physical maximum degree is at most three. Q is its simple subcubic triangle contact graph. Each Q cycle of length d lifts all physical lengths in [2d,3d], so it avoids the integer cycle bands [2P/3,P] for powers P of two.

Select k≥1 disjoint induced Q cycles, with cell lengths in the two palettes
$$
     \mathcal S=\{5,9,10\},\qquad \mathcal L=\{17,18,19,20,21\}.
$$
At each cell the actual intercell contacts have distinct ports. Set D_L=floor((3L-1)/7). Two contact edges at a cell are compatible when their shorter cyclic port distance is at most D_L. By Pass 735's general spectral lemma and its all-eight-palette small-A check, any subset of actual intercell edges having compatible pairs at every cell and excluding parallel edges is a simple forest. In particular it has at most k-1 edges.

We call the lengths in S small and those in L large. Define m_L, the maximal number of external ports in an unqualified cell in the subsequent power-path test, by
$$
 m_5=1,\quad m_9=m_{10}=2,\quad m_{17}=3,\quad
 m_{18}=m_{19}=m_{20}=m_{21}=2.
$$
Set endpoint weights
$$
                        a_L=\frac{56}{55(L-m_L)}.
$$
A physical contact e between L- and M-cells has weight w(e)=a_L+a_M. We will prove some compatible nonparallel forest contains at least the sum of the weights of **all** contacts. This will imply
$$
               \boxed{\sum_i a_{L_i}p_i\le k-1,}               \tag{1}
$$
where p_i counts all actual selected-cell contacts at cell i, including every incompatible and parallel edge. No claim is made that the full contact multigraph is itself a forest.

## 2. Physical parallel rosters and random cyclic intervals

Independently at every large cell L, choose a uniformly translated cyclic interval of D_L+1 of its ports. Discard any contact at that cell whose port is not chosen. A contact having two large ends is retained initially only if both endpoints are chosen. An old-small end imposes no condition at this stage. Any two incident retained contacts at a large cell are now compatible.

Write p_L=(D_L+1)/L for the marginal retention probability at a large endpoint; in this section p_L is a probability, not the physical contact count p_i of (1). If two ports in a large L-cell have shorter distance d≤D_L, their joint inclusion probability is (D_L+1-d)/L. Indeed the interval length is less than half the circumference, so exactly D_L+1-d translations contain both. Incompatible pairs cannot both survive. Distinct large cells make independent choices.

We must account for parallel groups among the retained edges. For all 36 unordered endpoint-length pairs in the eight-palette family, the exact physical roster from Pass 735 extends directly: normalize one edge to ports (0,0), and a second contact at cyclic distances d,e is possible only if all four two-body cycle lengths
$$
                 2+d+e,\quad 2+L-d+e,\quad
                 2+d+M-e,\quad 2+L-d+M-e
$$
are allowed. For larger groups require distinct physical ports and the necessary two-body test for every pair. The checker enumerates these finite port arrangements, not arbitrary host graphs. In particular:

* Among two old-small cells, the only possible parallel case is a 5-to-10 connection at distances (2,5), already incompatible at the 10-cell.
* Among 5-to-large connections, parallelism is possible only for lengths 18 through 21, at (2,5), with multiplicity at most two.
* Among 9-to-large connections the only possible parallel case is 9-to-17 at (4,3), i.e. the pair is incompatible at the 9-cell. Among 10-to-large connections the possible cases are (10,17) at (5,3), (10,20) and (10,21) at (5,10); all have at least one incompatible end.
* Among two large cells, Pass 735's bounds still apply, in particular each actual edge has at most one possible parallel mate that is compatible at both endpoints.

Therefore after the random interval choices, remove one edge uniformly from any surviving parallel pair with **both** ends compatible. Such groups have at most two members. For old-small pairs and for 9/10-to-large contacts, if two parallel edges survive they must already be incompatible at an old-small end, so no separate pruning is necessary. The surviving edges have no conflicts at large ends, and any remaining parallelism is represented by an incompatibility at a small end.

Consider first a large-to-large contact. It has retention probability at least
$$
 p_Lp_M-\max_{(d,e)}
 \frac{(D_L+1-d)(D_M+1-e)}{2LM},
                                                               \tag{2}
$$
where the max is taken over compatible possible parallel mates and is zero if none exist. The subtraction is the probability of joint retention times one half, since at most one such mate exists. Formula (2) covers the weight a_L+a_M in every one of the fifteen unordered large-length cases; the exact rational comparisons are included in the checker. This also gives an alternative to Pass 735's stricter greedy-probability correction in its one tight large-large pair type.

For a 5-to-large contact, the analogous lower bound is p_L-(D_L+1-5)/(2L) if there can be a compatible parallel mate, and p_L otherwise. Every one of the five cases covers a_5+a_L. These edges, like the surviving large-large edges, are conflict-free after pruning: the 5-cell has no local incompatibilities, and the large endpoint has already been thinned.

## 3. The old-end conflict graph and its triangles

Define the small-end conflict graph before random thinning. Its vertices are the actual contacts (including contacts between two large cells, which are isolated in this auxiliary graph); two edges conflict here if their two ports at a shared small cell are incompatible. In a 5-cell this local graph is empty, in a 9-cell it is an induced subgraph of the cycle of distance-four port pairs, and in a 10-cell it is a matching of opposite ports. The degree contributions are respectively bounded by 0,2,1. After the large-cell thinning and compatible parallel pruning, this auxiliary conflict graph restricted to the retained vertices accounts for every remaining conflict.

We may process all triangles consisting of old-old contacts in advance. By the physical triangle classification of Pass 734, any such conflict triangle must include a 10-to-10 contact, of degree two in the conflict graph. This degree remains at most two even in the presence of arbitrary mixed small-to-large contacts: the two 10-cell endpoints each have at most one local conflict, and both are already spent on the triangle. Select that contact into our independent set and delete its closed neighborhood (the triangle). Its three deleted weights sum to at most 6a_10 or 2a_9+4a_10, both less than one. Repeat until all old-old conflict triangles have been removed. Those chosen contacts have no remaining conflict neighbors, and because both endpoints are small they do not interfere with the subsequent random thinning.

The surviving conflict graph after thinning is triangle-free:

* A mixed edge at a 5-cell has no small-end conflict; at a 10-cell it has at most one.
* For a mixed edge at a 9-cell, any two potential conflict neighbors share that old 9-cell. Three contacts there cannot form a triangle in the local distance-four cycle. For the other two to conflict elsewhere, they would have to be parallel at another small cell. Old-old parallel contacts involving a 9-cell are impossible by the physical roster. The large endpoints have no surviving conflicts, by construction.
* Thus no triangle involving a mixed edge survives. Large-only edges have no remaining conflicts, and the pure old-old triangles were removed before the random choices.

Its maximum degree is at most four, and every independent set of it (together with the earlier selected triangle contacts) is a compatible, nonparallel forest.

We now apply the self-contained degree-sensitive triangle-free independence estimate from Pass 734:
$$
             \alpha(F)\ge\sum_{e\in V(F)} f(d_F(e)),
 \qquad f(0),\ldots,f(4)=1,\tfrac12,\tfrac25,\tfrac{17}{50},
                              \tfrac{127}{425}.
                                                               \tag{3}
$$
The function is decreasing with positive decreasing successive differences. In particular its smallest decrease in our degree range is f(3)-f(4)=7/170. We must show the expected right side of (3), after the large random choices, pays the weights of all contacts not already removed in the triangle step. This is an existence proof with explicit probabilities, not a numerical random graph experiment.

## 4. Old-old weight and the mixed-neighbor credit

Every surviving pre-thinning old-old contact stays present during random thinning. Its degree cap is the sum of its two small-end conflict caps, at most four. As in Pass 734, the corresponding f-value covers its weight, since the small endpoint weights are precisely 14/55,8/55,7/55.

Let r_e count the old-old contact e's conflict neighbors that join a 9-cell to a large cell, measured after the old triangle-removal step and before random thinning. Each such neighbor has removal probability at least 10/19: its large port survives with probability at most 9/19, and none of these contacts has a compatible parallel mate requiring additional pruning. No independence between those removal events is required.

Every actual neighbor lost increases the f-value by at least 7/170—even if the old-old contact initially had smaller degree than its cap. Thus its expected f-value exceeds its baseline weight by at least
$$
                   r_e\,\frac{10}{19}\frac7{170}
                   =r_e\frac7{323}> r_e/50.                   \tag{4}
$$
Reserve a credit of one fiftieth for each such adjacency. Each reserved credit corresponds to exactly one old-old to 9-to-large conflict adjacency before random thinning. It is counted once, and the credits will pay the mixed contact weights that need additional support.

## 5. The difficult 9-to-large contacts

The 10-to-large case needs no credit: an edge there has at most one remaining old-end conflict, is retained with probability p_L, and contributes expected f-weight at least p_L/2≥a_10+a_L for all five large lengths.

Consider instead a contact e from an old 9-cell to a large L-cell, not removed by the initial triangle step (which removed only old-old edges). It is retained with probability p_L and has at most two pre-thinning conflict neighbors at the old end. Let x∈{0,1,2} count the ones that are old-old edges; the other at most 2-x join the same old 9-cell to large cells. Conditional on e being retained, each of these latter neighbors has retention probability no greater than 5/8:

* If its large label is different from the large label of e, the random interval choices there are independent and the probability is at most 9/19<5/8.
* If it is the same large-cell label, the physical two-body roster forces the unique parallel case (9,4),(17,3). At the 17-cell the interval has length eight and the two contact ports have distance three, so conditional retention is exactly 5/8 by the cyclic overlap formula. There is no additional compatible parallel pruning in either case.

Thus conditional expected conflict degree is at most x+(2-x)·5/8. For d=0,1,2 we have f(d)≥3/5-d/10. Without needing independent neighbor retentions, linearity of expectation gives
$$
  \mathbb E[f(d_F(e))\,1_{\{e\ survives\}}]
          \ge p_L\left(\tfrac{19}{40}-\tfrac{3x}{80}\right).
$$
Add the x credits reserved for this edge in (4). The exact rational inequalities
$$
 p_L\left(\frac{19}{40}-\frac{3x}{80}\right)+\frac{x}{50}
                 \ge a_9+a_L,\qquad x=0,1,2,\quad L\in\mathcal L
                                                               \tag{5}
$$
all hold. The checker tests all fifteen cases. Thus the expected degree-sensitive f-contribution plus credits pays the weight of every 9-to-large contact.

Summing over all contacts: large-large and 5-large are paid by actual retention with f(0)=1; 10-large are paid by the local degree-one bound; old-old weights are paid by their baseline and supply the credits; the last difficult 9-large weights are paid by (5). Credits are transferred only along the adjacency for which they were reserved, so nothing is counted twice. The old-old triangles were separately paid by one selected contact each.

Linearity of expectation and (3) now produce at least one outcome of the large-cell interval choices and compatible parallel pruning whose forest size is at least the total weight of all original actual intercell contacts. Its size is at most k-1 by the forest theorem. This proves the unrestricted contact bill (1), including mixtures of both palettes.

## 6. The actual physical boundary inequality

First assume the original triangle quotient Q on t triangles of U is entirely tiled by the chosen eight-palette cells, so the physical order u=3t≤63k. Each cell has L canonical free ports. At ports not used by mutual cell contacts, choose one actual exterior edge to B=N_H(U)\U, except for at most d_0≤1 real missing degree demand at the bivalent defect. Write h_i for the number of chosen exterior ports and b=|B|. The largest port weight is a_5=14/55. Thus (1) gives
$$
    \sum_i a_{L_i}h_i \ge \sum_i a_{L_i}L_i-k+1-14d_0/55.
                                                               \tag{6}
$$

The two previous passes have already verified the physical power-path qualification test at all eight lengths. A cell with h_i>m_{L_i} provides a pair of selected exterior ports with an actual internal path that, after the two exterior edges, has power-of-two length in {8,16,32}. For the small cells only 8,16 are needed. For larger cells Pass 735 checks all port subsets of the requisite sizes; the actual path-length interval for a cyclic direction of d Q edges is [2d+1,3d+2]. Disjoint cells have disjoint physical interiors, including when the chosen end labels outside U are reused.

Choose one actual route per qualifying cell. Each equal-power bank projects to a simple dyadic-free graph on the real exterior labels; order-minimality gives at most 2b routes per bank. Hence q≤6b for the total number q of qualifying cells. Since a_L(L-m_L)=56/55 uniformly across the entire palette, we also have
$$
                  \sum_i a_{L_i}h_i\le
             \sum_i a_{L_i}m_{L_i}+(56/55)q.
$$
Combining with (6) yields
$$
                56q\ge k+55-14d_0,\qquad
                336b\ge k+55-14d_0.
$$
Since u≤63k,
$$
                         \boxed{21168b\ge u.}
$$
The inequality is a fixed growth factor whenever the actual induced distance ball satisfies this complete mixed-tiling premise. No ambient degree cap on B or restriction on the selected cells' original intercell contacts appears in the proof.

## 7. Coverage, internal degree excess, and scope

If s of the t triangles are in the induced cell pack, mutual contacts to the unselected Q vertices consume at most 3(t-s) additional canonical ports, each of weight at most 14/55. The same accounting yields
$$
                 \boxed{336b\ge k+55-42(t-s)-14d_0.}
$$
Writing theta=s/t and using k≥s/21 gives
$$
               b\ge\frac{883\theta-882}{21168}\,u
                          +\frac{55-14d_0}{336}.
$$
So sufficiently complete packing is enough. If fully designated mixed cells have a few sites of internal excess degree, discard whole cells containing an internal degree≥4, retaining only actual induced clean cells. If E is the sum of positive internal degree excesses over three, the removed physical order is at most 63E. Applying the full-coverage theorem to the remaining region gives
$$
                    21168b\ge u-1333647E.
$$
The right side may be uninformative if the excess is large. As before, the smaller constants from Passes 732–735 remain valid under their stronger respective premises.

The new all-eight-palette calculation eliminates mixed short/large contacts as an escape in the complete induced-cell class. It does not force this tiling to occur in every slow-growing ball. Rather than optimizing additional special cell constants, the next work returns to **arbitrary radial balls** and tests whether their degree deficit and available short cycles impose a general growth-versus-structure alternative. The global fixed multiplier, radius-seven floor, unrestricted ceiling and conjecture remain open.

[Exact checker](check_pass_736.js) and [receipt](check_pass_736.txt): all 36 physical parallel pair rosters, exact cyclic interval overlaps, 15 large-pair probabilities, 25 mixed weight tests, old f-weights, triangle payments and mixed-neighbor credits. The selection argument itself is analytic and applies at arbitrary k; the finite controls certify the bounded port arithmetic and probability inequalities. No new graph census or Lean end-to-end proof is claimed.
