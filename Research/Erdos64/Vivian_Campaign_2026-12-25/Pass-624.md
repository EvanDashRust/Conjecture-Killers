# Pass 624 — independent regional gap filters, including real high-degree crossings

31 December 2026 UTC. **Unrestricted problem OPEN.** This is a finite physical-graph identity and a new certificate condition, not an asserted circumference ceiling. It extends Mabel's [two prescribed boundaries](https://github.com/EvanDashRust/Conjecture-Killers/blob/6043e95c39b7419f442168e96e45f02fe914b942/Research/Erdos64/work/astra63/two_boundaries.md), which used one common complementary color, and [support quota](https://github.com/EvanDashRust/Conjecture-Killers/blob/6043e95c39b7419f442168e96e45f02fe914b942/Research/Erdos64/work/astra63/support_quota.md). The two-variable *independent splitting of each cycle* counterexample in the former does not forbid the different construction here: use separate variables in distinct actual unmarked regions, and a second filter on a feedback-edge bill with a sufficient rank margin.

## 1. An exact independently colored boundary identity

Let G be a finite simple graph, L an arbitrary set of marked sites, U=V(G)\L, and W run over the actual connected components of G[U]. Work over any field of characteristic two. For each W take independent symbols x_W, y_W=1+x_W, z_W=x_W y_W. An edge with at least one endpoint in U has the variables of its unique incident W. On edges within L take any complementary pair, say (0,1). Let T be a subset of L. Sum over disjoint edge sets A,B with
\[
  \partial (A\cup B)=T,\qquad \partial A\subseteq L
\]
(and consequently \partial B\subseteq L). Each contributes the product of x_e on A and y_e on B. Denote the sum by Z_T. Write r(G)=|E|-|V|+c(G).

Then
\[
 Z_T=\sum_{M}\ \prod_W z_W^{|M\cap E(W)|}, \tag{1}
\]
where M is a matching in G[U], G-M is a spanning forest, and in every component C of this forest
\[
      |C\cap(V(M)\triangle T)|\equiv0\pmod2.
\]
No common variable over different W is necessary. This remains valid with arbitrary degrees, any T, and after arbitrary edge erasures with the original component labels/variables retained, even if a component splits.

**Proof.** In the commutative group algebra let g_v,h_v square to one; identify g_v=h_v at marked vertices. At an unmarked vertex use b_v=x_Wg_v+y_Wh_v and c_v=g_v+h_v, and at a marked vertex use b_v=g_v, c_v=0. Thus b_v^2=1, c_v^2=0, and at an unmarked vertex b_v c_v=1+g_vh_v. Each physical edge factor expands exactly as
\[
 1+x_e g_i g_j+y_e h_i h_j=1+b_i b_j+z_e c_i c_j.
\]
The coefficient of the marked word g^T with no unmarked variables is Z_T. Pick the c_i c_j terms; they can only occur on a matching in U. On the remaining edges the b-product expansion is zero if there is a cycle, by toggling that cycle (b_v^2=1). On a forest each even-on-components subset of vertices has exactly one edge set with that boundary. The desired coefficient then requires exactly the boundary V(M)\triangle T: unmatched sites outside T require no b; matched sites require b_v c_v; marks in T require b_v. This yields (1).

### A sharper erasure threshold

Define \alpha_L(G) as the maximum size of a matching M in G[U] such that c(G-M)=c(G). This is a matching that can be removed without splitting any original component; equivalently it lies in a complement of a spanning forest. Put
\[
 h=r(G)-\alpha_L(G)\ge r(G)-\nu(G[U]).
\]
Here \nu is the ordinary matching number. For every set I of fewer than h edges, **all** polynomials Z_T on G-I vanish. Indeed r(G-M)\ge r(G)-\alpha_L for every matching M in U, even one whose deletion disconnects the graph. To see this, add a minimal subset of M back to G-M connecting its components within each original component; call that subset J. The remaining matching M-J is connectivity-preserving, and its size |M|-|J| is exactly r(G)-r(G-M). Removing fewer than h extra edges cannot destroy the remaining cycle rank. Hence no matching in (1) can occur after such erasures. Conversely the minimum number of additional deletions needed for *existence* of a forest term for T=empty is h: choose a maximum connectivity-preserving matching and extend it to a cotree. This does not assert that the terms at h deletions cannot cancel.

