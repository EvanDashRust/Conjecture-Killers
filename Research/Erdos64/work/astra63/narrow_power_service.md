# Nearly fixed terminal lengths give almost complete power access

29 December 2026 UTC. This is a finite version of the [large-gcd service](large_gcd_service.md) phenomenon, replacing any congruence by a small difference between the extrema. It allows arbitrarily many losses in a cut if they are counted by disjoint approaches. The proof uses [the weighted rail cut](weighted_rail_cut.md), [the site-deficit estimate](site_deficit.md) and [the fixed-pair step](fixed_two_spare_step.md), with their comparisons and earlier computer-assisted inputs.

## Statement

Let F be a connected finite simple graph with distinct terminals s,t. Add one exterior vertex z with any incidences to F. The resulting simple graph is dyadic-free of order below the [one-defect minimum](terminal_comparison.md) N. Use any set of marks in F covering every internal site of degree below three **after counting z**. There is no degree requirement at the two terminals or z. Write d,b for the minimum and maximum simple s,t path lengths in F, excluding z.

For a path P an offer at its site x is a path from x to z of power price c, allowing 1 and 2 as well as all larger powers. It meets P only at x. There is a simple s,t path P with offers at all but
\[
                         202(b-d)+2|D|                  \tag{1}
\]
of its internal sites, where D is the mark set and \(\theta=1/100\). The offers are disjoint off z except for a matching of possible conflicts. **All left images \(i-c_i\) are distinct**, numbering sites i on P from s, including for the matched pairs. No upper bound on the price of a decoration was assumed. A matched pair need not be simultaneously traversable.

## Induction invariant

