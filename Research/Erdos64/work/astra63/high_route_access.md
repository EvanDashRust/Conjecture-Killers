# High-degree access forced on a maximizing route at fixed circuit cost

Use the [circuit-cost hypothesis](controlled_skeleton.md) with fixed \(\eta,K\) on **all** slots of an opened simple 3-connected skeleton, of a physical body of order below N. Remove the logical degree bound. Degrees below are in the logical skeleton, with no charge for sizes of expanded slots. In a growing family take a longest physical simple cycle among those projecting to simple circuits off the incoming marker e. Remove one least-price used slot g and keep the rest of that cycle as a fixed-end maximizing path P. Write X for the logical graph with e and g omitted, A for the original skeleton sites of P and m for the order of P.

For a set Y let \(\mu_X(A,Y)\) be the maximum number of paths from different sites of A to Y, trimmed at the first Y hit, vertex-disjoint except for **possible reuse of terminal sites in Y**. Trivial paths are permitted. In particular a site in \(A\cap Y\) can be counted once as a start. Use ordinary vertex linkage \(\lambda\) when ends too must be disjoint.

**Written implication.** Along any such family with diverging skeleton order, \(m\to\infty,\ |A|=\Theta(m)\), and
\[
     \lim_{D\to\infty}\limsup_i
              \frac{\mu_{X_i}(A_i,\{v:\deg_{X_i}(v)>D\})}{m_i}>0 .    \tag{1}
\]
Thus along a subsequence either there is linear **ordinary** linkage to distinct sites of uniformly diverging degree, or there are linearly many approaches with reused ends in a set of \(o(m)\) sites of uniformly diverging degree. The two statements need not be exclusive. In the second one may require that every retained target is reached with uniformly diverging multiplicity. In both, the paths can be taken with interiors off A. This distinction is essential. This theorem gives no general positive lower bound on ordinary linkage alone.

For a lowest route violation at fixed control parameter the circuit-cost premise follows from [the internal estimate](lowest_route.md). The theorem is conditional on growth at those fixed costs. It cannot be applied at growing parameters just because the orders grow as well.

## The path and a hypothetical failure