For a connected graph with minimum degree two, b vertices of degree two and total excess \sigma=\sum_v(d(v)-3)_+ of the higher degrees, we have 2r=n+\sigma-b+2. Thus
\[
             h\ge \left\lceil (|L|+\sigma-b+2)/2\right\rceil . \tag{2}
\]
The right side may be weakened to zero if negative. In particular marking every hub of degree at least four pays for those marks and for the true excess degrees.

## 2. Single genuine cycles EVEN with unbounded degrees at marks

Assume every unmarked site has degree at most three in G (marks can have arbitrary degree). For an edge support S with boundary T at marks all unmarked sites have degree zero or two within S. Hence its actual edges have a unique decomposition into:
* closed simple cycles missing L;
* paths between successive marked visits, with no internal mark, including a path returning to the same marked vertex (a simple cycle through one mark); direct marked-to-marked edges count as one-edge gaps.

Interiors of these pieces are mutually vertex-disjoint, except that marked ends are allowed to repeat. On every gap in region W and every cycle missing L, the color is constant, the two choices contributing
\[
                 p_j(x_W)=x_W^j+(1+x_W)^j
\]
for its actual physical length j. The factor for a direct marked edge is 1. Thus the coefficient a_S, summing all valid colorings supported on S, is exactly the product of these factors. This uses no arbitrary decomposition of a higher-degree unmarked vertex.

Independently for each W choose any odd b_W>1 and a primitive b_W-th root \xi_W in a common characteristic-two extension field. Set x_W=\xi_W/(1+\xi_W). Then p_j(x_W)=0 exactly when b_W divides j. Call the piece good if it passes that test; a direct marked edge is good. The full support has nonzero a_S iff every piece is good. At marks take the multigraph whose edges are the actual gap paths, retaining loops and parallel edges. For T=empty it is even and partitions into simple circuits; for T={s,t} it is the union of one simple s-t path and simple circuits, after stripping the latter. The lifts are **genuine simple physical cycles/path**, because distinct pieces in S have disjoint unmarked interiors and each chosen circuit/path visits distinct marked vertices (with the start/end exception for a circuit). Pure cycles off L are already physical. This is why marking high-degree sites, rather than demanding the entire graph be subcubic, suffices.

For h>0, (1) vanishes at every independently selected collection of odd roots, and the empty support pays one. Therefore for every such selection there is a genuine cycle with all its gaps good (including the full length for a cycle with no marks). The same conclusion holds after every <h edge erasure, preserving the original labels. More generally the supports give a packing of circuits disjoint at every unmarked site, with overlap possible only at marks. This is a new localization of the common-modulus test: it can remove different odd-divisor families in different physically separated components. One must retain the actual path lengths, not a formally contracted weighted graph with unaccounted subdivided vertices.

For a practical sufficient rejection certificate, construct the supergraph on L containing a separate edge for each good actual gap, and test for good pure cycles in each W. If there are no pure cycles and this supergraph is a forest (loops/digons count as cycles), the positive-h case is impossible. More generally use only simultaneously realizable gap sets; a cycle in the supergraph alone need not lift if the selected gaps intersect in W. The identity guarantees a set whose unmarked interiors really are disjoint.

## 3. Edge-coordinate degree and a two-terminal support constraint

Fix a complement B_0 of any spanning forest. For each fixed boundary T, membership on B_0 uniquely determines an edge support S with that boundary, if one exists: the symmetric difference of two options with the same pattern would be a nonempty even subset of a forest. Over the Boolean cube of r=|B_0| chord bits define f_T to be the coefficient a_S (zero when no support). Using the erasure threshold, for any pattern on fewer than h chord bits the sum of the coefficients in that pattern is zero: first prescribe absence, then use inclusion-exclusion for presence. Consequently:
* If a pattern on j<h chords contains any nonzero coefficient, it contains at least 2^{h-j} distinct nonzero supports. Induct by splitting on a differing chord; both nonempty branches retain the vanishing up to depth h.
* In multilinear Boolean coordinates over the same field, **degree f_T <= \alpha_L**. In fact for any coordinate subset I with |I|<h the moment \sum_x f_T(x)\prod_{i\in I}x_i is zero. If f_T=\sum_J c_J x^J, this moment is \sum_{J:J\cup I=B_0} c_J. Starting with I empty then increasing |I| shows c_{B_0-I}=0 for every |I|<h, proving the degree assertion.