Use [the marked score](weighted_rail_cut.md#private-paths-to-marks), including its true coefficient \(\theta\). We may request either or both poles in addition to all internal positions. A requested pole must have degree at least two in the terminal core, the union of the simple passages in F. Allow a private path to a mark used in the score to start at a requested pole. Thus h is the maximum size of a vertex-disjoint family to D, each path meeting the passage just at its allowed starting site. As before singletons count at marks. Set
\[
                  M=\max_P (|E(P)|+\theta h(P)).
\]
Let K be the true terminal spectrum in F. We prove the result with at most \(200(M-d)+2(|K|-1)\) unserved positions including the requested poles. The cardinality term cannot increase on restriction and is superadditive under series concatenation by \(|K_1+K_2|\ge |K_1|+|K_2|-1\). This implies (1) with no pole requests. Induct on F, counting its edges, and orient all subsidiary through passages consistently from s to t. When composing two private offers from different pieces, the left images cannot coincide. Indeed \(i-c_i=j-c_j\) for \(i<j\) gives \(j-i+c_i+c_j=2c_j\), a forbidden simple cycle. It therefore suffices to check images of possibly conflicting pairs only. Each newly constructed offer avoids **both** terminals except possibly its starting site.

Retain the terminal core with the other components regarded as hanging at their individual joints. This is the usual block chain. Allow such a component at s or t to be dropped outright, since it has no part in a terminal passage or in a core-degree request. This cannot increase M and does not change d. Otherwise keep all internal attachments when passing to a series factor or parallel branch containing their joint internally. A joint with an unmarked hanging component has an actual offer there. Indeed the component must have an incidence to z, by the strict one-defect test restoring its joint and pruning that joint if needed. Keep these incidences and the edges to the joint. Merge the joint with z. A duplicate gives two. Otherwise the merger has at least two incidences and is the only possible loss, so a dyadic opens to the required power. A direct edge from a joint to z is already an offer of price one.

### Series

Split at any internal joint separating the two terminals. On both sides keep just the components toward their respective terminals, with the joint restored. Use the old requests on the exterior poles. If the joint has degree at least two in either side's terminal core, request it in one such side. Then \(M\ge M_1+M_2\) and \(d=d_1+d_2\). Indeed combine maximizing paths and their access families. Only the requested side may use the joint for an access. The returned offers are private between the two sides, and their exceptions add.

If neither side can take the request, the joint has degree two in the core. Supply the separate offer from a direct edge to z or an unmarked hanging component whenever possible. Otherwise the joint is marked or has an attachment containing a mark. With neither side requesting this joint there is an additional private link to a mark, possibly a singleton, so \(M\ge M_1+M_2+\theta\). This more than pays for one position. The single-edge base case has no requests or internal sites.

### Parallel

With no series joint, a direct edge between the terminals counts as a branch. Each component after deleting them with contacts to both counts as another branch with the contacts restored. Suppose there are at least two branches. We may ignore pendants at the terminals. If one branch contains an internal mark, take any other branch and recurse there with no pole requests. Its minimum is at least d. Its maximum score is at most M. If either pole was requested, there is an additional link from it to that unused mark, avoiding the opposite pole. This is because the discarded branch has connected interior and contacts at both ends. Thus in this case the score of the selected branch is at most \(M-\theta\), paying for both possible missed requests. The old mark might have been a lost incidence much earlier in the recursion.

It remains to consider the case with no internal marks. Call a branch poor if it has fewer than two internal incidences to z, counting also the incidences in all pendants attached at its internal sites. If there is any poor branch, the [site-deficit estimate](site_deficit.md) on that branch without z has deficit at most three, including the two possible leaf terminals. Therefore
\[
                         M\ge b\ge 2d-3.
\]
Here \(b\ge 2d-3\) uses the maximum of the **whole** parallel problem, which is at least the branch maximum. If \(b>d\), taking a shortest path and missing every request and every interior site costs at most \(d+1\le5(b-d)\), as required.

If \(b=d\), the poor branch has just a path as its terminal core, of length at most two. In fact every bivalent internal site of that core needs either its own z incidence or a separate hanging component touching z. There is at most one. A nonbridge block would have varying price by the [fixed-pair theorem with two spare bivalents](fixed_two_spare_step.md), since the internal sites of that block have no other core incidences. But now two disjoint branches of the same length one or two violate simplicity or square exclusion. Thus the exact poor case cannot occur.

When all branches have at least two internal incidences to z, the full comparison on the branches with z shows that both terminal degrees in F are exactly two. A higher degree at either leaves at most one loss in this comparison. Here use only the internal z incidences, with no direct edge from either pole to z. There are exactly two branches, each with a single incidence at either pole.

Each branch offers a power from either pole avoiding the opposite pole. Indeed remove the opposite leaf of this branch, keeping all internal incidences to z, and merge the chosen pole with z. A duplicate supplies two. Otherwise the merger has degree at least three and just the former neighbor of the deleted leaf can be deficient. The forced dyadic gives the required path. This is the [unused-branch test](large_gcd_service.md#assigning-the-arms).

For each branch calculate its d and M with no pole requests. Its interval between these numbers lies in \([d,M]\). If either inclusion loses at least \(\theta\) in width, recurse on that branch and simply pay for the two poles. Otherwise both branches have the same minimum d and maximum score M as the parent, since all scores are multiples of \(\theta\). Each actual through price is between d and M.

If one of the branch spectra is a proper subset of K, take that branch and pay for both poles by the cardinality term. Thus we may assume that both have exactly K. If \(M\ge 3d/2\), simply take a shortest path and pay for all sites by the width term. Otherwise recurse separately in each branch with no pole requests. For each possible active branch, use the opposite, unused branch for offers at both poles, dropping any unrequested ones afterwards. These two offers form a permitted conflict pair.

We can choose an active branch for which its unused branch's two left images differ. In fact a collision requires the returned active price r to equal \(c_t-c_s\), the difference of two powers from the unused branch. The two possible values of \(c_t\) are different, since equal power offers from t in the two branches would close a dyadic. Denote the smaller by L and the larger by H. If both choices collide, one returned price is \(<L\) and the other is \(H-c\ge H/2\ge L\). If the latter exceeds L then it is at least \(3L/2\), since \(H\ge 4L\) or \(H=2L,\ c\le L/2\). This contradicts \(M<3d/2\). If it equals L then \(L\in K\), giving a cycle of length \(2L\) by using that through price in each branch. This also is impossible, as \(L\ge2\). This calculation is why the cardinality term was retained. It permits different lengths to have been returned by the two recursive calls.

### The remaining nonseries case

There is no direct terminal edge and the open core is connected. Use two internally disjoint paths between the terminals by Menger. Their interiors can be connected by a rung, since both are nonempty and the open core is connected. Temporarily omit all permissions at poles, which can only lower M. Apply [the weighted rail cut](weighted_rail_cut.md#the-cut) to the entire graph, excluding z and with the original marks. Delete the indicated rail interior, mark all lost neighbors and recurse without pole requests in the retained component. Its new score bound has dropped by at least \(1/20\), its minimum cannot drop and its spectrum is a subset of K. This pays even for both original poles and finishes the induction.

The conclusion is about existence of **one** suitable path. It does not preserve a prescribed prior path. Every substituted branch or hanging choice is a subgraph of the original support. The matched offers only certify their two separate price possibilities. In particular the result does not compare an abstract marked graph with the one-defect minimum at an order where it might itself be an obstruction.
