# Distance to a boundary of arbitrary size at the local passage scale

31 December 2026 UTC. A generalization of the isolated-side distance argument, using the [short logical detour theorem](sparse_logical_detour.md) in two different regions. An auxiliary triangle bounds **every** internal path by a constant times the largest proper passage, without paying for the number of labels. This lets the power projections be summed at the prices of the individual sides.

## 1. Model and bound

Take a genuine rigid opening below the one-defect minimum N with 3-connected completion R. Let S be a set of actual logical sites including the marker ends. Use any collection of components W of \(R-S\). More generally, allow private disjoint connected interiors W with all their R stars going to their own W or to S. A contact is a site of S adjacent to W. A proper passage joins **two distinct contacts** through W, missing S internally, using no edge within S. Its costs are from true slots. Suppose W has at least three distinct contacts, automatic when there are at least three outside sites. Write
\[
   b_W=\max \{\text{true maximum cost of a proper passage}\},\qquad
   r_W=\max_{u\in W}\operatorname{dist}(u,S).
\]
The latter is logical distance up to first contact. Each interior has a nonempty set of proper passages.

For every fixed \(\delta>0\) there is an unevaluated \(C_\delta<\infty\) such that, at every \(B\ge2\),
\[
 \#\{W:B\le b_W<2B,\ r_W\ge\delta b_W\}
        \ \le\ C_\delta\, |S|\log_2(2B)/B .                     \tag{1}
\]
There is no condition on the size or maximum degree of a W.

In particular if there are k components, \(|S|=O(k)\) and the \(b_W\) tend uniformly to infinity, then off \(o(k)\) components
\[
                              r_W=o(b_W)
\]
uniformly. Indeed the right side of (1) is summable over dyadic B starting from any diverging lower cutoff. One may take any such subfamily of components, measuring the error relative to \(|S|\) instead. No common upper scale is needed. We obtain distance to **some** contact, without requiring a particular last label or a small price on its incident slot.

## 2. A bound independent of the number of contacts

Give each logical edge weight equal to its true maximum. For one W put \(b=b_W\). Then **any** simple path in W has weight at most \(15b\).

A simple internal path between two sites adjacent to S costs at most \(2b\). If their contacts can be chosen distinct, extend at once. Otherwise take a path from another contact through W to a first hit on the internal path and use the more expensive side to the original common contact. This gives a proper passage carrying at least half the weight. The estimate includes trivial internal paths.

An internal circuit costs at most \(2b\). Two disjoint approaches from different actual contacts to different circuit sites exist by Menger. Otherwise a single deletion separates the surviving circuit from all remaining contacts inside W with its contact edges, impossible by connectivity of R after that deletion. Trim at first hits and use the more expensive arc.

Add **three new sites** forming a triangle, joining each new site to every W site having a contact. Keep only W, the new sites and these new edges. This simple graph is 3-connected. After any two deletions a triangle site remains, and each surviving W site still reaches a surviving W site adjacent to S, by taking an R path to S after the same internal deletions. There are at least four vertices.

Assign zero weight to the new edges. A circuit visiting the triangle sites uses at most three portions inside W, costing at most \(6b\) by the first calculation. By [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) ten cycles cover every edge of a specified simple path at least four times. This proves the \(15b\) bound. No triangle edge is used in a physical comparison.

A slot to S costs at most b by extending to a different contact in W. Thus a simple internal path with two additional contact slots costs at most \(17b\).

## 3. A geodesic away from all contacts

