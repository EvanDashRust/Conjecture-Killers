# Pass 767 — Actual outward-layer toll for branch changes and dense alternating detours

1 January 2027 UTC. **Open.** [Pass 766](Pass-766.md) extended the compact-region charge through P16, but longer path banks alone do not prove geometric expansion. This pass returns to the user's strategic intuition: reconnections within a flat radial layer create cycles; a path wishing to change ancestor labels frequently must spend sites at greater depth. We generalize the periodic ancestor and stable-block results of [Pass 692](Pass-692.md) to paths with missing same-layer records. In particular a large-scale change of ancestor palette across an outside route requires a **linear number of actual outward-layer sites**, not just a local missing incidence. All results are written proofs independent of graph order and maximum degree.

## 1. Record sites on any actual outside path

Let G be simple and dyadic-free, o a root, and T a fixed genuine BFS tree. Fix integer radius r≥1. Consider an actual simple path
\[
                   P=v_0,v_1,\ldots,v_{n-1}
\]
entirely outside the open ball of radius r, i.e. all its sites have distance at least r from o. A **record** is an index i with \(\operatorname{dist}(v_i,o)=r\). Other indices are holes in the same-layer record sequence, but are actual path vertices, at depth at least r+1. If P lies in the two-layer band \(S_r\cup S_{r+1}\), every hole is an actual member of the *next* sphere, and all such charges count sites rather than incident edges.

For a fixed ancestor z at height h above the record sphere (tree depth r−h), \(1\le h\le r\), say that a record is z-eligible if it descends from z. Let \(\lambda_i\) be its height-(h−1) ancestor, a genuine immediate child of z. In this local version both ordinary outward holes and records in other z-classes are omitted. At h=r, z=o, every record is eligible and no other-class omissions arise.

For eligible indices i<j with \(\lambda_i\ne\lambda_j\), their last common ancestor is exactly z. The unique T path between them has physical length 2h and all its interior sites have depth strictly less than r, hence misses **all** of P. That path and the P interval give a simple cycle of length
\[
                         j-i+2h.
\]
Consequently for *every* power \(D>2h\) the actual shift \(b=D-2h\) has the property
\[
 \boxed{i,\ i+b\text{ both eligible}\quad\Longrightarrow\quad
                       \lambda_i=\lambda_{i+b}.}              \tag{1}
\]
This does not require the intervening P segment to be in one sphere, or even to consist of eligible records. Thus allowable excursions cannot manufacture different labels without genuinely breaking the corresponding shift chain.

## 2. A robust periodic ancestor theorem with holes

Let D be the least dyadic strictly greater than 2h. Write \(a=D-2h,\ b=2D-2h\) and \(g=\gcd(a,b)=2^{1+\nu_2(h)}\). As in Pass 692, on a full consecutive index interval of length at least \(a+b-g\), the graph of shifts a,b has exactly g connected components (the residue classes modulo g). For recall, after normalizing one residue by g, the first \(A+B-1\) indices are connected under the coprime shifts A,B: subtract A to reach its residue, and the edges \(i\leftrightarrow i+B\) for \(0\le i\le A-2\) connect all but one edge of the cyclic permutation of the residues by +B. Additional indices reduce by subtracting A.