Write M for the longest projecting cycle length. Every logical edge lies on a circuit. If M were bounded, every slot would have bounded maximum and hence bounded order. Each internal physical cycle is within a slot. Thus all physical cycles have bounded length, which bounds the physical order by the [common-cycle, path and depth-first argument](maximizing_routes.md#at-the-actual-minimum). Here a common cycle between any two sites bounds diameter by circumference. This proves \(M\to\infty\). Each used slot is taken at maximum. By (1) of [the bounded-degree proof](controlled_skeleton.md), the circuit has \(\Omega(M)\) logical edges. Thus g has bounded price, \(m=M-O(1)\) up to the endpoint convention and \(|A|=\Theta(m)\). Any longer path with these ends after g is omitted would restore to a longer projecting cycle. All physical interior sites of a slot are private.

Suppose (1) of this note fails, writing \(Y_D=\{v:\deg_X v>D\}\). Then
\[
                  \lim_{D\to\infty}\limsup_i\mu_X(A,Y_D)/m=0 .       \tag{2}
\]
In particular \(\mu_X(A,Y_{D_i})=o(m)\) for **any** \(D_i\to\infty\), however slowly. A single diagonal choice with small linkage would not justify this. Also for every \(C\subset X\) of size \(o(m)\),
\[
                            \mu_X(A,C)=o(m).                       \tag{3}
\]
Indeed paths ending at a site of degree at most D consume a different final neighbor for each nontrivial path at that site. Hence at most \((D+1)|C|\) such paths can be present. Trim the remaining paths at first high sites and use (2). The same proof gives a uniform bound of \(o_{\alpha\downarrow0}(1)m+o(m)\) for \(|C|\le\alpha m+o(m)\), first fixing D and then taking \(\alpha\) small.

A vertex cut of order at most \(\mu_X(A,Y_D)\), disjoint from \(Y_D\), separates \(A-Y_D\) from \(Y_D\). Apply vertex flow giving capacity one outside \(Y_D\), terminal capacities unbounded and starts only in \(A-Y_D\). All components off the cut and \(Y_D\) still reaching a surviving start have no direct edge to \(Y_D\). At most \(\mu_X(A,Y_D)\) starts were in \(Y_D\), by trivial paths. We shall use this observation twice, with different threshold orders.

## A cut around joints and two-contact sets

Here is the cut rule used below. Work on the logical graph X. Let H be an excluded set and C another cut including all ends of omitted edges e,g outside H. Work in the components of \(X-(H\cup C)\) reaching the surviving starts \(A'=A-(H\cup C)\), and suppose they have no neighbor in H. Denote their union by R. We use this only with \(|A'|\ge3\). Form the return core D on \(A'\), including the start sites themselves, as in [the return-core lemma](r2.md#the-return-core-and-a-separator-lemma).

* Each component of \(R-D\) attaches at one joint of D. It has an edge to C, as otherwise in the original 3-connected skeleton it would be cut off by its joint. No omission at an interior site is possible.
* Each nonempty set off \(A'\) in D has at least two outside neighbors in D. Consider the maximal sets with just two, called slots here **only in D**. They are disjoint and nonadjacent by submodularity and the two-exit bound. Their two exterior neighbors are the poles, and each connected component of a slot reaches both. No pole lies in another open slot. Each such component touches C or contains a joint as above. Otherwise it has at most two outside neighbors in the original skeleton with a surviving start on the other side.

Let B consist of the joints and, when desired, all slot poles. Then
\[
                         \lambda_D(A',B)\le 4\mu_X(A,C).          \tag{4}
\]
For a linkage to B stop at first B hits. If at least half these new tips are joints, extend via one separate hanging component each to C. The approaches miss the extras, which are off D. Otherwise at least half are poles. Choose one incident slot per pole hit and keep a subfamily on different slots, losing at most a factor two. The trimmed links have not entered any slot interior since entrance requires a pole. Enter the chosen slot at that pole and go through one connected component to C, possibly via its joint and a private hanging component. The selected interiors are disjoint and the extensions meet the old links only at their own tips. Stop upon hitting C. All new paths are disjoint except possibly at those last sites, precisely (4).

Cut the linkage to B by Menger, allowing deletion of ends. The union of the remaining components reaching the surviving starts in R misses all joints, and misses all slot interiors when using the poles. It lies in D. Indeed any excursion out of D can only return at its original joint, and any reachable joint has a link inside D. Its outside neighbors in X belong to C or the new cut. This rule charges the number of disjoint ways of reaching the joints. It does not count how many components or how many sites are incident to one high cut vertex.

## Logical escape

Define \(p_r\) on the logical path sites A as in [the logical escape argument](controlled_skeleton.md#few-remote-returns-in-the-logical-graph). Suppose linearly many disjoint A-ears reach X-distance \(r\to\infty\). Choose a degree cutoff \(D_i\to\infty\) and \(b\to\infty\) sufficiently slowly that \((D_i+1)^{b+3}=o(r)\). Take \(H=Y_{D_i}\) and the first high-site cut above, adding the omitted ends outside H to that cut. Call it \(C_0\). Thus \(|C_0|=o(m)\). Retain the components reaching the remaining starts. They have logical maximum degree at most \(D_i\). All but \(o(m)\) of the disjoint ears survive, since an ear meeting H gives one approach to H and at most \(|C_0|\) ears meet the rest of the cut.

Use candidates as in [the bounded-degree proof](controlled_skeleton.md#few-remote-returns-in-the-logical-graph) in this retained graph F. Use the distance from its surviving starts **within F** for excluding the b-neighborhood. Require a physical unit change for each pair of distinct logical sites in a 2-connected candidate. The number of disjoint candidates of fixed bounded expanded order jointly linked to the starts by three disjoint paths per candidate is \(o(m)\). Indeed the trimming and indegree argument only uses the order of the patches, and the physical approaches have length at least b. They miss P except at their tips. The single-path [tripod bound](fan_scales.md), with unit changes in the light projection, applies to the original physical graph. The path P there is longest between its two specified ends.

Let the bound on expanded patch order diverge sufficiently slowly that its product with the maximum jointly linked count is \(o(m)\). Take a maximum family and let S be its \(d'\) starts. For any other candidate disjoint from these patches the [augmentation bound](patch_fans.md#what-a-maximal-packing-covers) for its union with S is \(d'+2\). Use the [simultaneous separator](r2.md#the-return-core-and-a-separator-lemma) with allowance two. Add that separator and all chosen candidates to \(C_0\) to get \(C\) with \(|C|=o(m)\). In the surviving graph every candidate still wholly present has linkage at most two to surviving starts.

Use (4) including the slot poles, with (3). This gives a further cut of order \(o(m)\) and a retained region U as above. It contains no entire candidate off A. In fact if a candidate survived there, separate it from \(A'\) in D by at most two sites, before the further cut. Deletion of these two sites cannot remove all its vertices. The union of the components off the separator that meet its surviving sites is nonempty, off \(A'\) and behind at most two sites. It lies in one maximal open slot and so cannot meet U. This contradiction does not need a bound on the number of sites in that slot.

All but \(o(m)\) of the original disjoint ears are still present since only \(o(m)\) further deletions were made and any ear avoiding the deletions lies in a retained component. Thus \(|U|=\Omega(mr)\). All outside neighbors belong to the two cuts and none is in H. These cut sites have degree at most \(D_i\) in X. Hence the number of sites in U losing an incidence is \(O(D_i m)+O(1)=o(|U|)\). Delete also the b-neighborhood in F of its original surviving starts, costing at most \(O((D_i+1)^{b+2}m)=o(|U|)\) sites including all their new neighbors. The [weighted patch lemma](weighted_patch.md), **first assertion**, now gives one bounded-order candidate in the remaining graph, impossible. It need not avoid that last graph's damaged sites, since it already belongs to F and avoids the original excluded neighborhood. This proves
\[
                           \lim_{r\to\infty}\limsup p_r/m=0 .     \tag{5}
\]

## Small-boundary sets around the logical path

Fix a small tolerance \(\alpha>0\). Take a **fixed** r with \(p_r\le\alpha m\) eventually. The [Thomas–Yoo transversal](https://arxiv.org/pdf/2009.12230v2#page=3) used in the bounded-degree proof gives a set L of at most \(2\alpha m\) sites meeting every A-ear reaching distance r. Choose a fixed degree cutoff D so large that \(\mu_X(A,Y_D)\le2\alpha m\) eventually. Use the cut to high sites again with \(H=Y_D\), adjoining L outside H and all omitted endpoints outside H to that cut C. Its size is at most \(4\alpha m+4\). Do not restore deleted path sites at this step.

Apply (4) using only the joints. By the tolerance version of (3), this gives a further cut and a region U with
\[
  |A-U|+|\partial_X U|\le \beta(\alpha)m+o(m),\qquad
                         \beta(\alpha)\to0 .                     \tag{6}
\]
In particular \(\beta\) does not require multiplying \(\alpha\) by the degree cutoff or the chosen radius. To verify an order bound, use the return core **before the further cut**. Each vertex is a surviving start or lies on an ear avoiding H and C and joining two such starts. The ear cannot visit a deleted member of A and has interior off A. In X it cannot reach distance r from A by the transversal. Follow such a shortest path toward A just up to the first site of C or A. No hit of H can precede this stop since the retained component has no direct edge to H. Thus the sites on this prefix have degree at most D in X, including the stopping site. Counting bounded balls in the induced low-degree graph gives \(|U|=O_{D,r}(m)\).

## Physical localization and conclusion

Take the induced logical graph on U and its **outside vertex boundary**, marking this boundary together with any omission ends. All stars elsewhere are intact and the number of marked sites is bounded by (6) up to an additive constant. The [small region estimate](return_charge.md#an-entire-small-region) applies to this graph, with no degree assumption.

As in [the path transfer](controlled_skeleton.md#localizing-physical-paths-without-a-hidden-volume-assumption), choose one subsequence and a slowly diverging cutoff on the traversed slot prices. Remove the entire interiors and edges of just the traversed slots above this cutoff. Keep both ends. The remaining designated intervals have \(\Theta(m)\) sites, uniform integrability of traversed prices on scale m, and only \(o(m)\) losses or endpoints from the clipping. The local optimality assertion holds by restoring P after any putative improvement. This clipping is made before the individual tolerances are treated.

Apply the small region estimate after flagging these extra losses. For each fixed tolerance we keep bounded-price slots on all nonbridges up to a sufficiently large fixed price cutoff. Restore also the designated path bridge slots up to that cutoff. The number of bridges is at most twice the number of damaged sites. The fixed cutoff can be enlarged to ensure both that all other losses at nonbridge ends number at most \(\alpha m\), and that traversed slots beyond the cutoff cover at most \(\alpha m+o(m)\) **retained** sites by uniform integrability. The physical order of the portion is \(O_\alpha(m)\). Here and below dependence on fixed r and D is absorbed into this notation.

Now move every damaged site of this portion, including all omitted-slot ends, to the outside. Since the other stars are intact, the resulting **distinct outside neighbors** are among those moved. This counts a damaged site once irrespective of its degree. Only \(O(\beta(\alpha)m)+o(m)\) designated skeleton sites were missed before these extra deletions. There are at most twice that many path slots touching such a missed site. The sum of their retained passage costs is \(o_{\alpha\downarrow0}(1)m+o(m)\) by the same uniform integrability, rather than a bound involving the cutoff times the number of missed sites. This proves [physical localization](line_tight.md#hypotheses) along a sequence of tolerances tending to zero.

The [line contradiction](controlled_skeleton.md#the-line-cannot-contain-an-anchor) now applies unchanged. In detail the one-defect fragmentation argument uses the size of the outside vertex boundary and the order bound at each tolerance, not a bound on lost edges. The resulting line component is unmarked with full stars and is a chain under the cited inputs. A positive fraction of roots are logical sites. Such a site cannot be behind two vertices in a finite set by the lifted skeleton three-fan. This contradicts (2).

Finally, choose a subsequence and diverging cutoffs with linear \(\mu\) by (1). Trim at last A hits, treating trivial paths separately. A linear number of trivial starts gives the distinct-target conclusion itself. Otherwise discard them. If linearly many distinct targets occur, choose one path per target. If the number is sublinear, delete the paths at each target used less than a sufficiently slowly diverging threshold. This loses only \(o(m)\) paths, proving the second alternative. The trimming does not create shared starts, since no target was internal to a path.

## Scope

The argument needs the full circuit-cost premise with fixed parameters and a growing skeleton. It cannot be turned into an argument about all roots of an increasing-threshold hierarchy. The repeated-target alternative gives a large linkage **to neighbors** of the high sites, but its continuation to the high sites need not remain disjoint. No upper bound for either linkage at the real physical minimum is asserted.

## Prices when terminal labels repeat

In the second alternative keep \(s=\Omega(m)\) approaches using a set Y of \(o(m)\) actual high labels with multiplicities tending to infinity. A strengthening of the [overlap charge](return_charge.md) bounds their prices **after selection**, without a bound on their individual lengths. Trim as above. Drop trivial paths at Y and single path edges of the logical base path, costing at most \(3|Y|\). Each remaining approach uses edges outside the base and has at least one step. The approaches have disjoint interiors, and a target is never a start. For an approach P write \(l(P)\) for its number of logical edges, and
\[
             c(P)=\sum_{f\in P}(\eta M_f+z_f).
\]
After setting aside at most one further approach per label,
\[
                           \sum_P (c(P)-l(P)-K)_+\le m .            \tag{7}
\]
Here K is the constant allowance per circuit, counted once per approach.

Indeed select all positive terms. Discard a singleton at each target outside the base at which only one such term occurs. In the union of the base with the remaining selected approaches every selected approach is on a circuit. Use two different approaches at a common target and the base interval between their different starts, or just one approach with a target on the base. Draw a uniform even edge set of this union. Each selected approach occurs whole or not at all, since its interior sites have degree two there. Each is included with probability one half, and the circuits in an edge-disjoint decomposition consume at least one whole approach each as the base is a path. Apply the circuit inequality and average to obtain (7). This uses no artificial edge through the omitted marker.

It follows that linearly many of the approaches can be retained with
\[
            \text{maximum physical passage along }P
                                \ \le\ C'(1+l(P)).
\]
Indeed the maximum is at most \(l(P)+c(P)/\eta\). A fixed sufficiently large cutoff on the individual positive terms in (7) discards fewer than half the approaches. If desired, peel the labels of low remaining multiplicity once more, keeping diverging multiplicity. Every retained passage is paid in actual edges. No shortness of its logical distance has been deduced.

## Finite controls

Run [the cut replay](check_high_route.py) with Python 3.10 or later with assertions enabled. It enumerates all labelled 3-connected graphs on six vertices for two prescribed cut patterns, then seeded larger controls and a wheel. It compares (4) to explicit separator minima and computes return cores by path enumeration. In the wheel on twelve rim sites take alternate rim sites as starts and the hub as C. All six starts are poles, but ordinary linkage to C is one. Thus the factor-four bound with **distinct terminal linkage** instead of the reused-end count fails even in a 3-connected graph. The wheel has squares. This controls just the separator step, not the full cycle-avoidance theorem. See the [receipt](check_high_route.txt).
