# Simultaneous intervals on prescribed paths at a local circumference cut

30 December 2026 UTC. Written extension of [polynomial cuts](polynomial_cut.md) and [Vivian 515](https://github.com/EvanDashRust/Conjecture-Killers/blob/0665eafe/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-515.md). This removes the ambient price factor J, retains arbitrary endpoints, and gives physical routes into a smaller-scale packing that avoid every other named source. An open path only pays if its actual alternatives do not already have sufficiently positive excess.

## 1. Statement for paths

Let G be finite simple dyadic-free of order at most the one-defect minimum N. Take a set H of h vertices including all sites of degree below three, and an integer \(L\ge4\). Mark any collection of components of \(G-H\) whose circumferences are below L. No condition on the other components. Work in the induced subgraph X on H and the marked components, so all X-sites outside H retain their full stars from G.

Let k vertex-disjoint physical paths of positive length in the marked components be prescribed, with lengths \(r_i\). There are actual intervals \([l_i,u_i]\) for paths with those very endpoints, **simultaneously** available in \(X-H\) with vertex-disjoint supports across the k choices, such that
\[
     \sum_i (2l_i-u_i+\eta r_i)_+\le B(L)(h+k),
          \qquad B(L)=C L^C,                                  \tag{1}
\]
with positive absolute constants. Other specified singletons can be reserved at cost \(B(L)\) per singleton. Both these and the original paths' endpoints are protected. In (1) the subscript + means positive part. Several of the paths may run through a common nonbridge block of the same component. The proof does not use a 2-connected host.

An equivalent useful form takes k paths with endpoints in H and nonempty disjoint open interiors in the marked components. Endpoints in H may be repeated, including an endpoint used by many paths. Keep the two outer edges on each and apply (1) to the interiors. Counting a one-site interior as a singleton gives the same estimate with an enlarged constant. We use distinct ends within each path in this formulation.

## 2. A self-bounding projection count

Fix X,H. For nonempty \(S\supseteq H\) in X consider families of simple paths of power length at least two between distinct S sites, with disjoint open interiors in \(X-S\). Define
\[
                 \mu=\max\left(2,\max_{S,\mathcal F}
                              |\mathcal F|/|S|\right).
\]
Only finite families are involved. For each price the projection is simple and has at most \(2|S|\) edges by dyadic lifting and the order comparison, omitting at least one internal site. We will show
\[
                           \mu=O(\log(2L)).                    \tag{2}
\]

First prove (1) with \(C L^C\mu\) in place of \(B(L)\), **uniformly after replacing H by any such S** and working in \(X-S\). Write \(s=|S|\). The [component chain price argument](polynomial_cut.md#1-a-whole-window-folded-at-once) in X with any further enlarged cut U charges failed folds at \(O(\mu|U|)\) windows. This is the only use of the number of powers in that proof. All components now off the cut have circumference below L. For an empty cut there are no failed folds at all.

We give the needed path details of the [filled forest proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/0665eafe/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-515.md#12-filled-incidence-forest-and-the-private-middles). Use the incidence forest on real vertices and block centers of \(X-S\), with a bridge also a block. Take the smallest subtree in each touched tree spanning the prescribed endpoints, including any reserved singletons. Mark the real endpoints, real nodes of degree different from two in the retained forest, and real neighbors in that forest of its branching centers. Write U for S together with these marks. Counting singletons in k here, the forest has at most \(2k\) leaves and isolated vertices, so the degree sum over branching nodes is \(O(k)\), and \(|U|\le s+O(k)\).

Split the retained forest at the marks and branching centers. In a chain
\(v_0,B_1,v_1,\ldots,B_t,v_t\)
with marked ends and no internal split, any prescribed path using a center traverses the entire chain, in the sense of its successive blocks and their entry and exit sites. Indeed the unique tree route of the two endpoints specifies exactly those block transits. Only one prescribed path can use such a center. In a used chain with \(t\ge3\), price the portion from \(v_1\) to \(v_{t-1}\). Leave all other parts fixed. These portions lie in different components of \(X-U\). Their unique tree connections pass through marks, with every retained neighbor of a branching center marked. A block in a priced portion contains no marked vertex, since its membership edge would have been retained. All alternative paths between the priced contacts stay in those same blocks.

No other prescribed path or reserved singleton meets a block of a priced portion. A path visiting a site there without using an edge of that block has the site as a real node of its own incidence route. Thus the membership would give a third retained incidence at the center, unless the site is one of the two already occupied contacts. The same separation applies to the fixed portions of the path containing the priced part, except at the required joins. Even when a path uses additional real sites hidden by its block transit, the block-tree argument applies at any possible intersection of different blocks.

The fixed pieces have total length \(O(kL^2)\). There are \(O(k)\) end blocks and short chains, and a branching center of retained degree d has at most d actual transits using distinct retained incidences. Each nonbridge transit costs at most \(L^2\). Apply component chain pricing at U to the \(O(k)\) priced portions and concatenate with the fixed pieces. A priced portion has true maximum at least its original length. Its error therefore continues to bound its signed cost plus \(\eta\) times that original length. The positive part of a sum is at most the sum of positive parts. This proves the provisional (1) and its S-endpoint form, with bound
\[
                        P(L)\mu(s+k),\qquad P(L)=C_0L^{C_0}.   \tag{3}
\]

To prove (2) take a maximizing family if \(\mu>2\), of \(k=\mu s\) paths. Use (3) on this family itself. Let \(T=16P(L)\mu/\eta+4\). At most k/4 paths of price above T have nonnegative signed cost. Indeed their individual errors are at least \(\eta T\), and \(s+k\le 2k\). Among the others above T the projected multigraph on S is a forest. A simple circuit, including a two-edge one, lifts with simultaneous intervals to an actual cycle interval of negative signed cost and minimum at least four, impossible. Thus these remaining paths number at most \(s-1\).

The per-price bound handles the rest. Dividing by s gives
\[
                   3\mu/4\le 1+2\log_2 T.
\]
Since \(T=O(P(L)\mu)\), this implies (2), by absorbing \(2\log_2\mu\) for sufficiently large \(\mu\). Substitution in (3) proves (1). No remote component was needed to close any path.

## 3. Arbitrary terminal paths can be protected

Take a family of vertex-disjoint paths or cycles in G. They may pass through H. Assume that every component of \(G-H\) they meet has circumference below L. Write \(r_i\) for their initial physical lengths. Each path has its original two prescribed terminals. Suppose every path i has interval excess at most \(e_i\) in G, meaning that every consecutive interval \([a,b]\) in its terminal menu has \(b-2a\le e_i\). Use \(e_i=0\) on cycles, by dyadic avoidance. If t counts paths plus those cycles shorter than L, then
\[
               \sum_i(\eta r_i-e_i)_+\le B(L)(h+t).          \tag{4}
\]
Here and below increase the absolute polynomial as needed. Delete the H sites on the family, cutting it into paths. Every long cycle must meet H. Short cycles avoiding H cost at most Lt and can just be left fixed. The remaining pieces number at most \(h+t\), and the costs fixed at edges meeting H sum to at most \(2h\). Use (1) on the pieces, protecting singletons. Concatenation along the fixed edges gives honest simple paths or cycles. Their intervals have signed cost at least \(-e_i\), proving (4). One may measure excess only among substitutions keeping **all** other original members disjoint in the new layout, provided the same upper bounds apply to those intervals.

Equally, for an individual path of length r inside an ordinary raw body Y, one may take G to be **Y itself**. In particular a fixed sublinear-power deletion cannot separate the entire longest terminal path from a smaller-scale packing if its own true interval excess is \(o(r)\). No arbitrary fresh label is needed to make the path cyclic.

## 4. Simultaneous access without crossing other source rims

Take a protected X of x sites containing all low sites of G (here X denotes a deletion set). In \(G-X\) let W be a set of vertices hitting every cycle of length at least L. For example use the union of an inclusion-maximal such packing. Take as sources any k vertex-disjoint actual cycles or paths in G with total length m. For every source path require true terminal interval excess at most \(\eta/2\) times its original length. A source cycle needs no such test. Use the grouped network of [Pass 515 §3.1](https://github.com/EvanDashRust/Conjecture-Killers/blob/0665eafe/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-515.md#31-exact-translation-of-the-flow-cut-to-physical-graph-sites) with group size at most A on either side and capacity one. Sources omit X and targets belong to W.

There are at least
\[
                       (m/B(L)-x-k)/A                        \tag{5}
\]
vertex-disjoint paths, each starting on a source, stopping on first reaching W, and having **no internal site on any source or target**, with at most one terminal per group. A shared vertex can give a trivial path. Indeed omit all physical arcs entering source sites or leaving target sites and give each vertex capacity one by splitting it. A minimum flow cut of value t deletes at most t individual sites or groups. Delete those whole sites and groups in G together with X, obtaining H of order at most \(x+At\). Every source component off H avoids W, by trimming a contrary path to the last source before a first target. It has circumference below L. Now (4) and the path excess assumption imply (5). If all sources are cycles of length at least L, omit the k term.

Suppose the k source lengths are in \([s,2s]\), where \(s\ge4B(L)\), \(x\le ks/(4B(L))\), and \(1\le A\le s\). Use balanced consecutive bins of at most A sites on the sources and on vertex-disjoint target cycles. Delete X from the source bins only after partitioning. On each side retain one of at most three colors of bins so no adjacent bins of a given path or cycle are used. Some pair of colors retains at least \(ks/(18 A B(L))\) accesses. Tips on the same object are now separated by at least \(\lfloor A/2\rfloor\) in their original coordinates. Different tips on a cycle have this distance along **both** arcs.

Each source carries at most \(4s/A\) retained tips by its bin count. Consequently at least
\[
                            k/(144 B(L))
\]
sources each carry at least
\[
                         s/(36 A B(L))                        \tag{6}
\]
such tips. At least half of each list has the same kind, shared vertices or nontrivial paths. One can retain at least half the counted sources for a common kind. All the paths still miss even the discarded sources internally. This trades the nearly full **fraction** in the whole-rim quota test for high multiplicity with complete avoidance. Counting their spans as disjoint parts of target cycles would require a further order argument.

For an ordinary body of terminal price p and fixed \(0<\epsilon<1\), [polynomial cuts §7](polynomial_cut.md#7-many-long-cycles-even-after-arbitrary-damage) give at least \(p^{1-\epsilon/4}\) source cycles after deleting a prescribed \(p^{1-\epsilon}\) sites and both poles. Their lengths lie between \(p^\delta\) and \(2p\) for some \(\delta>0\), the upper bound by the two disjoint approaches from the poles. Pass to a common dyadic length range losing at most \(O(\log p)\).
Choose \(L=\lceil p^\alpha\rceil\), \(A=\lceil p^\beta\rceil\) with fixed positive \(\alpha,\beta\) so small that \(B(L)=o(p^{\epsilon/4})\) and \(A B(L)=o(p^{\delta/2})\), decreasing alpha further for \(L\le s\). The deletion can be protected in the access argument as well. Thus, for sufficiently large p, **at least \(p^{1-\epsilon}\) source cycles each have at least \(p^{\delta/2}\) separated simultaneous accesses of the same kind**, all open interiors missing the entire source bank. The result holds against any fixed maximal target packing at that L. The access choice may depend on it.

This still allows the target packing to contain entire source cycles. Genuine shared sites have not been counted as paths with positive new length. The conclusions alone do not give a cycle exchange, an interval across an uncontrolled raw arm or an absolute ceiling. The [finite checks](check_local_path_cut.py) and [receipt](check_local_path_cut.txt) test the pricing and cut calculations, not the entire written proof.
