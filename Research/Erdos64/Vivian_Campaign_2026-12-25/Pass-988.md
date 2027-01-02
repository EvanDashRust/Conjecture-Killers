# Pass 988 — Leviathan: high-vertex cuts have an injective incidence bill and two-root escape trees

Pass 986 gives exact noncrossing ordinary branches at high hubs. We next test genuine cuts consisting of several high sites, where two-contact descent no longer applies. True numerical minimum alone constrains the number of surviving ordinary components, the distinct high owners paying their incidence cost, and the geometry of the routes out of those owners. This applies to arbitrary actual cuts, not just a chosen rigid decomposition.

## 1. The actual boundary bill of any q-free collection

Use the true one-defect H, genuine q and a set S of s>=2 actual vertices every one of global degree at least five. In particular q is not in S. Let A_1,...,A_k be the nonempty components of H-S not containing q; no restriction is made on the q-side component's order. For i and v in S put

    b_i(v)= number of actual incidences of v to A_i,
    T_i={v in S : b_i(v)>0}.

For each nonempty collection I of the components, keep just their union of actual open sites and its actual boundary labels T_I, with all incident edges, omitting S-S edges. Every ordinary open site has its original full star. This test is q-free and strict smaller order (it omits the genuine q). If at most one boundary label had a positive inward degree below three, the retained physical graph would already be admissible: when that label is bivalent it is the only possible defect; if it is a leaf, prune it and only one other ordinary site can lose one incidence. When all are full there is no defect. No connectivity condition on the retained union is needed. Therefore

    for every nonempty I, at least two actual boundary labels
    have   1 <= sum_(i in I) b_i(v) <= 2.                    (1)

These are physically distinct labels, not a count of separate incidences into one expensive hub. The argument works for each subset simultaneously in the same original H.

On the other hand deleting the whole open component A_i, while keeping S and every other component, leaves q bivalent and preserves all ordinary degrees except at S. Some boundary site must lose enough incidences to have residual degree at most two, since otherwise the smaller graph is admissible. Define its complete owner set

    D_i={v in S : deg_H(v)-b_i(v)<=2}.

It is nonempty. For v in D_i we have b_i(v)>=deg_H(v)-2>=3. Different D_i are disjoint: if v belonged to two, their distinct incidence sets would consume at least 2deg_H(v)-4>deg_H(v), since deg_H(v)>=5. Each component therefore has an actual owner and at least two distinct other boundary sites of inward degree one or two. In particular |T_i|>=3.

Applying (1) to the union of all q-free components and writing T=union T_i gives

    k <= sum_i |D_i| <= |T|-2 <= s-2.                     (2)

The two labels lost from the owner count are actual boundary contacts, each receiving at most two physical incidences from the **whole** union; neither can be any component's owner. This is stronger than just a numerical component bound. In particular deleting any pair of degree-at-least-five sites leaves H connected; deleting any triple of them leaves at most two components including the q-side. If a triple actually separates, its one q-free component has exactly one dominant owner and its other two true contacts have inward degree at most two. The real full original degrees at those two sites are paid predominantly outside that isolated component.

## 2. All-subset two-root escape, not merely global count

For each component choose any actual representative o_i in D_i; the chosen labels are distinct. Form a directed finite graph on S in which each representative o_i has an arrow to every other true label of T_i. Nonrepresentatives have no outgoing arrows. For a nonempty set U of representatives let I be its corresponding original components. The two actual labels furnished by (1) for that collection lie outside U: each representative of a selected component has more than two inward incidences already in its own selected component. They are actual contacts, so each is an out-neighbour of at least one element of U. Therefore

    |N^+(U) outside U| >= 2
    for every nonempty set U of representatives.            (3)

Indeed each of the two escape labels has aggregate inward degree at most two on that entire collection, which is additional incidence information not recorded by the arrows.

Consequently every representative has two paths in this directed graph to two **different** nonrepresentative labels, internally vertex-disjoint except for their common first representative. For a direct proof, treat all nonrepresentatives as absorbing sinks. If no two such paths existed, directed vertex Menger (attaching one common terminal with unit vertex capacities at the genuine sinks) gives a separating set of at most one vertex other than the starting representative. Reachability after deleting this set consists only of representatives, and its external out-neighbourhood is contained in the deleted set. This contradicts (3). The paths may be taken simple.

There is an actual physical lift with an important qualification. Each arrow from o_i to another T_i label has a true proper passage whose open support is inside the connected A_i. For two directed paths as above, every later visited representative occurs in just one of the paths, so the later traversals can be chosen with independent actual interiors. Their first arrows share the same original component A_i; **we cannot assume that two first passages through it are disjoint**. Instead use a real tree inside A_i joining three boundary leaves: the common starting owner and the two different first-successor labels. Such a tree exists by connectedness and the genuine incidences (choose one real incidence for each of the three labels, take a minimal connecting tree in the ordinary component). Attach the chosen later passages at the two separate successor labels. This gives one actual simple tree with leaves the starting owner and the two distinct unowned final labels, with its unique branchpoint inside its starting component. It uses at most one proper traversal in every other visited component and no internal S site except the named successor labels. No fictitious physical independence at the shared initial body is asserted.

Thus the nonroot component owners cannot form an isolated class or route to a single high boundary hub. Each has a genuinely two-ended escape structure toward distinct unowned labels, while its first body may still hide a large shared trunk.

## 3. Consequence for descent and scope

For a high vertex x in 984/986 (degree at least seven), all articulation sites of H-x are now independently known to have global degree at most four: a second articulation label of degree at least five would give a forbidden separating pair. The corresponding global laminar ordinary branches cannot be replaced by crossing high-hub pairs. When testing a three-high-label separator, any surviving q-free component must instead choose exactly one dominant physical owner and two shallow ports. For a larger separator, (1)–(3) hold even with repeated contacts or growing maximum degree, and specify genuine rooted paths rather than unrelated incidence totals.

No absolute size bound on the components, or bounded maximum-price result for the initial shared trunk, has been derived. This is an unconditional finite cut restriction under true numerical minimum, not a proof of BC-WEAK or BC-STRONG. It may help the next physical descent: a large owner that tries to attach repeatedly to other large owners still needs two distinct actual low-incidence escape ports across every subset of the collection. Together with the laminar theorem, the exact remaining issue is to make the large-price/low-surplus obstruction descend into such a real smaller body, rather than letting the core or its approach tree carry it.

All arguments use true degree and actual open support, independent of Pass 804's quantitative estimates. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass988.js) and [receipt](check_pass988.txt) verify the exact ownership, all-subset escape and directed two-root path statements on finite incidence matrices satisfying the proved local screens. They are not claimed to be physical realizations or a search over true minima.
