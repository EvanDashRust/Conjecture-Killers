# A bounded test for genuine folds after deleting exceptional sites

Fix \(\Delta\ge3,\ R\ge1\) integers. Use [the sparse-label setting](sparse_apex_loss.md#statement-and-consequence-at-first-failure) with real private ordinary slots below N. Allow an additional set of z damaged sites outside H. Every nonempty set avoiding H and these sites and leaving at least three outside has at least three distinct outside neighbors. An undamaged site retains at least three logical incidences. Assume maximum degree at most \(\Delta\) after deleting H. As in the sparse-label theorem require the weak singleton comparison on **every** smaller ordinary body, through strictly smaller order than the original restoration. It need not be a subgraph.

Here is an effective version. The integers k and A below can be computed from the fixed parameters. The constants are not evaluated in this work. Put \(h=|H|\). Let \(a_k\) count a maximum family of simple paths between different H labels, with open interiors outside H, mutually disjoint interiors, each of two through k logical steps and each admitting some power of two in its **actual** prices, allowing two. Then at logical order n,
\[
 \boxed{\qquad n\le A(1+h+z+a_k).\qquad}                        \tag{1}
\]
Consequently, if the largest true slot price is \(p_*\ge1\),
\[
                        a_k\le 2h\lceil\log_2(2kp_*)\rceil .     \tag{2}
\]
The latter follows by taking one power per path and applying the fixed-power projection of [sparse labels](sparse_apex_loss.md#transfer-at-fixed-logical-size-with-all-physical-powers). The important feature of (1) is the computable test length, independent of prices and of h.

## Determine the constants once

Run the [one-apex search](apex_region_search.md) at \(\Delta,R\), yielding K and L there. Use
\[
       B=3L,\quad b=B+1,\quad k=K+(B+3)(B+4)+10,
       \qquad A=10k(1+\Delta b)(1+\Delta L).
\]
If \(n\le 2k+4\) then (1) already holds. Otherwise choose any maximal family in the test defining \(a_k\). In \(G-H\) physically delete **the interiors of these chosen paths in the logical graph**, at most \(k a_k\) sites, and mark every retained site losing an incidence to them. Keep the other original damage marked. The damage count is
\(z'\le z+\Delta k a_k\).
Deletion here is a device for retaining a subgraph, with no minimality asserted on it.

Every path of the indicated kind avoiding the deleted sites now misses **all** powers. A simple circuit returning to the same H site already misses dyadics in the original restoration. These tests cover repeated use of label names across different choices. At a retained vertex two direct incidences to H are impossible. Their two chosen prices would offer a power by independent intervals, or two by the two bare edges. Mark as terminals all undamaged sites with a direct H incidence, carrying that unit or weak interval as an arm.

## Removing pieces behind one vertex

Work on the current residual graph, always keeping the \(z'\) damage sites. An undamaged terminal represents either an original direct contact or **one** previously removed group, attached to the graph just at that site and to H. Its arm offers a unit or a full \([a,2a+1]\). In the latter case the actual label may depend on price. No other undamaged vertex has lost an incidence to H or to a removed group. Removed groups have disjoint interiors and are attached at one retained site each. We will maintain the size bound b on each such group in original logical sites. Attachments at a damaged vertex need no arm, since this vertex will never be removed. All assertions are initially true.

Whenever a nonempty undamaged set with at most one outside neighbor exists, take an inclusion-minimal such set W. It is connected. Call its outside neighbor x when present.

**Bound on W before unfolding.** In the subgraph on W with x if present, mark x and one site of W. Every unmarked nonempty set is a proper subset of W, so meets the two-neighbor condition. Away from terminals the original stars are intact. Thus it has three neighbors there when required. For the three-neighbor statement in case of a small original complement, the tested complement inside the subgraph already suffices. Retain all terminal offers in W and omit any arm at x for this test. Every path of at most K steps with two terminal offers extends through at most two groups to a label-to-label passage of at most \(K+2b+2\le k\) logical steps. The arms are private, even if their ultimate label names agree. Each realizing route projects simply through the retained slots. Equal labels close an old simple cycle, and for different labels the hitting test applies. A pole contact by identification adds no fictitious step. Thus [the local one-apex bound](apex_region_search.md#forward-use) gives \(|W|\le B\). The order bound uses the real ordinary graph at its old sites, with **no** physical restoration demanded for the arms in this test.

**Unfold and identify.** Put back all the groups at W to obtain \(W^+\). It has at most \(B(1+b)\) original sites. Every exterior incidence goes to H or to x, with x omitted if absent. The original neighbor test gives at least two distinct H contacts, and at least three if x is absent. Merge the H ends of these contacts to one fresh vertex y. If x exists keep x, retaining just its edges to \(W^+\) in this comparison. Restore all the chosen slots **in full**, with all old joins and identifications. The graph is simple. In particular only one H incidence was available at each retained site and merging H creates no new parallel edge. No power cycle is created. A cycle in a single slot or avoiding y was old, and any other new one opens to a path between distinct actual labels on at most \(|W^+|+2\le k\) steps. If the two labels agree the original physical cycle was already forbidden. The graph is strictly smaller than the original physical restoration because it uses at most \(|W^+|+2<n\) anchors including y and only old open interiors. This argument does not estimate their volume.

All sites in \(W^+\) are full. Thus absence of x would contradict the strict one-defect comparison. With x present the degree at y is at least two. If x has degree one in this graph, remove that leaf. Its neighbor is not y. The graph now has minimum degree at least two with only two possible bivalents. Both must be bivalent by the order comparison, in particular y. Thus **exactly two incidences** from \(W^+\) reach H, directed to distinct labels and individually single at the merged end. The chain of ordinary nonbridge blocks supplies a raw interval of excess at least three by the smaller-body hypothesis. At most one bridge separates successive blocks and each nonbridge supplies that same excess. Restoring any removed leaf costs one, so the resulting arm from x back to a label has interval excess at least two. This proves the required weak offer, with actual passages in \(W^+\) and its slots.

If x is undamaged it cannot already have a direct H contact or an attached group. Otherwise include that contact or group in the same fold at x, adding at most b more sites. All simple opening tests still use at most \(B(1+b)+b+3<k\) steps. Simplicity and the order comparison persist. The fresh center now has at least three incidences, x at least two, and all other sites are full. This contradicts N.

**Why group order does not accumulate.** The two incidences just proved imply that at most one old group could be attached in W, and then it uses both contacts. In fact use the **first**, innermost previously removed group U contained there, before any extension by another joint. Every vertex in \(W^+-U\) therefore lacks any H contact. Write v for the original joint of U, which belongs to \(W^+\) when U was put back as part of a larger removal. If
\[
                             W^+-(U\cup\{v\})
\]
were nonempty, it would have only v and x as possible exterior neighbors in the original logical graph. All its original incidences have been accounted for. The complement contains at least three sites and there is no damage inside. This contradicts the original three-neighbor hypothesis. Hence the large group can exceed the original \(|U|\le B\) by **at most one vertex in total**, even over successive operations. With no earlier group its order was at most B anyway.

Delete W in the current graph, sending the whole \(W^+\) to x as one attached group and giving x the proved arm when undamaged. The size bound just verified refers to the original sites. Simplicity at subsequent steps and the original incidence assertion persist by the one-neighbor condition on W. Each operation decreases the current number of sites. No new abstract slot is asserted to be a real ordinary body. This is elimination for counting only.

## Final accounting

The final retained graph has the two-neighbor condition off its damage. All original stars at undamaged nonterminals remain. All short tests with two arms still hold by the same \(K+2b+2\) check. Apply the one-apex theorem to get at most \(L(1+z')\) remaining sites, allowing an empty graph. Each such site, even a damaged one, has at most \(\Delta\) separate attached groups since each costs a different original incidence in \(G-H\). Restoring the groups for the count gives
\[
                  n\le h+k a_k+(1+\Delta b)L(1+z+\Delta k a_k).
\]
This implies (1). All constants were fixed before testing any fold. Neither damage nor any bound on unobserved prices was fed back into its own cutoff.

At the maximum logical order in a bounded-gap first failure the logarithmic factor in (2) can be controlled without a numerical detour constant. This needs a separate uniform estimate across the actual derivation.
