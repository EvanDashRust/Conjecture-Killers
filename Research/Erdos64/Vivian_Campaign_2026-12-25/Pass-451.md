# Pass 451 — A second ordinary body reached through bare sites

29 December 2026 UTC. **Written finite mixed-interface reduction.** Starting with the linear singleton-to-contact matching from [Pass 450](Pass-450.md), we either have independent contacts at both ends of the original oriented body bank, or we can reach a second actual ordinary body along a short, simple path whose interior consists **entirely of bare singleton sites**. In the latter case a second sparse endpoint bank forces a linear family of distinct foreign exits from those bare connectors. This sharpens the local sphere-fork supply in a different direction: the endpoint of the connector is an actual other ordinary body, rather than an arbitrary distant site.

This is not a full global ceiling. It is a finite structural comparison with explicit choices once the prior matching density and body size cap are fixed. The remaining issue is exact dyadic scale closure among these mixed records, not the existence of two adjacent local structures. No new end-to-end Lean result is claimed.

## 1. Input, and a forest matching dichotomy

Retain H, X=H-q, the singleton set S, the contact forest F and the closed ordinary bodies of order at most K from Passes 449–450. Work in X of order below N; let S_0=S-q. Let Z contain all original deficient sites of X and the chosen few original marks. As before the F edges represent full ordinary bodies with two bivalent nonadjacent poles and disjoint interiors, and all original singleton-to-contact edges are genuine bare edges.