Now let q be the number of omitted indices in the same interval (outward holes and, for a lower ancestor, other-class records). Each vertex in the shift graph has degree at most four. Deletion of one vertex increases component count by at most three. After deleting all q omitted indices, there are at most \(g+3q\) components. By (1), labels are constant on every component, yielding
\[
             \boxed{\#\{\lambda_i:\ i\text{ eligible}\}\ \le\ g+3q.}       \tag{2}
\]
This remains true at arbitrary degree. In particular on a two-layer-band path at an odd actual radius r, if it visits \(\ell\) distinct immediate root branches and its length suffices for the shift theorem, it must consume at least \((\ell-2)_+/3\) distinct sites of \(S_{r+1}\). For any family of vertex-disjoint such paths, the next-layer charges sum with no multiplicity.

Equation (2) is a simple robust component count; larger-scale branch changes actually have a stronger toll.

## 3. A branch switch across a large window costs many outside sites

Fix any shift \(b=D-2h>0\) of (1), not necessarily one of the two smallest. A window is a consecutive interval of b path indices. It has one index in every residue class modulo b. Take any ordered family of disjoint windows \(W_0,\ldots,W_m\). For each adjacent pair of windows compare their indices in the same residue p modulo b. Count one mismatch if both indices are eligible but their actual child labels differ.

For a fixed residue p, its aligned records form a chain with shift b. Between two eligible indices with different child labels there must be a missing eligible index strictly between them: otherwise repeatedly apply (1) along the chain. Consecutive compared window pairs have disjoint open intervals in this residue chain. If the middle index was omitted, the comparison on either side using it is not counted. Hence the missing index charged to each mismatch is distinct within that residue. Different residues are disjoint. Therefore
\[
 \boxed{\text{total aligned mismatches across consecutive selected windows}
       \ \le\ \#\text{omitted indices of P}.}                 \tag{3}
\]

This is an amortized simultaneous bound, not a separate charge to the entire outward excursion each time a shift is tested. In particular, if two windows of length b have distinct dominant child labels and each has at least \((1-\eta)b\) eligible sites carrying its dominant label with \(0\le\eta<1/2\), then there are at least \((1-2\eta)b\) mismatched aligned residues. The actual intervening route must contain at least that many omitted sites. At h=r in a two-layer band, these are genuine vertices of \(S_{r+1}\).

There is also the precise palette version useful with periodic ancestors. If \(g\mid b\) and both windows carry expected child labels periodic modulo g, with e_L,e_R defective or omitted positions, and the two expected palettes differ on c of the g residues, then
\[
                      q\ge (b/g)c-e_L-e_R                    \tag{4}
\]
for the segment containing the compared windows. The charge comes from \(b/g\) aligned residues per changed palette entry, except for the actual errors. For a family of successive windows, sum the actual mismatches before applying (3), which avoids repeated charging at middle windows.

The shift scale is selectable. For any integer L≥4h choose the largest power \(D\le L+2h\); then \(D>2h\), and
\[
                        L/2-h < b=D-2h\le L .
\]
A stable-block branch change across windows of this scale costs a positive linear fraction of L in omitted sites if the two dominant labels differ. At top height h=r this is a literal **radial growth-versus-label-persistence** dichotomy: a near-flat route switching between different broad, coherent branch blocks cannot compress its upper-layer expenditure to \(o(L)\). This does not assume (or prove) that every such route visits two different dominant labels.

## 4. Dense alternating blocks still capture a dyadic through holes

We also generalize the stable alternating-block lemma of Pass 692. This helps when the local palette persists instead of switching.

Choose two distinct incomparable actual ancestor subtrees A,B above the sphere. Assume two disjoint contiguous intervals I,J of P each contain records in those subtrees according to two chosen residues modulo a power-of-two \(s\ge2\). More precisely, I has \(sN_I\) sites, J has \(sN_J\) sites, and in each interval (with its own consecutive indexing) residue \(a\) should consist of A-records and residue b of B-records, \(0\le a<b<s\). The other residues are unconstrained. Count all wrong-label or non-record sites in these two tracks as \(E_I,E_J\), respectively. Assume that for any selected A-record in I and A-record in J their T last-common-ancestor height is a common \(h_A\), and similarly \(h_B\) on the B track. This is a *stable cross-block LCA* hypothesis, not a consequence of the palette alone. The A and B tree connections will be vertex-disjoint since their actual subtrees are incomparable.

Write \(\Delta=b-a\), \(H=h_A+h_B\). In one block with N slots and total track errors E:
* In the A-to-B direction, for every \(0\le j\le N-1-E\), there is a pair of correct records at distance \(\Delta+js\) along P. There are N−j choices for the starting slot. At most E are spoiled by an erroneous start or end (each track error spoils at most one candidate), so one remains.
* In the B-to-A direction, for every \(0\le j\le N-2-E\), there is a correct pair at distance \(s-\Delta+js\). There are N−j−1 candidates and the same error budget.

In both cases the **entire segment between the two actual records** is used, including any outward holes, without inventing replacement edges. If a range is empty it gives no claim. Select either orientation independently in I and J. Let \(\alpha_I,\alpha_J\) be the base horizontal lengths \(\Delta\) or \(s-\Delta\), and \(K_I,K_J\) be the corresponding upper j-limits above. Let
\[
                         L_0=2H+\alpha_I+\alpha_J .
\]
Using any two of the actual allowed segments, join their two A endpoints by their actual T path (length \(2h_A\)), and their B endpoints likewise. The P segments are disjoint, their tree-connection interiors are below radius r and disjoint from the entire outside path, and the two tree connections lie in disjoint actual subtrees. Hence they make a genuine simple cycle. Since the two j-ranges are full integer intervals starting at zero, the following entire arithmetic interval is realized by simple cycles:
\[
                  \boxed{L_0+s j,\quad 0\le j\le K_I+K_J.}   \tag{5}
\]

If \(s\mid L_0\) and \(K_I+K_J\ge L_0/s-1\), (5) contains a dyadic. Indeed the least power of two not below the positive integer \(L_0/s\) differs from it by at most \(L_0/s-1\), and s is itself a power of two. Here L_0≥4 since the two distinct record pairs have positive tree and horizontal lengths. All resulting cycles are physical.

The important special case s=2, a=0, b=1 has \(\alpha_I=\alpha_J=1\). Choose the A-to-B direction in both blocks. Then \(L_0=2H+2\), \(K_I+K_J=N_I+N_J-2-E_I-E_J\), and the codified sufficient condition is
\[
             \boxed{N_I+N_J-E_I-E_J\ \ge H+2.}               \tag{6}
\]
Both individual K-values must be nonnegative. Thus the old alternating-block exact capture survives a linear number of missing records, with each wrong or outward track site consuming at most one slot of the available interval. In particular if the stable two-track labels are correct except for sparse outward excursions, then a sufficiently long pair of such actual blocks still creates a dyadic. For larger s the compatible orientation test \(2H+\alpha_I+\alpha_J\equiv0\pmod s\) retains the actual phase rather than pretending every arithmetic interval contains a power.

Taken together (3)–(6) give a concrete cost for compression in the radial layer: large-scale ancestor palette changes spend real omissions; persistent two-track palettes with sufficient stable cross-block ancestry must either spend a quantified error budget or form a forbidden cycle. In the top-layer case the omitted same-layer records are actual outward sites, and for vertex-disjoint annular routes these sites are paid once. The remaining difficulty is proving that enough of an arbitrary stalled ball decomposes into such routes with the necessary stable ancestry, and distinguishing outward holes from lower-ancestor class errors in applications below the root. No claim of uniform multiplicative expansion is made yet.

## 5. Checks and status

[Control](check_pass_767.js), [receipt](check_pass_767.txt). The native deterministic controls independently check the deleted-index shift component bound and total aligned mismatch charge on 2,560 holey shift systems, and the dense residue segment supply on 537,234 actual index-gap comparisons. Another 10,000 grid-capture checks verify the arithmetic power bound. The graph-theoretic proofs above are not inferred from a finite control range.

The explicit P16 compact-contact theorem of [Pass 766](Pass-766.md) remains available: sufficiently slow growth forces a linear disjoint P16 bank. This pass gives a new analytic mechanism for paths localized near a radial layer rather than a mere larger graph census. Applying it to unrestricted banks is still open. Radius-six row-five residuals and smaller rows, absolute vertex ceiling, and the Erdős–Gyárfás conjecture itself remain open. Native Dot compute only.