Call W bad if \(r_W\ge\delta b_W\). At large b take a shortest path from a farthest site to S and its initial subpath J of \(\lfloor\delta b/4\rfloor\) edges. It is geodesic in W. All its sites have distance at least \(3\delta b/4\) to S. In W mark the sites at distance at least \(\delta b/4\) from J. Proper J-ears through a mark have packing bounded in terms of \(\delta\), by [stabbing and monotone zigzags](deep_stem_cut.md#1-two-packing-facts) and §2. The [marked-path transversal](https://arxiv.org/pdf/2009.12230v2#page=3) gives \(Z_W\subseteq W\) of \(O_\delta(1)\) sites hitting these ears, possibly at their ends.

Take the return core T on \(J-Z_W\) in \(W-Z_W\). Every site in T has distance less than \(\delta b/4\) from J in W by splitting at successive J visits. It therefore has distance at least \(\delta b/2\) to S. A component U off T in \(W-Z_W\) touching T has one joint x there. At each x with such a U touching S choose one such U.

Each chosen U gives a power-priced path between different labels in \(S\cup Z_W\) of price at most \(17b\), missing these labels internally. Indeed U sees at least two different labels by 3-connectivity since the outside contains many J sites. Restore its true slots including edges to x and the labels. Identify the label ends to one site. This is strictly below N. A duplicate or dyadic gives the required path, possibly using x. Equal labels at both ends of a dyadic opening are impossible by original avoidance. The path uses whole slots, so §2 applies.

If instead the fold stays simple and dyadic-free, the merged vertex has degree exactly two and x degree at most two. Otherwise we obtain a smaller one-defect comparison, pruning x if it is a leaf. In particular in the logical graph induced on U at most four sites have lost stars. A physical incidence at a pole is counted at least once per incident slot before deleting the pole. The [sparse logical distance theorem](sparse_logical_detour.md#statement) shows that every two sites inside U are at logical distance \(o(b)\) there, uniformly, since by §2 every physical route maximum is at most \(15b\). This includes the immediate case of a single site. Thus x is at distance at most \(2+o(b)\) from some site of S. This contradicts the distance property of T. This proves the power assertion for all sufficiently large b.

There must be \(\Omega_\delta(b)\) such joints. Otherwise keep T, all of \(Z_W\) and all hanging components at T that do not touch S, with all edges among the retained vertices of W. All of J is still present, **including** the sites of J used in the transversal. Only \(Z_W\) and the chosen joints may have lost R incidences. The component containing J has the same distance between its ends as before, since vertices were deleted in W and the whole geodesic was kept. It has maximum physical price at most \(15b\). If the number of chosen joints were \(o(b)\) this again contradicts sparse logical detour. This argument gives an absolute positive lower fraction depending on \(\delta\) by excluding a contrary sequence.

## 4. Projecting with the true label identities

Consider t bad interiors in the indicated B band. Put \(Z=S\cup\bigcup Z_W\), of order \(|S|+O_\delta(t)\). The opened power paths in §3 are private outside Z, including distinct joints when used. At any fixed power p the projection on Z is simple, since two parallel records close to \(2p\). It is dyadic-free by lifting one circuit using all its p passages. Hence it has at most \(2|Z|\) edges by the order comparison and 2-degeneracy. In particular the projection does not include any formal triangle vertices. There are \(O(\log(2B))\) prices. We obtain
\[
                 tB\le C'_\delta (|S|+t)\log_2(2B).
\]
Absorb the t term at large B. At the remaining bounded B, take just one power per W by identifying **all its contacts** in the complete expansion of that W. At least three different contacts give full degree at the merged site, forcing a duplicate or dyadic. Project at fixed powers on S exactly as above. This completes (1).

## 5. Application to private stems

Apply (1) after the [private-component comparison](private_stem_cut.md), using as the **whole** contact universe S in the theorem the union of all L sites and the sparse labels of that comparison. Its size is \(O(H)\). The selected \(\Omega(H)\) components each contain a path of diverging length, so \(b_W\to\infty\) uniformly by §2. Thus we may require simultaneously on a linear family \(r_W=o(b_W)\), and repeat the contact-graph step of the cited proof using \(l=r_W\) separately at each W. Eligibility uses the same sparse labels as there, not the enlarged universe. Each move adds only original rail sites to the sparse list, with at most ten rounds. Consequently the assigned starts, still distinct, can reach the sparse labels by private proper arms of logical length \(o(b_W)\), at the individual scale even when \(b_W/H\to0\).

The chosen arms, charging all slot maxima, have true maximum \(o(b_W)\) **each** after negligible losses. In this application \(b_W=O(H)\). A violation on a linear subfamily would give \(o(H)\)-step arms with the nonbare bill dominating the bare bill. The last test of [private stems §4](private_stem_cut.md#4-the-long-approaches-are-almost-bare) excludes this, since it needs only little-oh length and dominance, also for bounded lengths. The same works for any such list of short approaches.

This compares a real cheap access with the **largest proper price at any pair of contacts in that component**. It need not reach the ends witnessing that maximum. A single component can have many distinct cut labels or incidences. The logarithm of (1) is at the local price B.

[Controls](check_boundary_depth.py) and [receipt](check_boundary_depth.txt) test the triangle completion and weighted reduction on small graphs.