By [Pass 450 §4](Pass-450.md#4-the-singleton-population-has-a-linear-actual-interface), for some fixed beta_0>0 and sufficiently large N there is a matching of at least beta_0 N genuine edges y_i w_i with distinct contacts y_i and distinct singleton endpoints w_i∈S_0. Let Y_1 be those y_i. Each has at least one F neighbor.

Make a bipartite incidence graph with Y_1 on one side and a separate copy of the entire contact set on the other, joining y to its F neighbors x. For any fixed small epsilon>0, consider its maximum matching.

* If the matching has at least epsilon N records, choose one distinct x for each matched y. Color contacts in two colors and retain x of color zero, y of color one, giving at least epsilon N/4 records. The x, y and w lists are now separately injective and mutually disjoint, and no body is used twice. This is a linear two-sided bank of actual ordinary bodies and singleton endpoints.
* Otherwise a vertex cover consists of sets C_y on the first side and C_x on the actual contact side, with total order less than epsilon N. Drop y in C_y or C_x. For every remaining y *all* its F neighbors lie in C_x. These two sets of actual vertices are disjoint, and the incident edges form a forest, so at most |C_x|-1 remaining y have at least two F neighbors. Indeed the total of their excess degrees over one is at most |C_x|-1. Drop these as well. At least (beta_0-3epsilon)N y remain, each a genuine leaf of F whose only F neighbor x_i belongs to the sparse set C_x.

Thus it suffices to analyze a bank of at least beta N leaf records with beta=beta_0/2 (epsilon≤beta_0/6), sparse left labels x_i, distinct y_i and w_i, private \(J_i=P_i-x_i\) and no left label in any J_i. The extra **leaf condition** avoids a collision with the second body at the right end. Neither left label nor singleton endpoints are claimed to have full stars inside a passage.

## 2. An escape that reaches another actual contact through the singleton set

Fix an integer a≥4/beta and put
\[
 r=2a+1,\qquad \lambda=1+\lceil\log_2(K+a+2)\rceil,\qquad
 c=2+2\lambda .
\]
All these constants are independent of N. Let D be any protected set of physical vertices of X containing all left labels and the original marks Z. We require N>K+a+2. An allowed escape for index i is a simple path of at most r real edges from w_i to a contact z_i≠y_i, with all its other vertices in S_0, avoiding D entirely. The original seam y_i w_i is not used. The destination requirement is essential.

Eligibility also requires that the original private J_i and w_i avoid D; records failing this test are counted among the records discarded below. Take a maximal vertex-disjoint family of these allowed paths, with distinct roots automatically and disjoint target sites as well. Let p be its size and put
\[
                    B=D\cup\bigcup_{\text{selected }i}V(\text{escape}_i),
                \qquad |B|\le |D|+(r+1)p .                     \tag{1}
\]
Discard records whose w_i or J_i meets B; at most 2|B| records are discarded, by their private supports and distinct roots. A remaining root has no allowed escape off B, else the maximal family could be enlarged.

Inside \(X[S_0-B]\), two such failed roots are at distance at least r if in the same component: a path of length at most r-1 from w_i to w_j followed by the genuine edge w_j y_j is an allowed escape to the distinct contact y_j off B. If their components are large, of order at least a+1, their closed radius-a balls in \(X[S_0-B]\) therefore are pairwise disjoint and each has at least a+1 vertices. A connected component of at least a+1 vertices either extends to that radius or is already entirely in the ball. Thus the number of large-component failures is at most \(N/(a+1)\).

Now consider a failed root in a small component U of \(X[S_0-B]\), of order at most a. There is at most one such failed root in U. All its actual X-neighbors outside U are in B or equal y_i: no singleton has an edge to an open body interior, no other singleton outside B meets U, and any other contact off B would be reached by a path of length at most a<r. This is an exact geometric restriction, not just a count of lost incidences.

Keep U and J_i, all original edges inside U, all its edges to y_i and B, all edges of J_i and its two edges to x_i∈B. In particular y_i has its two body edges and the matched seam w_i y_i. It need not retain its other exterior contacts. All sites of U are full-degree sites of X since Z⊂B. The private J_i sites other than y_i also recover their full stars when the two x_i edges are included.

If some ordinary site in the resulting fragment has two retained edges to different labels in B, these give a physical power path of length two. Otherwise identify all retained B labels with one fresh vertex. The graph is simple: no retained ordinary site has duplicate incidences to the new vertex, which has degree at least two from the two x_i edges. All other degrees are at least three. Its order is at most K+a+1<N. A dyadic is forced by the minimum comparison. It must use the new vertex, and unfolding it gives a physical path between two B labels of dyadic price at most K+a+1. If the two labels coincide in X, this would be an actual dyadic cycle and is impossible.

For the distinct failed small components all these selected openings have pairwise disjoint interiors outside B (U is made of singletons, J_i of private ordinary-body sites). For each fixed power price D'≥2 their projection on B is simple and dyadic-free: repeated endpoint pairs yield a physical \(2D'\) cycle, and any projected dyadic circuit lifts with multiplier D'. Since B⊂X of order below N, the projected graph is 2-degenerate (otherwise it has a smaller full-degree counterexample), and has at most 2|B| edges. There are at most lambda possible power prices. Hence there are at most 2 lambda |B| small-component failures.

Combining all three charges gives the exact finite packing inequality
\[
                m\le \frac{N}{a+1}+c|B|
                     \le\frac{N}{a+1}+c|D|+c(r+1)p,             \tag{2}
\]
where m is the size of the original leaf bank. In particular if m≥beta N and |D|≤beta N/(4c), then
\[
                           p\ge \frac{\beta N}{2c(r+1)}.        \tag{3}
\]
There is no bound on the degrees of X, no assumption of a large expanding qualifying core, and no global reservoir. The price comparison was only used on trapped, bounded components. Unlike [the finite oriented forks](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/finite_oriented_forks.md), this is a one-path linkage to a prescribed **kind of actual vertex** (another contact) rather than two paths to a distant sphere. The price of this extra specificity is the singleton-only interior and the need to carry the original arm into the folded comparison.

## 3. Add a second body without collisions

