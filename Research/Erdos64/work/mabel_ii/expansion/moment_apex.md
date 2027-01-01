# One apex with a budget on disjoint paths

1 January 2027 UTC. This is the local part of [the powered distance estimate after deletions](moment_deletion.md). It improves the order threshold \(V\le b^{2-\eta}\) in [the changing entry proof](../../astra63/apex_end_banks.md) under a superlinear moment bound on packings of paths. The replacement is needed twice, in a whole bin and in its much smaller individual rung tests. In particular we cannot simply spend \(b^{1+\xi}\) on a correction at one end of a price interval of order b.

## 1. The budget

Fix \(0<\tau\le1/10\), put \(t=1+\tau\), and define
\[
  \mathcal W(F)=\max_{\mathcal P}
                \sum_{P\in\mathcal P}|V(P)|^t ,
\]
where \(\mathcal P\) ranges over vertex-disjoint simple paths of F, allowing singletons. Thus \(|F|\le\mathcal W(F)\), and the budgets of disjoint subgraphs sum to at most that of F. A family of at most K paths through any one vertex, with no assumption on the total number of paths, is not used for this last assertion. All applications first exhibit a packing, possibly taking one of two choices in each disjoint group.

Use a simple dyadic-free graph with a single designated site y, of total order \(V<N\). In the graph F left on deleting y take two fixed connected terminals, ordinary length menu A, maximum b, and \(z=o(b)\) sites below degree three **before** deletion, omitting y from this count. Use the notation \(K=b-A,\ k=|K|-1,\ q=|3K-K|-1\) and \(g=\gcd(K)\) of [strong apex matching](../../astra63/strong_apex_matching.md#1-setting). Let \(b\to\infty\). All folds used in the proof are on strictly smaller physical comparisons or the given graph and are subject to the original simplicity and forbidden-cycle tests.

Set
\[
 \epsilon=\tau^2/10^5,\qquad \eta=\epsilon/20,\qquad
             \xi=10\epsilon,\qquad \rho=\tau^2/100 .
\]
We prove the following.

1. When \(\mathcal W(F)=o(b^{2+\tau})\), the spread \(b-\min A\) is at least \(c b\), with \(c>0\) absolute. Also \(k\gg b^{1+1/t}/\mathcal W(F)^{1/t}\). When in addition \(\min A\ge a\to\infty,\ z=o(a)\) and \(\mathcal W(F)=o(a^{2+\tau})\), we have \(1\le g<2000\).
2. When \(q\le b^{1-\eta}\) and \(\mathcal W(F)\le b^{2+\xi}\), the [strong relative-saving matching](../../astra63/strong_apex_matching.md#1-setting) still exists.
3. Under 2 and \(1\le g<2000\), **all three conclusions** of [the changing entry theorem](../../astra63/apex_end_banks.md#1-data-and-conclusions) hold unchanged. These include actual through savings, a reference traversal with a power arm to y of price at most b, and changes to one end access with the stated extra residue menus. The through substitutions and the end changes are used on different occurrences in [the ordered grid join](../../astra63/apex_grid_join.md#1-ordered-setup).

## 2. Spread, gcd and actual cardinality

A family of vertex-disjoint paths in F each having at least T vertices has size at most \(\mathcal W(F)/T^t\). A family of arms to y, disjoint except at y, can be counted after deleting y, since a path of price T retains T vertices. This also works with the disjoint pairs of possible conflicts in [the modulus service proof](../../astra63/damaged_gcd_service.md). To count large arms take just one large member per pair, losing at most a factor two. At a possibly repeated physical start across groups, drop **both** the start and y, leaving at least T minus one ordinary vertices for a price of at least T. This avoids any assumption that the starts from different groups are distinct.

Pass to the through core and its private decorations as in [apex tiles §3](../../astra63/apex_tiles.md#3-width-modulus-and-a-compatible-station-in-a-good-bin). If the spread were below a sufficiently small fixed fraction of b, [the narrow-decoration theorem](../../astra63/narrow_decorations.md#1-the-statement) gives \(\Omega(b)\) distinct decorations each of true maximum \(\Omega(b)\). Choosing one such path in each, off y, costs \(\Omega(b^{2+\tau})\), impossible. For the gcd part, at \(g\ge2000\) use the large-modulus service on a path of length \(l\ge a\). At least \(l-110l/2000-O(z+1)\) stations have power offers. The same budget gives only \(O(\mathcal W(F)/l^t)=o(l)\) offers above \(l/100\). The two-image argument of apex tiles then applies literally. The two images of station x with power c are \(x+c,x-c+D\), with dyadic \(4l/100<D\le8l/100\). Collisions across different groups are forbidden by an actual dyadic, and in a pair at most one image is lost. More than \(1.08l+1\) distinct integers would be needed in that range.

For cardinality repeat [apex tiles §7](../../astra63/apex_tiles.md#7-a-one-apex-cardinality-estimate-without-a-packing-parameter) on a longest through path. Chords and components with marks cost \(O(k+z)\) feet. For \(T\ge2\), the number of remaining components offering a proper passage of length greater than T is at most \(\mathcal W(F)/T^t\). The open part of each selected passage has at least T vertices for integral T. Those components cost \(O(k+\mathcal W(F)/T^t)\) feet by the same [tree count](../../astra63/linear_terminal_unbounded.md#1-statement). The [short change count](../../astra63/automatic_service.md#3-remove-short-changes) costs \(O(T k)\) other feet with nonexact passages. This leaves an exact through core with
\[
                        O(Tk+z+\mathcal W(F)/T^t)
\]
marks, all other bivalents retaining the private decorations. The narrow-decoration proof just used at spread zero therefore gives \(b\ll Tk+z+\mathcal W(F)/T^t\). Take \(T=\lceil C(\mathcal W(F)/b)^{1/t}\rceil\) with a sufficiently large fixed C, absorbing the final term. This proves the cardinality estimate. In all these arguments the power of a price is charged on a genuine simple path of F.

## 3. The matching

Use [strong apex matching §§1–4](../../astra63/strong_apex_matching.md). In that proof the comparisons for chords, feet shared with stale labels, tripods and failed folds use just \(O(\log V)\) power classes, the strict order and the displayed bound on q. The disjoint-hull reversal and ordering calculations need no volume input. We still have \(\log V=\Theta(\log b)\). The subquadratic order input at the final two-image test can be replaced as follows.

For the long alternatives installed together in that proof, the open supports of the assigned arms are disjoint across the service groups inside a component, with at most pair conflicts. The long alternatives occupy different components. For the short assignments only two powers from any one component need be charged. Their starts are outside the affected long hulls. Direct arms have length one. Thus selecting one expensive arm per conflict group and dropping both the station and y gives vertex-disjoint open paths of F, with no selected open path through a stale label. These paths have at least \(b/100-1\) vertices at price above \(b/100\), even when station positions of different short groups coincide. Any other stale contact in place of y was already excluded by the tripod test of that proof. Consequently at most \(O(\mathcal W(F)/b^t)=o(b)\) offers have price above \(b/100\). The \(39b/40-o(b)\) starting count and the two-image contradiction there are unchanged. This proves assertion 2.

## 4. Keeping the actual correction range

Here are the changes needed to [the end-access proof](../../astra63/apex_end_banks.md#2-a-large-ordered-list-at-a-strong-scale). In its §2 keep the ordering, depth, clean folds and minimum price threshold. Replace its third discard by
\[
                     \mathcal W(W_i)\le b^{1+\rho}                \tag{1}
\]
on the rung comparison after removing the temporary folded site. Include the remaining fresh contact sites. They are disjoint between retained comparisons by the two disjoint hulls on their respective rails, and their interiors lie in different off-path components. Every remaining edge after dropping the new folded site is a real F edge. Thus failure costs at most \(b^{1+\xi-\rho}=o(b/L^{40})\) records for the logarithm L there. No cost of the full star of a stale contact is used.

The order of each rung may now exceed b. But any simple internal path uses at most \(b^{(1+\rho)/t}\) vertices. The same bound applies to the price of any arm to the folded site by discarding its last vertex. Since \((1+\rho)/t\le1-\tau/2\), this is less than b. Consequently the [station proof](../../astra63/apex_end_banks.md#3-getting-the-right-station-on-this-same-list) still supplies the indicated station and \(p\le b\). The bounded-modulus and unit-variation applications there use the maximum length, contact losses and strict order. A station arm going to y is again genuine by removal of failed folds and internal tripods. If the station uses a neighboring fresh foot, that foot belongs to the same disjoint hull. No distinct station choice is required simultaneously with a through substitution there.

In [the paired-crossing proof](../../astra63/apex_end_banks.md#4-paired-crossings-before-the-station) write S for the span scale, D for the minimum proper price scale. For \(D\le\sqrt b\), the positive subset sum, the independent gains from triples, and the separate correction menus of §5 there need no further alteration. In particular \(D^2\le b\) as there. For \(D>\sqrt b\), consider each restricted comparison of §4 there. Its minimum is at least D, its actual maximum A satisfies
\[
                 \sqrt b < D\le A\le b^{(1+\rho)/t},
                 \qquad \#\text{marks}=O(L^{40}).
\]
All its ordinary paths lie in the corresponding \(W_i\), even after discarding the extra fresh contacts. Before removing its folded vertex it has all the required stars outside those marks. Since \(b^{1+\rho}=o(D^{2+\tau})\), §2 above gives diameter \(\gtrsim A\), gcd below 2000 and excess cardinality
\[
              \gg A^{1+1/t}/b^{(1+\rho)/t}
                = \frac{A^2}{A^{1-1/t} b^{(1+\rho)/t}} .
\]
The denominator is at most
\[
               b^{(1+\rho)(1+2\tau)/(1+\tau)^2}
                      \le b^{1-\tau^2/2}
                      \le b^{1-\eta/2}.                        \tag{2}
\]
Indeed \((1+2\tau)/(1+\tau)^2=1-\tau^2/(1+\tau)^2\) and \(\rho=\tau^2/100\).

Thus **all three numerical inputs** used by the large-D interpolation there are available with \(V_*=b^{1-\eta/2}\). These are the upper bound \(A\le V_*\), the spread and gcd bounds, and excess cardinality at least \(c A^2/V_*\). In that interpolation \(V_*\) pays an endpoint loss and bounds a passage. No actual order bound by \(V_*\) is needed. For completeness, in a dyadic class \(A\asymp A_0\) of fixed gcd, \(A_0\gtrsim D\), take the indicated list of \(O(V_*/A_0+S L^{502}/A_0+1)\) pairs with a large fixed coefficient. This fits into \(\gtrsim S/L^{41}\) rows since \(V_*/D\le D b^{-\eta/2}\), \(D>\sqrt b\). Make the total residue zero by omitting fewer than 2000 terms. The [unequal interpolation](../../astra63/uneven_sumsets.md) loses \(O(V_*)\) at each end. This gives the required progression of length \(S L^{500}\) within \([0,b L^{510}]\), on the actual one-sided approach, so that the extra menus can be zero. The exponent saving in (2) is what keeps this interval within the required price range. This proves assertion 3.

These are transfers of the stated written ingredients. None treats a synthetic label as a physical through vertex. The arms are restored to one chosen original incidence each in the [aggregate proof](moment_deletion.md).
