# Change gcd with unbounded, variable arms

Use the deterministic setting through (4) of [the marked geometry](anchored_geometry.md#the-infinite-bare-block), with at least one marked group. On the one-ended infinite block B take changes of finite sections on **arbitrary** double rays, preserving both exterior tails. The gcd of the positive magnitudes is one or two. We include the case of no changes in the contradiction.

This is a written extension of the [congruence proof](radius_N.md#eliminating-every-change-gcd). We give the substitutions for its group-order and diameter assumptions explicitly. The finite comparison license throughout is (T), with one deleted vertex. No bound on the orders of the private decorations is assumed.

## All sites would be anchors

Suppose instead all changes preserve length modulo some integer \(d>2\), taking four for no changes. A string between anchors used by B would be traversed by a double ray. A single constituent then supplies a change of one or two. So **every site of B is an anchor** and
\[
                  |U|\le C|\partial_B U|
                 \qquad (U\text{ finite},\ U\cap J=\varnothing).
                                                             \tag{1}
\]
There may still be arbitrarily long strings in the groups outside B. We have the following data on the bivalents J of B.

* Each gives a private power arm to z and no two groups meet. Orders are at most \(K(1+q_x)\), with
  \(q_x+q_y\le K(1+d_B(x,y))\) for distinct bivalents.
* For some constants \(L\ge1,\ \eta>0\), at each bivalent x we can choose an interval \([a_x,b_x]\) of available private arm prices so that
\[
  1\le a_x\le q_x\le L a_x,\qquad
                   a_x>L\quad\Longrightarrow\quad b_x\ge(2+\eta)a_x.
                                                             \tag{2}
\]
  Take the singleton maximum for bounded \(q_x\), and the long-arm interval in the geometric estimate otherwise. Enlarge L to cover the threshold and K. The power arm need not belong to this interval.

## A path bound in place of diameter

In any sequence of connected finite subgraphs R of B of order n growing, with \(o(n)\) contacts covering every omitted incidence, every simple path has order \(o(n)\). Suppose otherwise. Orient a linear path, record it, root uniformly on the vertices of R and keep the actual private groups as decorations of their bases. These decorations are tight. For each fixed large T, the bivalents with \(q_x>T\) are separated by at least \(T/K-1\). Their balls in R of radius \(\lfloor T/(4K)\rfloor\) are disjoint and each has at least that radius plus one sites for sufficiently large n, by connectedness. Thus the fraction with such prices is \(O_K(1/T)\), and the same tightness holds on any fixed ball by the degree bound. All other decorations have bounded order. This gives a unimodular bare-vertex limit with finite actual groups. It sees no contacts or path ends at any fixed distance. All finite comparisons and the degree and apex requirements hold there by transfer with the finite groups.

Almost surely a marked base is visible. In fact sum (1) over the sets of sites at R-distance at least j from contacts and marked bases for j from 1 to l. The outside layers are disjoint and contained in R, giving at most \(Cn/l\) sites at distance above l. Pass first to the limit and then let l increase. On the other hand a line of the indicated oriented system has positive probability by the linear path. This contradicts [decorated lines](decorated_lines.md#statement), whose finite comparison assumption follows by deleting the new or fused site of the comparison. This proves the path bound and in particular the short-diameter input. It needs neither finite mean group order nor any hypothesis on the number of ends in this auxiliary limit.

## Exact parts

Use [finite pieces between poles](large_congruent.md#degrees-and-the-short-diameter-test). Their passage lengths agree modulo d, as do the passages of each subpiece. Each nonpath piece has at least three internal bivalents by [the fixed-pair lemma](fixed_two_spare_step.md) on a nonbridge block. Thus it has at least three interior mark incidences and the pole test applies. Internal groups are restored in the comparisons, with no groups required at the poles. At a bivalent a private group with just one mark still supplies a power, as permitted in [the one-incidence version](nonbare_path.md). The unused-branch comparison in [the exact decomposition](exact_line.md#parallel-parts-and-the-unused-branch) uses only the restored groups, adjoining z or fusing with one pole. Either deletion leaves a physical subgraph. No comparison needs both deletions.

Consider an exact piece, meaning that its simple terminal paths have exactly equal length. Its reduced decomposition is binary series-parallel as in [the exact-part proof](adaptive_slots.md). In each parallel part both alternatives start and end with edges and have length at least three. The prefixes to the first internal bivalents form a full binary tree of unit steps from its split. Distinct leaves are distinct bivalents, and the path between them in this tree is a physical simple path in B. Indeed after the first different choice the prefixes stay within separate alternatives, never reaching their far common pole. Any two prices in their intervals (2), chosen independently, would close this path through z. Thus their sum and tree distance cannot give a power.

Apply [the interval first-leaf lemma](interval_first_leaf.md) at every split. The tree has at least two leaves. It gives a uniform bound \(D=\lceil\max(2L,2L/\eta)\rceil\) on **all** its lower prices and on the least depth of a leaf. Hence \(q_x\le LD\) at every first leaf. Apply this also in reverse at each merge.

In fact all internal bivalents of every exact piece of length at least three have bounded \(q_x\). Follow a terminal route through such a site x. It has a neighboring internal position. If that neighbor is bivalent use the separation estimate. Otherwise it is a split or a merge, by the exact decomposition. From it in the appropriate direction some first bivalent occurs at distance at most D. If that bivalent is x, use the first-leaf bound itself. If different use the separation estimate at distance at most \(D+1\). The only possible exception to the argument is a lone interior position of a two-edge piece. Such a piece already has bounded bare order by square exclusion.

We now have a uniform bound on the orders of all internal groups of an exact piece of length at least three. Thus [the local spare-arm theorem](adaptive_slots.md#exact-slots-with-a-local-bound-on-spare-arms) bounds the common length. For every fixed length cutoff the binary decomposition bounds the bare order, so the spare alternatives up to this cutoff with their internal groups have bounded order, exactly the local input of that theorem. The resulting bound on common length gives a uniform bound on the **bare** order of every exact piece.

## The remaining uses of decoration bounds

We describe how to use [large congruent pieces](large_congruent.md), [the traversal theorem](zigzag_choices.md#an-unbounded-number-of-changes-on-a-full-terminal-path) and [the density theorem](ratio_route.md) after these substitutions.

1. A nonbare congruent link contains an internal bivalent. For a path link this holds directly. For a nonpath link it follows from the pole test. In a consecutive run of at least two nonbare links of bounded bare order on a simple skeleton path, each such bivalent sees a different one in a neighboring link at bounded B distance. Thus **all** internal decorations in these links have bounded order by separation. The [nonbare path bound](nonbare_path.md) applies, including the two-edge case just left aside. A run of length one needs no bound on its decoration.
2. Inside each band of an opened rigid skeleton every internal link is nonbare by [the band calculation](clean_strands.md#decomposition-and-clean-pieces). With zero, one or two holes and all other children of bounded bare order, step 1 bounds lengths of simple paths in the remaining internal skeleton. The expanded internal components likewise have bounded path length, with at most two partial end links. Their **bare** orders are bounded directly by maximum degree three. The internal skeleton was connected before the omissions, so there are at most three components. No size test on a graph carrying an unbounded private group is used. The one-node, seam and nested run arguments now use just these bare orders and the path bound proved above. In particular bounded series runs, bands, and single- and double-hole bounds used in the traversal theorem remain valid.
3. The suppression argument for the infinite torso is inside B. Under a bound on piece orders it gives a ray of bounded nonbare links, excluded by step 1. Thus pieces have unbounded bare order. In the decompositions every minimal varying piece has bounded bare order by the one-node bound with all children exact. A varying piece is a nonpath, with at least three internal bivalents. By separation again the **decorated** orders of all minimal varying pieces are therefore bounded, excluding pole groups as usual.
4. The traversal proof uses bare sizes for the one-node and run bounds, and bounded changes and arm prices on minimal varying pieces by [the varying-slot test](nonbare_path.md#what-a-varying-slot-must-offer). These are exactly the decorated orders in step 3. This gives the full passage conclusion that bounded maximum count of traversed minimal varying pieces forces bounded bare order. The route overhead calculation in the density proof uses bare link lengths, the run bounds and step 1 for exact internal links. In bounding the orders of all-exact bands use step 2 instead of adjoining the apex. The density test and bypass counts use only the bounded decorated orders in step 3 for actual changes and private arms. Thus the same ratio bound and density contradiction exclude unbounded pieces.

This contradicts step 3 and proves the claimed gcd. The replacements are specific to the interval and separation hypotheses in this geometry. In particular there was no invocation of a uniform fixed-price first-leaf theorem for arbitrary unbounded costs.
