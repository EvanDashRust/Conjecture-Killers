# A local price menu with logarithmic dependence on the physical length bound

This application of [the congruent core estimate](congruent_core_order.md) gives an alternative at a specified pair, even when all the actual incidences leaving the graph land at a small number of repeated labels. It uses the old [expander frames](expander_path_deletion.md) on the **bare vertices only**. It does not require paying for the orders of the attached graphs. This is a written argument under the cited inputs including the earlier finite comparisons and the finite calculation for unary runs. Take \(N=\infty\) as in the order estimate, available inside the growing-order argument.

## Statement

In a finite simple dyadic-free subgraph of a finite simple 3-connected host H take a family of bare terminal cores B. These are unions of all simple paths between their respective two distinct specified ends, in the respective graphs under study. They can have cutvertices. Use the following conditions.

* Mark u sites in total, including the two ends of each core. The bare cores are disjoint except possibly for sites marked in **every** occurrence (count each occurrence). Let Y be actual exterior vertices common to the whole bill, disjoint from all the bare cores.
* Every unmarked bare vertex has all H incidences in the core or to Y or into its private components. Each private component attaches in the bare graph only at its own site, is off Y, and has all its H incidences in itself, to that site, or to Y. The components are disjoint from all bare graphs and private across the family. Require that there are at least three bare vertices per core, or charge the tiny cores directly. A component hanging at an unmarked bivalent sees at least two different Y sites by 3-connectivity, with another bare site surviving.
* Every simple path in a single B including its private interiors but **before adding Y** has length at most T. Take \(L=\lceil\log_2(2T+4)\rceil\).

Call a core poor if its actual terminal prices do **not** contain a translated subset of \([0,L^{50000}]\) of difference gcd one or two. A singleton does not qualify as a change. Then
\[
                      \sum_{\rm poor}|B|=O((u+|Y|)L^{12}).       \tag{1}
\]
Here and below orders in this sum count bare vertices only. No location is specified for a menu within the full price spectrum. In particular the lemma does not give two consecutive prices or a path through a specified edge of B.

Restrict to the poor family. We may enlarge T by a sufficiently large **absolute** constant before defining L for this assertion. Equivalently take T sufficiently large in the statement. We will use \(s=L^{50000}\), \(R=L^{20}\). All asymptotic constants are uniform. Write n for the total bare order.

## Paying for small pieces

Suppose we have split the bare graphs into pieces of order at most s. We allow copies of vertices across pieces, provided every repeated vertex is marked in every piece. In each piece mark all original marks present and sites losing any bare incidence. Require that the pieces cover all sites, with b total marks counted with multiplicity. No external site from Y is added to a piece. Then
\[
                             n=O((b+|Y|)L^8).                  \tag{2}
\]

To verify this, process components in each piece. Isolated sites are marked by the degree-two lower bound for nonterminals in a terminal core. Every end block has some marked site apart from the joint, except that in a single-block component we just require a mark somewhere. Indeed a portion behind one joint with no lost bare incidence and no original terminal cannot occur in the original union of simple terminal paths. A whole component without a lost incidence contains the two original terminals.