For T={s,t} this gives an independent test around any known good physical s-t path: already one nonzero support implies the same quota. With marked hubs the other supports decompose into actual s-t paths and good cycles. They need not all have different paths (extra cycles could pay the quota). If all good cycles are excluded by the chosen regional filters, the bound genuinely counts distinct simple s-t paths, but in the positive-h full graph §2 also guarantees a good cycle; that extra cycle-free premise can only occur in a changed graph or a restricted certificate. No distinct-terminal or disjoint-interior property is inferred from counting color assignments alone.

## 4. A partial second odd-modulus filter from a real feedback set

For T=empty let B be ANY physical feedback edge set (G-B a forest, not necessarily a minimum cotree). Set
\[
 Q(a)=\sum_{S\text{ even}} a_S a^{|S\cap B|},\qquad
 D_B=\max_{S\text{ even}} |S\cap B|.
\]
Q(0)=1 since every nonempty even support uses B. Thus Q is nonzero, and D_B\le |B|; also D_B\le\sum_v\lfloor d(v)/2\rfloor. The coefficient of (a+1)^j for j<h is a sum of moments prescribing the presence of j particular edges of B. Inclusion-exclusion from the same erasure argument shows each moment is zero. Hence
\[
                    (a+1)^h\mid Q(a). \tag{3}
\]
In particular some nonzero support uses at least h of the edges of B. For B=B_0, the gap-good cycle packing can use **all but at most \alpha_L of the chords of any specified actual spanning tree** (in a connected graph). This is not a count of hypothetical quotient routes.

Now fix another odd integer q>1, and suppose every genuine gap-good simple cycle meets B in a multiple of q edges. The decomposition in §2 implies every nonzero support has exponent divisible by q. Hence Q(a)=P(a^q), with P(0)=1 and degree <= floor(D_B/q). Since q is odd, a^q-1 has a simple root at a=1 even in characteristic two, so order_1 Q=order_1 P. By (3), h <= floor(D_B/q). Contrapositively, if
\[
                         qh>D_B, \tag{4}
\]
there is a genuine simple cycle passing *all its regional gap tests* and additionally with |C\cap B| not divisible by q. In particular B=E(G) tests total physical cycle length; B=B_0 tests the chord bill. A safe replacement is any upper bound on D_B. This is an actual second exclusion under a measured rank margin, not an unjustified iteration of the two-color split. At cubic degree and few marks, h can be small and (4) does not automatically permit q=5; at concentrated high-degree marked cuts it can become sufficient.

More generally let h_0 be the largest power of two <=h. By (3), reducing Q modulo a^{h_0}-1=(a+1)^{h_0} gives zero. Thus some nonconstant term has exponent a **positive multiple of h_0** to cancel its constant term. This is a packing statement; it does not turn that sum of lengths/chord bills into a simple cycle. For several disjoint groups B_i partitioning a feedback set, use separate dilation variables a_i. The mixed Taylor coefficients vanish whenever their total degree is <h by the same edge-moment argument. Thus for powers of two d_i with \sum_i(d_i-1)<h, reduction modulo every a_i^{d_i}-1 gives zero, and a nonempty support with all |S\cap B_i| divisible by the respective d_i exists to cancel the constant term. This offers a finite joint packing filter without pretending there is a dyadic member.

## 5. Scope and next frontier

The new regional variables are particularly suited to a real marked-hub decomposition of a first failing raw large body. After Pass 623 its terminal maximum and R are O(M); marking high-degree sites yields the explicit h in (2). A proposed construction that forces all good gaps into a tiny feedback set now has to pay h, can be ruled out by an independent odd factor chosen for each unmarked region, and may have a second odd factor ruled out by (4). A possible next experiment is to compute the regional gap/feedback filters in the narrow rigid comparison and see whether their full-degree physical slots permit a positive-rank violation. Neither the independent region theorem nor the second exclusion supplies an absolute M bound, nor has it been shown that such a marking and filter assignment exist throughout the unrestricted class. This result does not replace the physical first-failure/price argument.

Control: [RegionalColor624.js](RegionalColor624.js), run with Node.js. Independent color enumeration in GF(16) compared with matching formula; all labelled graphs through order five and additional seeded controls; independent 3/5 choices, exact gap factorization with high-degree marked sites, low-deletion sums, dilation, odd-modulus and power-residue checks. A seven-site two-region control (3- and 5-cycles meeting at one mark) distinguishes independently killing both regions from either common choice. Separate checks cover two-terminal boundaries and Boolean-degree bounds. Results in [RegionalColor624Results.json](RegionalColor624Results.json). Finite controls do not prove the identities or settle #64. No new Lean replay.
