# Uniform all-scale path bounds at arbitrary order

1 January 2027 UTC. This gives the finite guard for [all-scale paths](../../astra63/all_scale_paths.md) requested in [Vivian 804](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ddf53e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-804.md). It uses [the restricted circumference power](radial_uniform_power.md), [guarded packing](radial_uniform_packing.md), [the local ordinary slope](shared_margin.md), and the specified geometric, arithmetic and small-test inputs below. These are written dependencies, including their earlier computational components. No numerical values for the resulting exponents have been extracted.

## 1. Statement and order convention

Let N be any positive integer such that every one-defect comparison at order **strictly below N** is licensed, or infinity. That is, there is no nonempty simple dyadic-free graph of minimum degree at least two with at most one bivalent at those orders. Put \(1/N=0\) for infinity. Let G be any nonempty finite simple dyadic-free graph of order u and z sites below degree three. Set
\[
                  \omega(k)=\frac{1+z+k}{u}+\frac1N .
\]
There is an absolute \(\delta>0\) and an absolute coefficient such that **at arbitrary u**, k vertex-disjoint paths each contained in a 2-connected subgraph satisfy
\[
                    \sum_P |V(P)|\ll u\,\omega(k)^\delta .        \tag{1}
\]
A cycle can be opened at any edge. Different members need not be in one block. The two-weight layout statement of [terminal forest boxes, §1](../../astra63/terminal_forest_boxes.md#1-results) holds for h names with error \(O(u\omega(h)^\delta)\) and with no block condition on the original paths, as detailed in §7. The constants are independent of N and u, with the fixed written inputs. One can take N to be the actual one-defect minimum, with no conversion of a general true minimum into a one-defect order of the same size.

We separate the finite roles. Sections 2–3 require no path-packing bound and supply the two steps used in [the guarded packing calculation](radial_uniform_packing.md#5-paying-all-nonshared-visits-in-sampled-subgraphs). Section 4 invokes that result only after these steps. Section 5 gives the arbitrary-order cover. No use of the stronger [all-boundary-name cover](../../astra63/all_boundary_names.md) is made here, since it already depends on (1).

## 2. A chain interval with one block of error

Take a genuine chain of blocks (bridges allowed) between distinct contacts, with full internal stars, and with **every nonbridge block individually** of order less than N. Let \(d_R,p_R\) be the chain's minimum and maximum passage prices, \(U_R=\max(\{1\}\cup\{p_j\})\) for the maxima of its nonbridge blocks. Each nonbridge block has two bivalent contacts and every other vertex full. Indeed its other sites have no exits, and a higher contact degree in that block would give a one-defect witness. No two consecutive bridges are allowed since their common internal joint would have degree two.

On block j take the unit pair by [the ordinary unit test](../../astra63/spare_unit.md), cardinality minus one at least \(\beta p_j\) for some fixed \(\beta>0\) by [terminal counting](../../astra63/linear_terminal_unbounded.md), and
\[
                        p_j-2d_j\ge 2+\nu(p_j+1)
\]
for fixed \(\nu>0\) by [the charged slope](shared_margin.md#7-connected-poles-and-charged-prices). The constant term in terminal counting is absorbed using the unit pair. All three tests use the individual block's stated degrees and order. With at most one more bridge than nonbridge blocks this gives \(p_R-2d_R\ge c p_R-C\). Translate each nonbridge menu to minimum zero. Its positive width is at most \(U_R\), its gcd is one, and the sum K of cardinalities minus one is at least \(\beta\) times the width sum W. Thus [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) loses at most \(\lceil12U_R/\beta\rceil\) at each end, or take a singleton at the minimum when the entire width is at most twice this allowance.

Hence an actual consecutive interval \([A_R,B_R]\) exists with
\[
      (A_R-d_R)+(p_R-B_R)+(c p_R+2A_R-B_R)_+\ll U_R .           \tag{2}
\]
A bridge alone satisfies (2) directly. All choices on consecutive blocks concatenate, since the only meetings are the intervening joints. This statement also holds on the finite class of [guarded packing, §1](radial_uniform_packing.md#1-finite-class-and-result) with its given numerical block rows, without any N. The proof charges a chain with hundreds of blocks only once at its largest single block.

## 3. A common forest with a load cutoff

Use h two-terminal regions in G, edge-disjoint and meeting only at shared ends, with every edge incident to an open site inside its own region. Assume each has an actual exterior bypass between its distinct ends, avoiding its edges and open sites. It may use other regions. Let \(E_i\) be the best signed interval excess of its true passage prices. Suppose the one-pair estimate
\[
                      E\ge c d-C(z_K+|K|^{2/3})                   \tag{3}
\]
holds for every connected subgraph K of order at most L with two prescribed distinct ends at distance d and \(z_K\) sites below degree three measured in K. Here L is a positive integer, or infinity if (3) is available on every subgraph. Then
\[
                \sum_i(E_i)_+\ll z+\big(u^2(h+u/L)\big)^{1/3}.   \tag{4}
\]
For large u in §6 take \(L=\lfloor\sqrt{V'}\rfloor\), so \(L^2<N\) and (3) follows from [the finite metric result (2)](radial_uniform_metric.md#1-two-finite-metric-conclusions) with no deleted site. In [guarded packing](radial_uniform_packing.md) use \(L=\infty\) since all subgraphs there already have (3).

Here are details of the independent forest comparison. Keep just positive regions, so \(h\le u\) by their private interior sites and the case \(h=0\) is immediate. Delete their open sites and edges, retaining the terminals. In each component meeting a terminal take a minimum-edge tree spanning its terminals. Mark every terminal and branch of this forest T. This gives \(O(h)\) segments between marks. All new low sites in the complement are among at most \(2h\) terminals.

At finite L give each forest vertex a load counting itself and sites of the complement assigned to it by nearest forest distance within its component, breaking ties arbitrarily. Ignore components missing T. On the interior of each segment insert a node whenever adding its next load would exceed L, and reset the sum to zero, skipping that new node's mass. These disjoint payments add at most \(u/L\) nodes even if one load is very large. Thus every new segment has interior mass at most L. At infinite L take the initial segments. Write \(b=h+u/L\) and \(r=10+\lceil\sqrt{u/b}\rceil\).

Use [forest isolation](../../astra63/signed_steiner.md#2-isolation-inside-the-connecting-forest) and [the nearest-site argument](../../astra63/local_steiner.md#2-assigning-loads-before-taking-neighborhoods). For a segment of length \(l>8r\) take the source interval \([3r,l-3r]\). Use paths off T after their initial site, retaining the reached off-tree sites up to a sparsest positive layer among the first \(\lfloor r/2\rfloor-1\), including that layer. Induce K in the complement on these sites and \([2r,l-2r]\) on the segment. A departure from T with no internal T visit must cost at least the length of every subpath it could replace in the connecting tree with degree-two nonterminal interiors. Otherwise the tree was not minimal. Thus a departure of length at most r from the source can return only to this segment, at displacement at most r. Joining an off-tree approach to a nearest forest site and erasing loops shows that each vertex of K is assigned to the interior of this very segment. Consequently \(|K|\le L\) and different K are disjoint. The same departure comparison for arbitrary lengths gives the central distance exactly \(l-4r\).

In K only the margins, the outer cutoff layer and earlier low sites need be charged. Across all tests this gives \(\sum z_K\ll z+h+br+u/r\). Use (3) there and freeze the two outer portions, at loss \(4r\) per long segment. On short segments just use their original price. If \(E_f\) denotes the chosen excess for each entire segment, we have
\[
            \sum_f(c l_f-E_f)_+
             \ll z+h+br+u/r+\sum_K |K|^{2/3}
             \ll z+(u^2 b)^{1/3}
\]
by Hölder, since \(b\le2u\). The varying portions are disjoint and avoid other forest sites.

In the multigraph on the segment nodes add one edge per retained region. Each is on a circuit by replacing the passages of its exterior bypass through other regions by their edges and joining consecutive terminals by the appropriate tree paths. This gives a walk avoiding the designated edge, which suffices to certify that it is not a bridge. Each **simple** circuit now lifts to a simple physical cycle for every independent choice of prices, including on a parallel pair. Distinct bare edges between the same physical sites are impossible. Its interval starts at \(a\ge3\) and must end strictly before \(2a\). Thus the sum of the chosen signed excesses is negative on each such circuit. A uniformly random even edge set uses each nonbridge with probability one half. Decompose it into edge-disjoint simple circuits to add the inequalities, without treating the even set as one physical cycle. Taking expectations proves (4), even with \(c\sum l_f\) over nonbridge segments added to its left.

### Optional sharper budget at every order

Using also [the signed section bound (2)](shared_margin_damage.md#1-statement), one has the stronger estimate
\[
       \sum_i(E_i)_+ \ll z+
                 \sqrt{u\{h\log(2+u/h)+u/N\}} .                    \tag{5}
\]
Skip the load splits and put \(b=h\), using only the positive regions. For each central K the bound there has \(T_K\ll\log(2+|K|)+\lfloor |K|/N\rfloor\), since its maximum interval width is at most its order. These K are disjoint by the return proof. Hence \(\sum T_K\ll h\log(2+u/h)+u/N\). Use Cauchy–Schwarz on the costs \(\sqrt{|K|T_K}\) and the same parity average. The logarithm is unnecessary on the \(u/N\) term. This version pays each oversized comparison once, using the explicit section debit in the cited proof. Neither (5) nor an unrestricted estimate for linear omission is required for (1).

## 4. The terminal test inside the square guard

Let F have order w with \(w^2<N\). Use e marks including every low site and both ends of each of some vertex-disjoint paths. Assume \(1\le e\le w^{1-\alpha}\), \(\alpha>0\) fixed. This is a statement about the test graph F itself, including its marked boundary names. Use only components with at least two marks. A component with one terminal can represent its name by an isolated vertex. A singleton path costs no edge.

Use the block-cut forest with a new leaf per mark, adjacent to its articulation node if it has one and otherwise to its block. A leaf block with no mark off its articulation is impossible by a low leaf or the one-defect test on that block. A single-block component has at least two marks. Thus branching degrees and the summed degrees of marked articulations are \(O(e)\). A block is special if it contains a mark or branches in the enlarged tree. There are \(O(e)\) special blocks with summed tree degrees and summed internal low counts \(O(e)\). Indeed a low site in a block is marked or is a joint. Every other block is unmarked and has two joints, and maximal chains of those blocks joined across degree-two articulations give \(O(e)\) private regions. Even their two ends carry no marks. An articulation with a mark makes **every** incident block special.

Let \(f\) be the total length of path visits to special blocks. These visits are disjoint within each block and their endpoints are marks or joints. At each special nonbridge block of order a let \(e_B\) be one plus its internal low count plus its numbers of marks and joints. Thus \(\sum e_B\ll e\), \(\sum a\le2w\). Blocks with \(e_B>a^{1-\alpha/2}\) have total order \(O(w^{1-\alpha/2})\). In all others use [guarded packing](radial_uniform_packing.md#1-finite-class-and-result) at the fixed parameters \(\epsilon=\sigma=\alpha/2\) in its count formulation. Its proof used only §§2–3 above and the separate local rows. Thus if \(\eta\le1\) is its saving, the cost sums by concavity to \(O(w^{1-\alpha\eta})\). Special bridges cost \(O(e)\).

For each clean chain R take \(U_R\) of (2). The sum of these single maxima is \(O(w^{1-\xi'})\) for some fixed \(\xi'>0\) by [the aggregate single-path bound](radial_uniform_packing.md#3-one-path-in-a-two-connected-graph), with \(O(e)\) selected blocks having at most two low sites each and total order \(\le2w\). Pure bridge chains cost one each. Therefore with \(\xi=\min(\alpha/2,\alpha\eta,\xi')\) we have
\[
                   f+\sum_R U_R\ll w^{1-\xi}.                 \tag{6}
\]
Every used chain is traversed once from end to end by one path, by the block tree and disjointness. One-block chains can be charged in (6) directly. All other chains qualify for (2). This proves exactly the size and price assertions needed from [terminal forest boxes](../../astra63/terminal_forest_boxes.md) in the test order range. No block of F can exceed its parent graph's order.

## 5. Finite tests in the folded-star cover

For \(V=1/\omega(k)\ge8\) take
\[
                        V'=\lfloor V/4\rfloor,\qquad
                   V/8\le V'\le V/4\le N/4 .
\]
By [the folded-star cover](../../astra63/folded_star_cover.md), with the original z low sites as initial marks, there is \(0<\rho<1/2\) and \(Y\subseteq V(G)\) containing those marks, with auxiliary tests \(F_i\) of orders \(w_i\) and old marks \(E_i\) satisfying
\[
 \begin{split}
   &|Y|+\sum_i|E_i|\ll uV^{-\rho},\qquad
          \sum_i w_i\le u+\sum_i|E_i|,\qquad
          w_i\le\sqrt{V'},\qquad w_i^2<N .
 \end{split}                                                     \tag{7}
\]
The unmarked sites partition \(G-Y\) by whole components and induce precisely the original graph there. Each unmarked site preserves its original degree, with each incidence into Y present at a marked name. A path using one such name need not lift.

Here is the order audit of that separate input. It uses only the following parts of the original recursion.

* The expanding split on m ordinary sites uses [the order-free mixed expander input](../../astra63/marked_dose_tail.md#2-a-finite-expanding-graph-input) at \(t=m^{1/1000}\), then [maximal sides](../../astra63/pocket_torso.md#2-separate-all-small-sides-at-once). In the former only §2 is invoked. Its protected-chain comparison assumes the supply of a bare robust edge, a two- or four-price side, or a varying side of gcd one or two in the contrary case. It needs no absence of arbitrary small two-defect subgraphs or quantitative degree tail on the present graph. After deleting at most \(t^{83}\) sites, each side has at most \(4t\) open sites, at most two robust poles, and no bare robust-to-robust step remains.
* At powers through \(m^{1/10}\) take the successive sets of maximally packed openings in the **current** graph. The graph on arbitrary many names uses the [absolute linear edge theorem](../../astra63/absolute_chord_quota.md#2-setup-of-the-contradiction), not an order test. It is simple by doubling and dyadic-free by lifting. Any duplicate at an unmarked site after folding would have been an unhit path of length two. A new dyadic through the merged name opens to an unhit path at that same price, or an old forbidden cycle at a single label. Hence all retained tests are simple dyadic-free and individual incidences off the marks are preserved.
* At moderate orders use [the logarithmic actual cover](../../astra63/local_full_star.md#1-cover) with its rule that an open side of order \(\ge N-4\) is dirty. The number of such extra dirty sides is \(O(m/N)\) by disjointness when N is large. The clean [decorated-chain test](../../astra63/polynomial_nonbare_chains.md#1-statement) uses one slot with its decorations, two poles and a single folded site at a time for degree comparisons. Its cap is \(\min(\lceil4t\rceil+3,N-1)\). Every required restoration exists by the sole-contact test and the fixed two-spare step. Its small- and large-gcd service rows use the actual slot and the elementary terminal identifications there. The chain itself needs only a safe common fold on a first violating list of \(O((4t+3)^{90})\) slots, of order \(O((4t+3)^{91})=o(m^{1/10})\). At arbitrary large ambient orders no comparison with N is made on that union. The depth-first split and real-child upper bounds of [actual children](../../astra63/full_star_fragments.md#4-the-actual-children) then hold with the added dirty cost, as in the logarithmic proof. The potential \(f(m)=(1+\log m/\log R)^A\) at stopping order R is used with fixed integer A large enough that \(C_0(.9)^A\le1/4,\ 2^A\ge4C_0\), for the child constants in that proof. Successive expanding orders on a token decrease at least to the .8 power, and the smaller-side sparse charges decrease geometrically. This gives mark cost \(O((z+m/N)f(m)+m/R^{1/2000})\) for a starting moderate node with z marks.
* In the [large-node recursion](../../astra63/folded_star_cover.md#2-at-orders-above-h) put
\[
 j=100000(A+1),\quad a=\lfloor (V')^{1/(2j)}\rfloor,\quad
              R=a^j,\quad H=\exp(a^{200}).
\]
For \(m>H\), the first three opening layers reach \(O(m^{.383})\) sites including previous exterior names. A retained side can choose one hit layer avoiding both its poles, as its open sites avoid all three layers. Sides larger than a pass to a smaller test with at most three extra names, while sides of order at most a bearing a loss are terminal tests. Every remaining clean link with all its decorations has order at most \(a+3<N\) using \(N\ge V'\ge a^{2j}\). The same chain argument on a common fold gives a depth-first height at most \(l=a^{92}\). Groups of size at most \(2v\), \(v=a^{100}\), have at most l listed ancestors, all of them marked globally including in their own groups. At \(l+1\) further hit layers through price \(4v\), the last set has size \(O(m^{.383})(Cv)^{l+1}\le m^{.41}\) since \(\log m>a^{200}\). Discard groups meeting this set in their **private** sites only. A surviving group chooses a layer missing its list of ancestors. Its order with the list and one fold is within \(4v\). This is how repeated listed ancestors avoid an uncharged loss.
* Boundary duplications above H cost \(O(u H^{-.001})\), charging the smaller-side tokens, and all expanding exceptional sets cost \(O(uH^{-.5})\). The pole appearances of passed sides cost \(O(u/a)\) by geometric descent on those tokens, and the small terminal sides with losses are paid once per terminating loss. The ancestor lists cost \(O(u l/v)\) plus the already charged terminal groups. The initial moderate nodes have summed order \(O(u)\), charges \(O(u/a)\) for their new exterior names, and order at most \(H+3\). The logarithmic potential factor is at most \(O(a^{201A})\). Apply it only on nodes larger than R, so their at most three new names per node contribute \(O(u/R)\) before amplification. In total the amplified term is
\[
 O\left(a^{201A}(z+uH^{-.001}+u/R+u/N)+u/R^{1/2000}\right)
                                                          =O(u/a).
\]
Thus \(\rho=1/(2j)\) works, with an absolute coefficient for bounded a by discarding all sites. Since \(R=a^j\le\sqrt{V'}\), (7) follows. A proper subset of G surviving a cut cannot lose a neighbor to another group at an unmarked site, by the boundary duplication, pole and ancestor rules.

These checks concern the actual finite-order uses of the cover and its named inputs. Bounded cutoffs for which a preparatory numerical inequality is not yet applicable are bounded in terms of its fixed coefficients, independently of N.

## 6. Returning the paths to G

Delete Y **on the original physical paths in G**. There are at most \(k+|Y|\) nonempty remaining segments. Each transfers literally into a single test off **all** old marks in (7). Charge singleton segments directly and add both ends of each remaining segment to the marks in its own test. With \(e_i\) now the total marks, \(\sum e_i\ll uV^{-\rho}\). Consider only tests containing a remaining segment. Those with \(e_i>w_i/V^{\rho/2}\) have order sum \(O(uV^{-\rho/2})\). For every other one,
\[
                   V^{\rho/2}\le w_i\le\sqrt{V'},\qquad
                  1\le e_i\le w_i^{1-\rho/2}.
\]
Apply §4 with \(\alpha=\rho/2\). Summing (6) over these tests costs \(O(uV^{-\rho\xi/2})\). The remaining path lengths cost at most the sum of \(p_R\) for used multi-block chains.

Those chains have **no** marks even at their ends. At every open site the entire test star is inside the chain, because an internal articulation has just two incident blocks there. None of these edges reaches an old marked site. Thus the entire open star and every edge of the chain are literal in G. Distinct tests have disjoint unmarked sites, and different chains in one test meet only at common ends. The intervals in (2) use only actual edges of G.

For a used multi-block chain its distinct ends both lie on the original path in G, hence in some one 2-connected subgraph. An end-to-end path visiting the open chain must pass a specified internal joint. Of two internally disjoint paths between its ends at least one therefore avoids the chain, including its edges. This is a real exterior bypass, even if the rest of the original path was cut into many pieces and a route in the auxiliary graph through a folded name would not lift.

There are \(h=O(\sum e_i)=O(uV^{-\rho})\) such regions. Use (4) with \(L=\lfloor\sqrt{V'}\rfloor\) and \(h+u/L=O(uV^{-\rho})\). By (2) and the \(U_R\) charge in (6) their summed maximum costs satisfy
\[
             \sum_R p_R\ll z+uV^{-\rho/3}+uV^{-\rho\xi/2}.
\]
Returning deleted sites and changing edge counts to vertex counts costs \(O(k+|Y|)\). This proves (1) with \(\delta_1=\min(\rho/3,\rho\xi/2)>0\). For \(V<8\) or below any fixed threshold of the inputs, the trivial order bound suffices with a fixed enlarged coefficient. No bound depending on the largest possible value of N occurs.

## 7. True layouts and universal consequences

Use now the block-cut forest of **G itself** with h designated names. Put \(b=1+h+z+u/N\). In components containing at least two names mark the names and the low sites. In every block of order at least N mark a real site, and mark a private site of every still-unmarked leaf block off its joint. A leaf bridge already has a low end and a smaller nonbridge leaf without such a mark is impossible by strict comparison. The additional cost is \(O(u/N)\) by the block order sum \(\le2u\). A component consisting of just one block already has two names. Include any other names as isolated nodes.

Use the same forest as §4 with added mark leaves. There are \(O(b)\) special blocks with summed tree degrees \(O(b)\), and \(O(b)\) clean chains. Only **individual blocks** on clean chains require a strict order test, and all now qualify for (2). Give both weights zero except on one incidence edge of each such chain, with respective weights \(d_R,p_R\). The chain path between any two names is unique in the forest when connected, so their two resulting lengths \(d_i,p_i\) depend only on the paired names.

Fix a feasible layout of disjoint paths joining names. The \(O(b)\) visits inside special blocks have total length \(O(u\omega(h)^{\delta_1})\) by (1), removing their endpoints first where necessary and paying the bridges directly. The same is true of \(\sum_R U_R\) by choosing a maximum-price nonbridge block on every applicable chain and again dropping ends. Only the block hypothesis in (1) is needed here. When \(b\ge u\) use the trivial O(u) bound instead.

Let \(f_i\) be the unchanged contribution in special blocks, and set
\[
 [a_i,b_i]=f_i+\sum_{R\text{ used by }i}[A_R,B_R].
\]
Then for true path lengths \(w_i\),
\[
 \begin{split}
  w_i&\ge d_i,\\
  \sum_i\big((w_i-p_i)_+ +|a_i-d_i|+|b_i-p_i|
                         +(c p_i+2a_i-b_i)_+\big)
              &\ll u\,\omega(h)^{\delta_1}.
 \end{split}
\]
Indeed any used chain is used only once across the whole layout, with all its open sites private. The two edges of a used interval at its contacts can change without disturbing any named incidence, since no named site even meets an edge of that chain. Each vector in the product of the intervals is realized by the same outside portions and the corresponding simultaneous independent chain choices. All H visits, their order and incidences are preserved, where H denotes the specified names. This proves the two-weight statement without any path-lifting property at folded names.

For a deleted set of y sites the number of remaining components is
\[
                 O(1+z+u/N+y\log(2+u/y)).
\]
For \(y>0\) set aside the components above size \(u/y\), the ones carrying an old low site and those with order at least \(N-1\). For bounded N use the trivial order bound. Each other component has all its sites full counting its real exterior edges. Zero or one such edge gives a one-defect comparison on the component, and otherwise merging the endpoints in the deleted set gives a duplicate or a power opening by strict comparison on its order plus one. Projection at each common power costs \(O(y)\) by the absolute linear edge theorem, even when \(y\ge N\). For \(y=0\) a component with no low site must have order at least N. Thus prescribing one pair per nontrivial component and including the deleted sites as forbidden names uses the same error with \(\delta=\delta_1/2\) and \(\omega(y)\), absorbing the logarithm. Separate minima and maxima in the disjoint components are jointly feasible in that application.

Finally a packing of paths in blocks of orders at least L per member has at most \(u/L\) members. Thus (1) gives \(O(u(1/L+\omega(0))^\delta)\) sites at that threshold. Dyadic summation gives \(O_\tau(u)\) for the sum of the \(1+\tau\) moments of their vertex counts clipped at \(1/\omega(0)\), for \(0<\tau<\delta\). These are the claimed uniform power consequences. They still do not exclude a first finite counterexample.

## Checks and later applications

Run `python -B radial_uniform_all_check.py` in this directory with NetworkX. [The script](radial_uniform_all_check.py) checks the numerical induction margins in [the packing proof](radial_uniform_packing.md), the folded exponents and the exact outputs of eleven earlier geometric controls. [Receipt](radial_uniform_all_check.txt). This leaves the written analytic estimates and the earlier finite proof dependencies in place. [Thin-ball activation](radial_uniform_activation.md) applies the result to Vivian 807–810, and [the private-site allocation](radial_uniform_hall.md) strengthens the order-free Hall conclusion there independently.