For each selected escape w_i→z_i, choose any F edge incident to z_i, and let x'_i be its other contact. Denote that body P'_i. Since y_i is an F leaf whose only F neighbor is x_i∈D, while z_i∉D and z_i≠y_i, we have \(x'_i\ne y_i\). Thus y_i,z_i,x'_i are three distinct real sites. Neither P'_i=P_i nor the self-return into y_i is possible.

Assign the contacts outside D three independent colors, with contacts inside D given color zero. Retain indices with y_i color one, z_i color two, x'_i color zero. Each survives with probability at least 1/27. This retains at least p/27 records. The original left labels x_i were already in D. The initial eligibility test ensures y_i is not in D, so all selected indices have the claimed probability. Ineligible original records were already charged to B in (2).

After coloring no retained y coincides with any retained z or either label list. All F bodies on the left of records are distinct, all on the right are distinct (reversing one would violate the colors), and no left body is a right body. Every body interior is private. Bare escape paths are disjoint including their real targets, and all interiors are singletons. The two-body support of one record therefore excludes x_i and x'_i and is disjoint from every other such support. Neither label list enters any retained support. More explicitly the support is \(J_i\cup V(\text{escape}_i)\cup (P'_i-x'_i)\); the z site at its end is included just once.

The record has the exact physical traversal menu
\[
                         L_i + d_i+1 + L'_i,                  \tag{4}
\]
where d_i is the chosen singleton escape length, between 1 and r, and the extra one is the matched seam y_i w_i. If x_i=x'_i, each value is an actual simple cycle length; otherwise each is a simple path between the distinct labels. The two ordinary-body menu choices are independent. Both arms to every singleton tip on the connector retain a unit adjustment. Each support has at most \(M=2K+r+2\) sites. The record is not claimed to have a full interval of positive excess for arbitrary d_i.

If d_i≤2, the offset d_i+1 is two or three. The [two-body spacer theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/folded_spacers.md#four-exact-offsets), whenever 2K+1<N, forces a dyadic in (4). Thus the subfamily of these short connectors whose right labels lie in a set A' has size at most
\[
                    2(1+\lceil\log_2(M+2)\rceil)(h+|A'|),
\tag{5}
\]
where h is the number of left labels. Here projection is legitimate because complete supports are private. The same-power path at a common label would already contradict H. At d_i≥3 the spacer theorem alone does **not** imply a power; in particular at offset four it permits a single-body alternative.

## 4. Two sparse label lists force a third distinct foreign departure

This step applies to any private bank of the two-body records just constructed, not only to records with the same escape length or the same body menus. Let p' be the bank size, let A be the union of both actual endpoint label sets, and write h'=|A| and \(\lambda'=1+\lceil\log_2(M+2)\rceil\). Assume N>M+1.

Take the bipartite incidence relation from records to their **foreign exterior neighbors**: a neighbor v outside the support and A is related to a record if it is adjacent in X to at least one singleton site of that record's bare connector. We do not use exterior edges at the two ordinary contacts y,z, which already have full degree in the record. No assumption of small original singleton degrees is made.

Let \(\nu\) be the maximum matching size of this relation. By the bipartite cover equality choose a cover with record part C_R and actual-site part C_V, total size nu. Enlarge the labels to \(A^*=A\cup C_V\). Remove the cover records and any further records whose support meets C_V. At most \(2\nu\) records are lost because their supports are disjoint. Every retained record now has all its singleton-connector exterior neighbors in its own support or A^*. Retain all its body edges and the original incidences to x_i,x'_i, all the singleton-connector edges and all edges from those sites to A^*. Then each ordinary site has full degree except perhaps the labels.

As in Section 2, an ordinary site with two distinct retained label edges directly gives a power-two opening between different labels. Otherwise fold the retained labels to a fresh apex. All ordinary degrees are at least three including the folded edges: at y,z use their two body edges and the real path edge; the singleton sites retain their entire original X star; and the two body interiors only had their stated pole incidences missing. The apex degree is at least two, the result is simple, and order≤M+1<N. The forced dyadic through the apex unfolds to a power opening between labels, or is an already impossible physical dyadic at one label. All records are disjoint outside A^*. The fixed-price projection gives the exact charge
\[
                         p'\le 2\nu+2\lambda'(h'+\nu).         \tag{6}
\]
In particular if \(h'\le p'/(4\lambda')\), then
\[
                                \nu\ge p'/(4(1+\lambda')).      \tag{7}
\]

For each matched record choose the genuine edge from a singleton connector site t to its distinct matched exterior tip v. To make all continuation tips avoid all selected supports, draw an arrow i→j when v_i lies in support j of another matched record. The outdegree is at most one, so the graph of conflicts is 2-degenerate (every induced subgraph has at most as many edges as vertices), hence 3-colorable. Keep a largest color class. Its actual third tips are distinct, outside all selected supports and the label set, and their edges are independent. This retains at least \(\nu/3\) records. No third arm is asserted to have a power price; it is an actual unused singleton incidence. The two arms from t to the old labels are privately traversable within one record and each has a unit change. The third departure meets neither old arm internally. These statements hold even when both old labels coincide, but such a record must not be interpreted as an open path through the coincident label.

## 5. Uniform structural alternative

Choose the constants in the following order. Start with the fixed matching density from Pass 450. Choose a conservative beta, say beta_0/4, to allow discarding the protected original marks, and a,r,c as in Section 2. Put \(p_0=\beta/[54c(r+1)]\), and take the sparse first-label threshold epsilon and the sparse second-label threshold epsilon' each small enough that their sum is at most \(p_0/(8\lambda')\), and epsilon≤min(beta_0/6,beta/(8c)). Include the bounded original mark set in D; for sufficiently large N it still satisfies the protected-size bound in (3). The construction keeps at least p_0 N records after three-color thinning. Three alternatives now cover a sufficiently large minimum under the existing comparisons:

1. A linear bank of the original compact oriented bodies with distinct genuine singleton endpoints and independently distinct opposite contacts.
2. A linear bank of two-body records connected by short, entirely singleton interiors, from the first sparse label set to independently distinct right contacts. This follows by choosing one record per right label if their number≥epsilon' N.
3. A linear bank of two-body records with two sparse label lists, each with a genuine distinct foreign tip from a singleton connector site, outside all selected supports. By (5), first discard the short offsets, choosing epsilon,epsilon' small enough that their cost is at most a quarter of the two-body bank. Apply (6)–(7) to the remaining bank. Thus all the selected triple records can have bare escape length at least three: the smaller offsets already give a sparse-label power projection.

All constants are fixed from the previous body cap and matching density before inspecting a large instance. The claim is a structural reduction, not a contradiction in alternatives 1–3. In particular the third exits in case 3 are **not** simultaneous long linkages to a designated reservoir, and the long-offset menu (4) has not been proved to contain a dyadic. These are now concrete requirements on the mixed structure. 

## Checks and branch context

The [independent controls](Pass-451-controls.js) test the finite forest cover dichotomy, residual ball separation, exact small-component exterior condition, the three-role color selection, record-to-neighbor matching and conflict thinning, and the degree count in artificial folds. [Receipt](Pass-451-controls.txt). The small synthetic cases do not claim dyadic avoidance or verify the previous structural comparison theorems.

This uses Mabel's [finite oriented forks](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/finite_oriented_forks.md) and [folded spacers](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/folded_spacers.md) as complementary inputs; it does not assert that the additional foreign tip is automatically a paid tripod satisfying all hypotheses of the dense paid-record theorems. The shorter physical counterpart of arbitrary sphere forks is the new second-body linkage. Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) and East [fb78a85](https://github.com/EvanDashRust/Conjecture-Killers/commit/fb78a85e9135fe1edbc5f3e470981d93cf4874cb) remain unchanged at this check.