In the block-cut tree, the number of leaves and the total degree of branching nodes are \(O(b)\) in aggregate. Designate every branching node, marked joint, block with a marked nonjoint site, and leaf. Include single-block components separately. The sum of the degrees and number of these nodes is \(O(b)\).
Use two kinds of terminal cores to apply [the order estimate](congruent_core_order.md#shared-marked-sites).

1. Take each designated nonbridge block separately. Mark its joints and marks and use two further marks for its terminals as follows. Link the two original roots to two distinct sites of this block by disjoint paths, trimmed to first hits, allowing trivial links. Deleting any one physical site leaves a surviving block site that can reach a surviving root along a portion of its original terminal path. Thus Menger supplies the linkage. Every passage between the two hits extends with the same exterior, so its lengths agree modulo some integer greater than two, since their whole range is at most s and the original root pair is poor. The entire block is their terminal core by 2-connectivity. A designated bridge can instead be counted directly.
2. The remaining unmarked degree-two block nodes form serial strings, continuing across undesignated cut nodes. Use one core per maximal string of blocks. Its ports are the two joints leading outward. They are distinct. The number of strings is \(O(b)\) by the designated-node degree bound. Every nonport has its full bare star, and no original root is internal. Every path between the ports in the string extends with a common exterior at the original roots. Indeed use an original terminal path visiting an internal site. It must enter and leave at the two different ports, and that part can be replaced arbitrarily. A lone bridge can again be counted directly. All string prices therefore agree modulo some integer greater than two. Mark the ports.

The new cores intersect only at marked joints. The total number of marks including ports is \(O(b)\), also counting the incidences of marked joints of high block-tree degree. All sites needing decoration at unmarked bivalents have the original attachments and labels. No choice of a private attachment is repeated in two interiors. This proves (2).

## Getting down to polynomial order and cutting by expansion

Start on each B separately. If it has more than \(T^4\) sites, take a depth-first tree and cut its preorder into consecutive windows of \(\lfloor T^4\rfloor\) sites, with a possibly shorter final window. Adjoin to each window the ancestors of its first site. Mark every added site everywhere it occurs, and mark the last site itself as well as its in-window ancestors. Use the induced bare edges. Edges have ancestor-related ends, the preorder interval of a subtree is contiguous, and the depth is at most T. Thus an earlier outside neighbor of a window site was added and a site seeing a later outside neighbor was marked. Counting copies and original marks, the new total is \(O(u+n/T^3)\). Each new order is at most \(2T^4\). No originally marked site has to be charged repeatedly unless copied as an addition.

While a part J of order above s has a set S of size at most half with boundary Z of size \(<|S|/R^2\), use the two induced children on \(S\cup Z\) and \(J-S\), marking Z in both. Old marks in both are counted at each occurrence. This adds at most \(2|Z|\) marks, with all new incidence losses covered. The sum of the sizes of S over the splits is \(O(nL)\). For detail, assign each initial or added occurrence to a lineage. At a duplication give the original to the larger-side child \(J-S\) and start a fresh lineage in the other. An occurrence in S passes into a graph of at most three quarters the previous order. Thus each lineage can pay for S at most \(O(L)\) times, and the number of fresh ones is at most \(R^{-2}\sum |S|\). Absorb the resulting \(O(L/R^2)\) factor. Total remaining order is \(O(n)\) and total marks
\[
                    d=O(u+n/T^3+nL/R^2).                       \tag{3}
\]
Stop when each part has at most s sites or vertex expansion at least \(1/R^2\). More than s sites ensures \(|J|\ge R^{2000}\), and \(\lceil\log_2(2|J|)\rceil\le R\). No regularity of degrees was used.

## A frame with no unit or variable link

We need the following part of the [expander construction](expander_path_deletion.md#1-expansion-gives-a-real-skeleton). Work inside a remaining large part J. All degrees and losses can be arbitrary. In some frame \(E=J-Q\), \(|Q|\le R^{500}\), there is a simple 3-connected central skeleton F. Links have private two-terminal expansions. Every such link with all the hanging branches of E at its internal sites has at most \(B_0=10R^2+10\) vertices, as do all extra branches together at any one skeleton site, including their anchor. These are bare subgraphs without the original decorations. In the selected frame:

* No link has a passage of length one.
* No link has a bare price set of difference gcd one or two.

We justify both restrictions, since sparsely damaged vertices in J are not assumed here. Use the [reservoir and residual-path arguments](core_routing.md#reservoirs) at the R budgets in [expander paths](expander_path_deletion.md). In particular the starting expansion gives the pruning and diameter bounds there, hence \(R^{110}\) mutually disjoint reserves of size \(R^{200}\) with tree diameters \(O(R^3)\), accepting up to \(R^{130}\) further exclusions outside them. Deleting the reserves and previous supports and pruning gives the order and expansion bounds for E there. The centroid proof uses no minimum degree hypothesis to produce F, the small expansions and the expansion bound for F. Indeed a side attached by at most two vertices off the centroid has order \(O(R^2)\) by expansion in E. The number of F sites is greater than \(R^{900}\) from the bound on the orders per anchor and per link and simplicity.

Suppose at every step there is a unit or a variable link as above. At a variable link take the two disjoint stems of [core routing](core_routing.md#short-physical-linkages), using its two poles and two fresh reserves, outside that link. For a unit link take the three-cycle theta construction and its nine changes with separate stems as there. The checks apply to the bare graph. Two augmentations on F give the second and third branches with \(O(R^5)\) skeleton links, so physical costs \(O(R^7)\). The disjoint stems to the reserves cost \(O(R^{13})\) by three augmentations on the physical expander E with the indicated exceptions. In the unit case the physical unit edge itself misses the other two branches internally. In the variable case the entire expansion with its internal attachments is initially excluded from the linkage interior. All selected alternatives will be forbidden in later steps.

Take \(R^{100}\) systems. These fit the budgets as in the routing proof. If at least half are unit systems, nine identical signed arrays give gain two by the same signed theta identity. There are \(O(R^{63})\) possible arrays and hence at least \(R^{30}\) independent such gains. Otherwise at least \(R^{100}/4\) variable systems have one common gcd one or two. Group them in packets of \(R^6\). Within each packet translate the bare menus to zero and divide by their common gcd. The maximum width is at most \(B_0\), total width at least \(R^6\), and [uneven sums](uneven_sumsets.md) lose at most \(12B_0^2\) at either end. Thus one can choose two totals differing by two in original units, at the same reserve contacts. Use one physical realization for each alternative. There are again more than \(R^{30}\) independent increments of two, at cost \(O(R^{19})\) per packet including connections between constituent systems.

Now use [exact closure](core_routing.md#exact-closure) with \(M_0=R^{22}\) in place of D and a power between \(2M_0^3\) and \(4M_0^3\). Each of three routes gets \(100M_0\) increments, at initial cost \(O(M_0 R^{19})=o(M_0^3)\). Extend through fresh padding reserves with step cost \(O(R^3)\), with \(O(M_0^3)\) extensions per route. Even the total support cost \(O(M_0^3 R^3)\) for padding is within the budgets. The two routes agreeing in end-tree parity give an even deficit at most \(60M_0\) and close exactly by toggling the requisite number of gains. As in the cited construction, no internal reserve is visited in two different connections except for the turn linking its arrival and departure, and alternative supports off the reserves are private. This contradiction proves the two restrictions for some frame. We need no folded price corrections in constructing it.

## How many anchors and links can remain?

Select one such frame in each large part. Write \(\mathcal Q\) for the union of their Q sets and
\[
                q_0=\sum |Q|\ \le O(n R^{500}/s).
\]
Let Z contain all sites marked at (3) and take \(S=Y\cup\mathcal Q\cup Z\). Its order is at most \(|Y|+q_0+d\). Extra occurrences of a marked site across parts are harmless, since it is always marked. Write \(b_0=d+q_0+|Y|\).

A slot is one link with its internal branches as above. Charge slots with an internal mark to d by disjointness. In every other slot use its open interior, with actual incidences to its two poles, to Q and to Y, including the full private components at every interior site. Ignore decorating incidences at the two poles themselves. All H incidences at interior sites are thus accounted for. No site of S occurs inside. In particular a site of \(\mathcal Q\) from a different part could be present only as a copied mark.

Fold its contacts to \(Q\cup Y\) to one vertex, retaining the two poles. For now leave the poles as separate vertices even if marked. A failed fold yields an opening on \(Q\cup Y\) with interior in the slot, **possibly using its poles**. We give the needed disjointness argument below. When the fold succeeds, every bivalent of its through core has the required D or W if needed. Indeed a branch at that vertex must have two distinct external contacts by the three-neighbor condition applied to that branch with all original private components. Another site remains outside, since the skeleton has at least four vertices. Use a direct contact or such a branch and the one-defect comparison as in [completed intervals](bounded_patterns.md#completed-intervals). A nonconstant bare price set in this frame has gcd greater than two. The [finite congruent piece test](unbounded_group_strands.md#a-finite-congruent-piece-is-a-short-path) therefore leaves only paths of length two or three, as unit links are also excluded.

Here is an accounting that does not assume disjoint poles at adjacent links.

1. Take a maximal matching of failed slots both of whose anchors are outside S. Its openings are private off S, so the matching has size \(O(b_0 L)\) by the [opening count](congruent_core_order.md#opening-and-marking-budgets). Include its anchors in a set U with the original marked anchors. Count anchors in U by occurrence. Thus \(|U|=O(b_0 L)\) and every failed slot touches U.
2. For each **other** anchor reached by such a failed slot, choose one of these slots. Fold the U end together with its exterior labels. In a slot that failed before, the old opening might have used this end. After folding, a portion of the old dyadic need not itself be a power. Instead use degrees. The nonempty open slot has all incidences except at the other pole and the combined apex. If the apex has at least three incidences, the one-defect test forces an opening, pruning the possible other-pole leaf. The leaf's neighbor is internal since the slot has no direct edge between poles. If the apex has at most two incidences and the old fold had a duplicate or a dyadic, it had at least two exterior edges alone, and the U end has at least one additional incidence, a contradiction. A duplicate in the new fold gives a price-two opening directly. These openings use the new anchor at most once each and have disjoint interiors off \(S\cup U\). Hence all these other anchors cost \(O(b_0L^2)\). The argument applies across the family because all anchors not in U are unmarked, private to one large part and outside S.
3. Include all anchors of failed slots and both ends of all internally marked slots in a set V, together with U. There are \(O(b_0L^2)\) occurrences. At any anchor outside V take three incident links. They are successful and stretched. Each supplies the first bivalent with its chosen decoration as above. Their common fold on these three branches with the central vertex must fail by the [three-neighbor rule](unbounded_group_strands.md#three-elementary-rules). Use only the central site, the three first bivalents, their incident central edges and their decorations. The interiors thus avoid S and all other anchors. Choose a constant fraction of the centers such that no slot is used twice, by the conflict graph of degree at most three. Their openings cost \(O(b_0 L)\). Thus the aggregate skeleton order is \(O(b_0 L^2)\).
4. Finally fold **both** poles and all exterior contacts at each slot without an internal mark to the same apex. Every slot has a nonempty interior. The full internal stars force an opening, since at worst the apex alone needs pruning. Interiors are disjoint off S and the anchor set. Hence the number of slots altogether is \(O(b_0L^3)\), including the slots charged to d. No bound for maximum anchor degree was applied.

For these projections an opening of two coincident original ends would be a forbidden physical cycle, except that the price-two test is only used at distinct original neighbors. The maximum physical length of an opening is at most \(T+2\). Indeed before the final label edges each lies in the original bare core with its own attachments. No new links of the skeleton were used as actual edges.

## Back to small pieces

For each large part use the slots, with both anchors, as separate sets, and at each anchor one more set for the anchor itself with all the branches attached there. This covers E. Each set has order at most \(B_0\). Mark every anchor occurrence. Group these sets, keeping each intact, into batches of total size at most \(s/2\) by the sum of their orders, with all but the last of size at least \(s/3\). This is possible for large L. For each batch take the induced graph in J on its union **together with Q**, marking Q in every batch. No other incidence is lost except at old marks. Indeed all connections to the rest of E are at anchors. Even an unbounded number of edges from Q into one batch has been restored.

All the small pieces now have order at most s. The number of anchor occurrences is \(O(b_0L^3)\), the sum of batch sizes before Q is \(O(n+b_0L^3)\), and the extra charge for Q is
\[
                    O(q_0+(n+b_0L^3)R^{500}/s).
\]
Each repeated occurrence is marked everywhere. Include also the old small parts, without any further changes. Apply (2) to obtain
\[
 n\lesssim L^{11}(u+|Y|+n/T^3+nL/R^2+nR^{500}/s).
\]
Since \(R=L^{20}\) and \(s=L^{50000}\), all terms proportional to n on the right can be absorbed for large L. This proves (1), allowing a spare logarithm.

## Interpretation

The hypothesis of poverty is local to the set of numerical prices but is tested on **all** terminal paths. For example, if every core has order at least \(T^\alpha\) for fixed \(\alpha>0\), and the total marks and labels are at most m, there are only \(O(m T^{-\alpha} L^{12})\) poor cores. This permits the same actual labels to occur at unboundedly many sites, and private components of unbounded order. It does not transport to a demanded path with a fixed incidence elsewhere unless the other choices can really be fixed. The argument is under the stated comparison regime and gives no finite minimum exclusion. [Arithmetic and decomposition controls](check_small_menus.py) · [receipt](check_small_menus.txt).
