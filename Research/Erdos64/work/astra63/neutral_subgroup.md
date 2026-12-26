# The residue subgroup supplied by additional main prices

A fixed positive change on the main arm gives a stronger restriction if one keeps all the other prices on that arm. Their differences can be large. The argument uses [the neutral ladder](neutral_extra.md), [its grid in a fixed residue](neutral_residues.md#a-grid-in-a-fixed-residue) and the finite comparisons in those notes. The deductions about openings also use [the fixed-difference restriction](fixed_gate_restriction.md), with the side baseline subtracted before selecting a prefix in the moderate case of [side projection](side_projection.md#prescribing-the-price).

## A single scale

Use the hypotheses of [the extra-run test](neutral_extra.md#statement) without the extra run. Thus at dyadic P tending to infinity, with \(L=\log_2(2P)\), the matched tips \(x_i,w_i\) are on one actual path per rank, of span \(s_i\in[P,3P]\). There is an attained main price in \([P,2P)\) and a fixed positive difference f. These main prices p have \(0\le s_i-p\le 3P/L^{1000}\). There is a successful module at each rank accessible at cost \(O(P)\) from either tip, with both actual labels on A outside the main tips, a price at least P from either tip to either label and maximum through price of logarithm \(O(L^3)\). Retain the same privacy of entire supports off A between ranks. Alternatives at a single rank need not be compatible. Write m for the order of the optimal packing A.

Let \(T_i\) be **any** offered set of main prices from \(x_i\) to \(w_i\) including the stated main prices. Every option must be simple, internally off the packing and private as above. No additional shortfall bound is imposed on supplementary prices. Each is at most \(3P\) by optimality. For \(t_i\in T_i\) put
\[
 g_i=\gcd\big(f,\,2t_i,\,\{t-t_i:t\in T_i\}\big)
     =\gcd\big(f,\,\{t+t':t,t'\in T_i\}\big).
\]
This does not depend on the choice of \(t_i\).

**Main-price test.** Fewer than \(m/L^7\) records can have \(g_i\le2\), eventually.

**Additional-arm test.** Suppose at a rank with \(g_i>2\) there are also prices \(B_i\) from x to a site d of A, all positive and \(O(P)\). As in [the two-correction test](neutral_residues.md), d may be its own w, or the d sites are separate from all main tips. These options are private off A, with the same permission to append a common fixed reference for repeated off-packing endpoints. It is included in the price, independent of the choice in \(B_i\), and omitted twice in a direct pairing there. Put \(g=g_i\) and let \(\mathcal O_g\) denote the residues of all sufficiently large powers of two modulo g. For any \(\beta\in B_i\) set \(D_i=(B_i-\beta)\bmod g\). Test the condition
\[
       \text{for every }h\in 2(\mathbb Z/g\mathbb Z),\qquad
                 (h+D_i+D_i)\cap\mathcal O_g\ne\varnothing.       \tag{1}
\]
Here \(2(\mathbb Z/g\mathbb Z)\) means the image of multiplication by two in \(\mathbb Z/g\mathbb Z\), the entire group for odd g. Changing \(\beta\) shifts the sum by an element of that image. The test is also invariant under translating the entire menu, including by a reference price. Fewer than \(m/L^7\) records can satisfy (1), eventually.

For example a single pair in \(B_i\) with difference \(\Delta\) suffices in each of the following cases.

* For \(g=4\), require \(4\nmid\Delta\). The increments \(0,\Delta,2\Delta\) include both even residues.
* For \(g=p\) or \(2p\), where p is an odd prime and 2 generates the nonzero residues modulo p, require \(p\nmid\Delta\). In fact \(0,2\Delta\) suffice. Both preserve parity and at most one of \(h,h+2\Delta\) vanishes modulo p. The other lies in \(\mathcal O_g\). This covers \(g=3,5,6,10\), among others.

For \(g=7\), increments from just a pair at difference three do **not** satisfy (1). With \(h=0\) they give \(0,3,6\), disjoint from \(1,2,4\). This is a limitation of the sufficient test.

## Supplying the subgroup

Argue on a violation at P. Orient the packing paths, reversing them all if necessary to keep at least half the records with \(x_i<w_i\). Split at constant cost to fix g, the residues of \(x_i,w_i\) modulo f, and the residue \(\rho\) of the lower choice in the original f pair. The sets \(R_i=T_i\bmod f\) may differ from one another. All coordinates use the fixed directions. Use the opposite-order ladders on disjoint pairs X,Y of bins of \(P/128\) sites as in [the list preparation](neutral_extra.md#preparing-the-lists-and-the-two-expensive-ends). Their number is \(O(m/P)\). The main span bound gives only constantly many candidate opposite bins per bin. The single-reversal test forces \(x_i\) strictly increasing and \(w_i\) strictly decreasing on each retained ladder. All these restrictions together cost only a constant fraction.

Write \(r=\lfloor P/L^{80}\rfloor\) and \(H=\lceil P^2/L^{90}\rceil\). Between two prescribed X sites, use at least \(8r\) intervening ranks for the [straight-residue grid](neutral_residues.md#a-grid-in-a-fixed-residue). Reserve another \(2(f-1)\) ranks immediately after them and strictly before the second prescribed end. One more intervening rank can serve as a boundary between the two lists. The first construction, using only the original f pairs, realizes the straight X residue modulo f on \([H,C_*H]\) for any fixed \(C_*>1\). Continue along X through the reserved ranks. At each new consecutive pair \(i<j\), choose the straight segment or cross twice, at arbitrary offered prices \(a_i\in T_i,\ a_j\in T_j\). The gain is
\[
           a_i+a_j+(w_i-w_j)-(x_j-x_i)\equiv a_i+a_j\pmod f .
\]
The X turns are disjoint, and the Y turns stay beyond all earlier Y turns in rank order. None of these ranks supplies a module or another adjustment. Each gain is \(O(P)\) in absolute value, even for supplementary choices. Thus each reserved pair supplies \(S_{ij}=\{0\}\cup(R_i+R_j)\) in residues.

Each \(S_{ij}\) generates exactly the subgroup G of multiples of g modulo f. In fact \(2\rho\) is in the sums, and subtracting it gives all the differences from \(\rho\) within either menu. Conversely these elements generate every pair sum. Their gcd with f is \(\gcd(g_i,g_j)=g\).

Starting at \(\{0\}\), add the successive \(S_{ij}\) as sumsets. If the current set \(U\subset G\) is still proper, \(U+S_{ij}\) strictly enlarges it. Equality would make U invariant under translation by every member of \(S_{ij}\), hence by all of G. This is impossible because U contains zero. At most \(f-1\) independent pairs therefore suffice, even with different menus, using straight choices on any unused pairs. The total extra cost including the straight continuation is \(O_f(P)=o(H)\). Starting with slightly wider fixed margins, the complete connector therefore realizes every price in
\[
                [2H,(C_*-1)H]
\]
in the straight X residue **modulo g**. The same conclusion holds when the variable ranks are restricted to a first quarter of a much longer group, by continuing straight afterwards. All rail turns stay inside their respective rank intervals.

## Local closure

We spell out the scale accounting to keep the statement uniform. For the main-price test \(g\le2\). For the additional-arm test first fix whether d is its own w or separate from the main tips. Then fix the set \(B_i\bmod g\), a baseline residue \(\beta\bmod g\) in it, and the bit of \(\beta_i+x_i+d_i\) for actual baselines \(\beta_i\in B_i\) of that residue. Fix one of the same three cases as in [the two-correction test](neutral_residues.md#local-arms-and-the-two-comparison-ends). The two local cases are d in Y, and d within \(P/L^{35}\) of x on its path outside Y. The remote case is treated below. These thinnings cost constant factors.

For either test, in a local closure the two module labels together over the retained ranks occupy \(O(m/P)\) sites. Indeed use each choice of label in turn with one representative per distinct label. Those sites are outside their own rail bins by optimality. Charge the two extremes of each ladder separately and apply the [six-terminal forest](r1.md#a-six-terminal-switch-for-repeated-physical-contacts-on-a) with the removed extremes as spare rungs.

Use the [cap comparison](neutral_weave.md#giving-both-ends-the-same-power) with H replacing its scale. Thus at rank i there is an actual module arm of price \(Q_i-c_i\), with \(Q_i\) dyadic and \(5H\le c_i\le C_0H\) for a fixed \(C_0\). Here one comparison pole can be fixed once along the contrary sequence, and the one-defect tests needed on the finite rings are assumed. Write \(e_i=O(P)\) for its access from x. Thin to a common Q, losing \(O(L^3)\) since this bounds the logarithms of the module maxima. Keep a common bit of \(c_i-e_i+x_i\). Color the bins so the retained rails miss **all** chosen labels, at constant fractional cost. At least \(m/L^{12}\) ranks remain for large P. Form groups of \(\lfloor P/L^{22}\rfloor\) consecutive retained ranks per ladder, losing at most \(O(m/L^{22})\) to remainders. These give \(\gtrsim m L^{10}/P\) disjoint groups.

At the two extreme ranks j,k the desired connector price
\[
                      c_j+c_k-e_j-e_k
\]
has the straight X parity. It lies between \(9H\) and \(2C_0H\) eventually. For the main-price test it is attained immediately by the subgroup connector. Take \(C_*>2C_0+10\).

For the additional-arm test, let D be the common set of increments modulo g after thinning, and \(d_0=\gcd(g,D)\). Condition (1) implies \(d_0\le2\). An odd prime dividing \(d_0\) fails (1) at zero, and \(4\mid d_0\) fails it at two. In fact the local argument only needs \(d_0\le2\).

Use the first quarter strictly after j for the variable pairs of the connector. Choose \(2g\) correction ranks at fixed positive fractional spacings in the middle third of the group, allowing constants depending on g. In the opposite-bin case each d is strictly between the two neighboring w tips by reversal against those two rungs, or is its own w. In consecutive pairs of correction ranks \(i<h\), replace the X segment from \(x_i\) to \(x_h\) by the two extra arms and the Y segment from \(d_i\) to \(d_h\). Each Y turn is beyond the first-quarter turns, and all are disjoint. In the nearby case the intervals with ends \(x_i,d_i\) are interior, disjoint and clear of the first quarter since \(P/L^{35}=o(P/L^{22})\). Replace each by its extra arm. All used d sites are different in each construction, so repeated references do not cause an intersection.

At the chosen baselines these changes preserve parity by the common bit and the even number of corrections. Their cost relative to the straight segments is \(O_g(P)\). The increments generate the multiples of \(d_0\) modulo g, and at most \(g-1\) choices suffice by the same sumset growth proof. They therefore correct the residue to that of the desired connector. The fixed margins in the price interval absorb every one of these changes.

In both tests the total with its two module ends is \(2Q\). Equal actual labels would close a physical dyadic. The openings between distinct labels are disjoint off those labels, and their interiors avoid the whole chosen label set. At their common power the projection is simple and dyadic-free. Its edge count is linear in the number of labels by the one-defect comparison. This contradicts the number of groups.

## Remote closure

For the remaining case use [the remote grouping](neutral_residues.md#remote-arms). Keep the opposite bins Y whole, subdivide the other bins to \(\lfloor P/(4L^{35})\rfloor\) sites with short last pieces, and color the bins to keep d turns separate from all retained Y bins and x subbins. Each record uses three different bins for this test. There are \(O(mL^{35}/P)\) bins. Group by x subbin in each ladder, then in consecutive groups of \(\lfloor P/L^{65}\rfloor\) ranks. The number of lists is \(O(mL^{35}/P)\) by the matching, so remainders lose \(O(m/L^{30})\) ranks. There are at least \(mL^{55}/P\) groups eventually. Each group has room for the subgroup connector between its extreme x tips.

Make one edge per group between the d bins of its two ends. A simple logical cycle of n edges, allowing a loop or two parallel edges, uses each d bin once. The connector uses only its own X subinterval and its own Y rank interval. Join at the d sites by physical turns. For equal d with a shared reference, join at the common off-A endpoint instead, removing two reference copies. The correction is fixed, even, and \(O(P)\). No other occurrence can require that reference. These joins give a simple physical cycle with independent choices. A zero turn at a repeated actual label is allowed.

Take the baseline extra prices on all ends. With each connector in the straight X residue modulo g, the total residue h belongs to the image of multiplication by two. For odd g this is automatic. For even g a group's parity before omissions is the sum of its two d coordinates by the common bit, and the turns cancel these parities. Select just one edge of the logical cycle. Vary its two extra prices as in (1) so the new total residue belongs to \(\mathcal O_g\). The correction from omitting references is independent of those choices.

Fix \(C_*=2^{g+6}\) in the subgroup connector. The sum of n full progressions of common step g is a full progression of that step between its extreme sums. Including all turns, extra prices, roundings and omissions costs \(O_g(nP)=o(nH)\). Thus every price of the selected residue in \([3nH,(C_*-2)nH]\) is attained. The powers of two modulo g are periodic after the exponent reaches the exponent of two in g, with period at most g by reduction to the odd part. The displayed interval contains at least g consecutive sufficiently large powers. One closes the forbidden cycle. The multigraph must be a forest, contradicting the number of groups. This proves the two tests.


## Choosing references across all scales

Here is the resulting restriction in the [fixed-difference setting](fixed_gate_restriction.md), including its use with a specified opening in [the arbitrary-tree proof](free_failure_tree.md#using-the-main-scale-even-with-lower-bridge-trees) or [the bounded-entry argument](bounded_entry.md#proof). All the embedded, growing-order and privacy assumptions of the respective reductions are retained. We apply the tests **after orientation**. They concern the direct tail y that survives the preliminary cases of those reductions.

For each such record let E be the original pre-reference spectrum to y, with maximum p and a positive difference \(f\le F\) for a fixed F. Let T include E and optionally further simple arms to the same y in the original private support, internally off A and C. Write
\[
        d_T=\gcd(T-T),\qquad t\in T,\qquad
        g=\begin{cases}
            \gcd(d_T,2t),& y\in A,\\
            \gcd(d_T,4t),& y\notin A .
          \end{cases}                                           \tag{2}
\]
These numbers are positive since E has the stated difference. Neither depends on the choice of t.

On a positive family to be tested, **before making any reference choices**, fix f, the membership of y in A, \(d_T\) and the common residue of the original prices in T modulo \(d_T\), by a constant thinning over the entire family. There are only boundedly many such choices since \(d_T\mid f\). Equivalently work separately in the bounded number of classes. The opening orientation and the preliminary separation of y from the selected main module labels are unchanged. For y off A choose one record at that y of smallest \(\min E\) in this class, over **all scales together**. Set aside that record and use one cheapest E passage from its source \(w(y)\) to y as the reference of cost \(a_y\). For y on A put \(a_y=0,w(y)=y\). The off-A reference bill is at most \(|C|\) per class **in total**. For off-A y the reference costs at most the current \(\min E\), and has the residue of every price in T modulo \(d_T\), by the thinning. Different labels give different w sites. These sites avoid all retained sources.

Run the original restriction using E, with \(E'=E+a_y\), \(p'=\max E'\), \(P=2^{\lfloor\log_2 p'\rfloor}\). The original scale estimates use E as the main arm throughout, without using any supplementary prices. On the residual positive family the translated arms \(T'=T+a_y\) have price at most \(3P\) by span and packing optimality. Their additional choices need no shortfall estimate. The subgroup in the main-price test is
\[
                   \gcd(f,d_T,2t+2a_y)=g .
\]
Indeed \(d_T\mid f\), and off A we have \(a_y\equiv t\bmod d_T\) by the common residue. Using \(2t\) off A without that reference check would be unjustified.

At each P there are \(O(L^3)\) occurrences per y by the original orientation and power bound. Split into that many classes with distinct y. References within a class are private and their original records have already been removed. The main-price test charges \(O(m/L^4)\) at P after this split, summable with vanishing normalized tail on the diverging dyadic scales. Consequently \(g>2\) is necessary on the residual family. In particular a full pre-reference spectrum with difference gcd one or two is excluded even when its bounded positive change and its other gcd witnesses are far apart.

If an additional private family of prices from x to a label in C, internally off A and C and within the original support, satisfies (1) at that g, require the prices to be \(O(p)\) before extension. Fix one such witness per record. For the same y use its reference. For a different label separate its sites from all retained y by one coloring. For an off-A second label take one cheapest offered reference there **over the retained class across all scales**, again sacrificing only \(|C|\) records. Use records still present after the primary reference deletion. This is precisely the [different-incidence convention](small_gate.md#how-to-test-a-different-incidence). A second reference cannot meet a primary one internally. Two equal secondary references cancel in a direct pairing as above. The increment set in (1) is unaffected by the added price. Splitting by y occurrences costs the same summable bill for the additional-arm test. Thus no positive residual family can pass (1) with such an additional arm.

## Bounded bare patterns

In [the bounded entry rule](bounded_entry.md), denote the packing sources by \(T_{\rm pack}=A-C\). The following refinement can be imposed at the **same** chosen entry u of each pattern, by the same linked-footprint cut. One can take one common length s of a clean bare stem from \(T_{\rm pack}\) to u for that pattern, in the original core. No surviving path of length s in the later cut is asserted.

For a D,W opening at a direct site v with actual label y, let \(P_v\) be the simple u,v lengths within the pattern, using just zero for \(u=v\). If \(P_v\) is nonsingleton use (2) on the prices \(s+1+P_v\). The set T in (2) may also include the analogous prices at every other direct site with that actual label. The necessary value of g exceeds two. At any other D site, its prices from u cannot satisfy (1) modulo that g. The added stem and final edge give only a translation in this latter test. For example \(g=5\) or 10 forces congruence modulo five at **every** D site.

Indeed, given a positive linked selection of disjoint violating patterns, keep clean stems and choose one violation at the actual entry and stem length of each. Stems of bounded length are excluded by the bounded-pattern fold. As in the D,W case of the entry proof, bounded opening powers and tails at a W label are negligible. The surviving direct tails have a fixed bounded positive change by the nonsingleton assumption and the bounded order of the pattern. All the other selected passages cost \(s+O(K)\) for that order bound K, and lie in the original private supports. Apply the preceding argument with these choices. This gives the same negligible count and hence the same simultaneous cut argument. The quantifier is one entry and one stem length for the whole pattern. No claim for every prescribed entry or arbitrary overlapping stems is used.

[Finite arithmetic and route controls](check_neutral_subgroup.py) · [receipt](check_neutral_subgroup.txt). These checks concern the new finite calculations. The graph and asymptotic reductions are written and conditional on the indicated inputs.
