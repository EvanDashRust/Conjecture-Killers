# Linear payment for many exterior names at a narrow through core

2 January 2027 UTC. Under the actual star and comparison assumptions, the number of exterior vertices can reach a sufficiently small multiple of the access scale in [the colored core charge](shared_colored_spread.md#6-a-charged-bound-at-arbitrary-relative-price). Two changes are useful. We remove close pairs at a **linear** cost using connected nearest-center sets. We also choose a smallest admissible nonbridge block before using the spread split again. This proof requires the stated control of the original through spread, and does not supersede the unconditional spread estimate there under its smaller name budget.

## 1. Inputs and result

Let F be a finite connected simple two-terminal graph consisting of its through paths, with maximum b and minimum \(b-h\). At all but k of its internal bivalents there are actual private arms or parts to a list Y of r external vertices. Use the hypotheses of [the several-name calculation](shared_colored_spread.md#1-statement). In particular the entire graph is simple, dyadic-free, of strict comparison order below N. Each part meets F only at its base, has full stars internally, and the parts are disjoint off Y. At each such base there is one assigned actual end in Y, admitting an integer interval of proper prices with signed excess at least \(\lambda D\). These paths visit no other exterior vertex. A different contact in that part does not require another assigned interval. Take fixed \(K_0,\lambda,\kappa>0\), \(D\to\infty\), and
\[
                       h\le K_0D,\qquad b\ge\kappa D .
\]
For some constants \(\theta_0>0,C<\infty\) depending only on the fixed inputs, at all large D we have
\[
               \boxed{\ r\le\theta_0 D\quad\Longrightarrow
                                       \quad b\le C(1+h+k).\ }    \tag{1}
\]
We use [the allowed-pair theorem](shared_pair_graph.md#1-statement), [the rail split](../../astra63/rail_spread.md#induction-on-order) and [the auxiliary bivalent estimate](../../astra63/folded_spread.md#3-a-free-split-and-its-leads).

If in addition \(b\le(2+\delta_*/2)(b-h)\) for the [strict damaged margin](shared_margin_damage.md#1-statement), there are constants \(\theta,\xi>0\) such that at all large D
\[
                      \boxed{\ r\le\theta D\quad\Longrightarrow
                                               \quad k\ge\xi b.\ } \tag{2}
\]
There is no requirement \(b=O(D)\), and r counts actual different vertices, even at repeated incidences.

## 2. Separation by deleting at most r assignments

Call the assigned sites good. Sites of the same name have distance greater than \(2\lambda D\) by closing their actual intervals along one shortest connection in F. Choose a maximal list of good centers in F at pairwise distances above \(\lambda D/2\). Assign every F vertex to a nearest center with fixed tie order. Each cell is connected. Indeed on a shortest path to the chosen center, a strictly closer center or earlier tie at an intermediate site would be strictly closer or an earlier tie at the original site. Every good site is within \(\lambda D/2\) of its center. No two in a cell have the same name. Ignore the empty-center case where there are no assignments.

Form a bipartite graph of the cells and actual names, one edge per good site. It is a forest. On a putative simple circuit use the two **different** selected good sites in each visited cell. Connect them inside the cell by their two paths to the center and erase loops. This costs at most \(\lambda D\). Different cells are disjoint, and their connecting paths visit none of the names or the open restoration parts. Each name on the circuit meets just two of the assigned arms. The chosen arm intervals avoid all other external names. Consequently the circuit gives one simple physical cycle for each independent choice, and the sum of interval excesses less connector costs is positive. A dyadic follows. In particular the graph comparison does not price a walk repeatedly visiting a common hub.

The number of assignments minus the number of cells is thus at most r. Keep one at each center, dropping the other assignments and increasing the exceptional count to at most \(k+r\). All remaining good sites are pairwise farther than \(\lambda D/2\) apart in F. We can keep the **full** individual parts at those retained sites. Their chosen names are unchanged.

## 3. Locating one block without exceptional internal bivalents

For (1) take a denial sequence with \(r=o(D)\) and \(1+h+k=o(b)\). Use the preceding separation. In a two-terminal through network X inside F, denote its maximum and spread by \(b_X,h_X\). Its internal bivalents are its degree-two sites off its terminals. Call an internal site exceptional if marked from before or newly marked at a loss of original incidences. This rule ensures that an unmarked internal bivalent is one of the surviving good sites. In all descents we use the through side of a nonbridge block at one of its two rails, or a block on the resulting chain. These operations do not increase h. A terminal of an old piece can be a terminal or omitted thereafter, but cannot be a new internal site.

Here is a useful elementary consequence of [the fair split](path_spread.md#2-a-linear-number-of-free-decisions-on-one-path), without any condition on the degrees of the terminal sites in a free block. Start with a through network of maximum l, at most \(k'\) marked internal sites, and spread h'. Suppose
\[
                            1+h'+k'=o(l).
\]
All its unmarked internal bivalents must be good with the separation in §2. Then some visited nonbridge block U on a recursive choice has
\[
                     k_U=0,\qquad b_U>1200 h_U,\qquad
                               T_U=0,                            \tag{3}
\]
where \(T_U\) is twice the maximum less the jointly longest disjoint-rail total. In particular both sides of this split are smaller, inherit no internal marks and have maximum \(b_U\).

Indeed use weights \(12h_X+k_X\) on nonbridge blocks. No nonbridge block has weight zero. [Clean strands](../../astra63/clean_strands.md) would force a path, since the unmarked bivalents are separated even in the original graph. Stop at \(b_X\le100(12h_X+k_X)\), and otherwise split fairly. As in the cited calculation the sum of expected stopped weights, marked joints and split charges \(k_X/2+3T_X\) is at most \(12h'+k'\). If no free split occurs, take a realization with total at most this amount. Stopped sections, marked joints and both poles per split then account for \(o(l)\) sites. The assembled selected passage has length at least \(l-h'\), and every other internal site is an original good bivalent. Their number is at most \(1+2l/(\lambda D)\), impossible. This gives (3). The same argument works when starting with a single nonbridge block and **first making** its prescribed free split, on either through side satisfying the separate size condition.

No pole-degree assertion at the free split is needed here. We will only use the lower bound on the sum of its two rail lengths and the fact that both rails have interiors. Neither can be a single edge since their lengths are \(b_U>1200\). Thus the two chosen sides really are proper, even if additional parallel alternatives were omitted at this split.

## 4. The smallest block at the fixed parameters

For each instance where one exists, among all attainable free splits satisfying (3), choose U of **least ordinary order**. This selection is made only after the separation. It includes every possible future continuation through either side and every eligible nonbridge block there. The first application in §3 ensures existence on our proposed denial sequence. The same prices and true marks are used throughout.

Write j for the internal bivalent count in U. All j are original good sites. The [auxiliary inequality](../../astra63/folded_spread.md#3-a-free-split-and-its-leads) gives
\[
                           b_U\le96h_U+8j+1 .
\]
As \(h_U\ge1\) and \(b_U>1200h_U\), we have \(j\ge b_U/10\), in particular \(j\ge2\). Two such sites can reach the same terminal inside U by separate through prefixes of length through \(b_U\). Therefore \(b_U>\lambda D/4\) by §2.

We claim \(b_U/D\to\infty\). Otherwise take a subsequence with \(b_U=O(D)\). The circumference of U is at most \(2b_U\) by disjoint approaches from its terminals. Its unmarked low count on designating the j good sites is at most two. Since \(j\gg D\) in the sense \(j\ge c_\lambda D\) while \(r=o(D)\), one assigned name repeats. By [the colored separating estimate](shared_pair_graph.md#4-a-consequence-with-different-exterior-vertices) with \(a_0=\lambda\) this requires \(1+r+2\gtrsim D\), a contradiction. Only two arms at one common actual name close the selected comparison. This proves the claim.

Now take one through side V at (3). It has no internal marks, maximum \(b_U\), and spread at most \(h_U\le h\le K_0D=o(b_U)\). By §3 in V there is another such free split strictly below U, contradicting the minimal order. This proves (1). In particular the argument is **not** an invocation of an asymptotic theorem at every stage of an unbounded iteration. One selection by actual order and two asymptotic applications of §3 suffice.

## 5. Charged form

If (2) fails, one can take \(r=o(D),\ k=o(b)\). By (1) we have \(b=O(D)\). With j now counting all internal bivalents in F, the [strict damaged margin](shared_margin_damage.md#1-statement) implies
\[
                      (K_*+2)(j+2)\ge(\delta_*/2)(b-h).
\]
Here \(b-h\ge b/(2+\delta_*/2)\), so there are at least a fixed positive multiple of b good sites after all omissions. The circumference of F is at most \(2b\) by its two-terminal completion. The same colored separating estimate now contradicts \(1+r+k+2=o(D)\). This proves (2), by the equivalence of failure of the fixed positive coefficients to a sequence at ratios tending to zero.

[Controls](path_colors_check.py) and [receipt](path_colors_check.txt) cover whole cells, real disjoint paths, the terminal budget and the small-block comparison. In particular the argument does not give (2) with unrestricted r or for a naked positive menu without the physical contact condition.
