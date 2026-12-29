# Two active scales on real rails

We give a physical version of [the chain estimate](small_gcd_chains.md) in which arbitrarily long cycles in pieces hanging at single joints need not be cut out. A high-price failure pays for many large **disjoint** cycles in those hanging pieces. The price cutoff can be an arbitrary sufficiently small fixed power of the available window length. The proof uses a density test with infrequent unit changes and a different partition into runs.

## Physical statement

Use a finite simple dyadic-free graph G of order at most the [one-defect minimum](terminal_comparison.md) N and actual labels H, of size h, including every vertex of degree below three. Let \(J\ge2\) bound the number of powers of two through the longest simple path in G, counting one. In f different components of \(G-H\) take one specified pair of distinct terminals each. Let \(r_i\) be the maximum simple through length in that component, \(R=\sum r_i\).

Use the block and bridge chain between the two terminals, with its entire traversed blocks. Call the successive segments of this chain links. For a nonbridge link take its maximum p between the chain entry and exit. For \(L\ge4\) let
\[
                 E_L=\sum_{p>L^2}p
\]
over all chains. Only maxima on these actual block traversals enter the sum. Each chain uses the maximum on every link.

There are absolute constants \(C,c,\eta>0\) such that, for any power of two \(K\ge (C L)^4\), put
\[
         g=\lfloor c K/\log_2(2K)\rfloor,\qquad
         W=\left\lceil K^C 2^{C\log_2^2(2L)}\right\rceil .
\]
Let Y be the maximum cardinality of a family of vertex-disjoint cycles of length at least g in the parts hanging at single joints of the selected chains. Their full supports avoid every vertex of the chains themselves and all of H. Then each component offers an actual through interval of signed cost \(s_i\) such that
\[
            \boxed{\sum_i(s_i+\eta r_i)_+
                   \ \le\ C\big(E_L+L^2Y+W(f+hJ)\big).}          \tag{1}
\]
Signed cost of \([l,u]\) is \(2l-u\). There is **no global circumference condition**. A link with a long terminal route pays at its actual price in \(E_L\). An unbounded pendant at one joint costs nothing in that sum.

### Consequence for a longest rim or several disjoint rims

Consider vertex-disjoint physical rims of total length m. Suppose each is met by H, and after deleting H no component contains sites of two different remaining arcs, even arcs of the same rim. Use all arcs with at least one edge, in their original orders. Assume the arc is a maximum transit between its two ends in its component. This is automatic for one longest rim, by substitution. It is automatic also for a packing maximizing the total length of disjoint cycles above a fixed lower size, since any longer substitution preserves that size and all other cycles.

The arc supports satisfy the disjointness required in (1). Even an unused hanging component at a joint misses all rim sites, since the separation assumption includes singleton arcs. The omitted original rim edges cost at most \(2h\). Through choices at all arcs can be installed simultaneously, independently at different rims. This gives an interval on each true simple rim. It starts at least at three and misses the dyadics, so its signed cost is positive. Hence
\[
                    m\le C'\big(E_L+L^2Y+WhJ\big).              \tag{2}
\]
Here f is at most h and \(R\ge m-2h\). If \(WhJ=o(m)\) and \(E_L=o(m)\), there are consequently
\[
                     \Omega(m/L^2)
\]
disjoint new cycles of lengths at least \(cK/\log_2(2K)\) up to rounding, entirely off the rims and H. A maximum packing at this lower threshold must have total length at least \(m+\Omega(m K/(L^2\log(2K)))\). If the original packing was already maximal by inclusion at a threshold at most g, this case is impossible.

For example, with \(T=m/(hJ)\to\infty\), take \(L=2^{o(\sqrt{\log_2 T})}\), \(L\ge4\), and a power \(K\) comparable to \(T^\delta\) for a sufficiently small fixed \(\delta>0\). The growth factor is at least \(T^{\delta-o(1)}\) in the small-\(E_L\) case. Alternatively the long links in \(E_L\) account for a positive fraction of the rim length. No assertion that every possible label cut separates the arcs is intended.

## A spacing lemma with occasional unit changes

Let \(0=F_1<\cdots<F_n=U\) be integer marks, \(\rho=n/(U+1)>0\), \(n\ge2\). Fix \(T_0\ge1\) and \(M\ge1\). For pairs \(i<j\) suppose the available tests include
\[
                  F_j-F_i+c_{ij}+[0,v_{ij}],
       \qquad |c_{ij}|\le M,\qquad v_{ij}\ge (j-i)/T_0-1 ,
\]
with integer corrections and intervals of integers, \(v_{ij}\ge0\). Then, among powers D with
\[
                    2^{16} T_0(M+1)/\rho\le D\le U ,
\]
at most
\[
              O\big((1+\log_2(1/\rho))\log_2(2T_0/\rho)\big)             \tag{3}
\]
are missed. In particular a constant density of marks needs just \(O(\log(2T_0))\) scales even though only one change per \(T_0\) marks is guaranteed.

We give the adjustment to [Vivian 439, Section 1](https://github.com/EvanDashRust/Conjecture-Killers/blob/e57e174c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md). Pad to a power-of-two interval of size \(U+1\le P<2(U+1)\). Ignore at most four scales with \(16D>P\). Partition into parents of size \(16D\), each divided into children of size \(S=D/2^b\), where \(b=\lceil\log_2(1024T_0/\rho)\rceil\). Call a parent regular if its mark count p is at least \(\rho D\) and the normalized mark masses of its children have total variation from uniform at most \(1/1024\).

Let \(Q=D-\lceil M\rceil\). For any source child in the first \(14D\) sites of a regular parent use the child \(\lfloor Q/S\rfloor-1\) positions to its right. An arbitrary pair of marks i,j taken in these children has separation greater than \(Q-3S\) and at most Q. The whole children strictly between them cover at least \(D/4\) sites, so
\[
            j-i\ge p(1/64-1/1024)\ge 15\rho D/1024.
\]
The minimum tested value is at most D, with shortfall at most
\[
        2\lceil M\rceil+3S
             \le 4\rho D/(1024T_0)
             \le (j-i)/T_0-1 .
\]
Thus a pair suffices. A nonempty source with a nonempty target exists since the translation is injective and each regular parent has at most \(1/1024\) fraction of its children empty.

At a missed scale every parent with \(p\ge\rho D\) therefore has total variation above \(1/1024\). Parents below that threshold hold fewer than \(n/8\) marks in total. As in the cited proof, relative entropy against uniform increases from zero to \(\log(P/n)\) under successive binary refinements. The \(b+4\) levels from these parents to their children contribute at least an absolute positive constant, by conditional relative entropy and the twice-squared total variation bound. Each refinement level is charged at most \(b+4\) times, proving (3).

## Classifying the traversed links

We follow the [small-gcd proof](small_gcd_chains.md) with two changes. We use the fixed-exit omission estimate only at the last attachment, paying the actual packing Y where that estimate fails. We do not break the runs at every marked link.

Set aside components with \(r_i\le 10L^2\), paying \(O(fL^2)\). A hanging part outside a remaining chain meets it at a single joint and sees H. Otherwise restoring and possibly pruning its joint gives a one-defect graph of strictly smaller order. In each nonbridge link with \(p\le L^2\), every comparison using only that link with attachments omits actual sites elsewhere on the chain. At any internal bivalent of the link select one full attachment, either a direct edge to H or a whole hanging component with its incidences to the joint and H. At a joint between two bridges do this too.

* Call a nonbridge link with \(p\le L^2\) ordinary if every internal vertex is full in the block. It has bivalent poles by comparison below N. Its true prices have a unit step and maximum minus twice minimum at least \(1+\gamma(p+1)\) for an absolute \(\gamma>0\), by [the original inputs](physical_chain_prices.md#at-a-block-of-a-prescribed-chain).
* In each remaining nonbridge link of \(p\le L^2\), fold its chosen attachments to a single apex. Fold separately at each bridge joint. Failures by duplicate or dyadic give a power opening between two distinct H labels. By the [fixed-price projection](two_direction.md#two-local-comparisons), taking every other link if necessary to avoid shared ports, there are \(O(hJ)\) failures. The order including the chosen attachments is strictly below N. All other tests use successful folds.
* In a nonordinary block of finite difference gcd \(1\le d\le1000\), use a through route with the compatible off-route power offer, of price c with \(2^{\nu_2(d)}\mid2c\), as in [the varying-slot argument](nonbare_path.md#what-a-varying-slot-must-offer). It may use a different route from the maximizing one.
* In a nonordinary block with larger gcd or constant price use the offers of [large-gcd service](large_gcd_service.md) on the maximizing passage, preserving the possible paired conflicts. At most \(p/10\) internal sites are missed in the variable case. Charge also the two end sites there. In a constant-price block all internal sites and both poles admit offers. For the poles use the unused parallel branch and its complete decorations, as in [the chain proof](small_gcd_chains.md#classification-and-prices). A bridge joint has a power offer in its chosen attachment.

These are all local arguments. Large values p cost their entire transit as part of \(E_L\), with no demand for an offer there. The small-gcd packet calculation uses a diameter bound on the **through menu**, at most \(L^2\), even if the original hanging parts are much larger.

### The cost of unbounded attachments

For either family of offers (small gcd, or the remaining successful blocks and bridge joints), chosen on simultaneous routes, write X for the number above K. Take at most one assignment at a site in the second family. Then
\[
                         X=O(R/K+f+hJ+Y).                         \tag{4}
\]
Indeed pass to half the chosen links if needed to avoid adjacent pole conflicts in the first family. In the second take at least half of the expensive offers using mutually private resources. Distinct selected choices use independent open supports off the rail and H, including their entire final attachments. This uses the paired-conflict qualification of the service result.

The bare part before the last decoration is at most \(4L^4\). To see this, a 2-connected block with terminal maximum p has circumference at most \(2p\). Two disjoint approaches from the two terminals to distinct first points of any one cycle, with trivial approaches allowed, and its longer arc give the assertion. Apply the [2-connected path bound](physical_chain_prices.md#at-a-block-of-a-prescribed-chain) at circumference \(2p\). We do not bound this arbitrary bare prefix by the through maximum itself. Thus the last decoration has maximum at least \(K-4L^4\) at its prescribed actual final edge.

Apply [fixed-exit omission](terminal_omission.md#recovering-the-arm-and-prescribing-a-label) in that whole successful decoration. Both folded terminal degrees there are at most two. If the open interior has a cycle of length at least g, charge one to Y. Those cycles are private and miss every selected chain, since the last decorations use genuine hanging components. Otherwise keep the actual bare prefix and obtain a true offer interval of signed cost at most \(-c_0K\) for some absolute \(c_0>0\), choosing c small and C large. This uses \(g\log(2g)=O(cK)\).

Put the indicated routes on each chain and divide them into disjoint bins of at most \(c_0K/2\) positions. Pair consecutive retained starts inside a bin, first and second then third and fourth and so on. The two signed intervals pay for the intervening rail distance and give a true dyadic opening, since a return to one label is excluded. At most \(O(hJ)\) pairs occur by projection, plus \(O(R/K+f)\) unpaired sites. This proves (4).

### Small gcd

Put \(A=C_0L\) with a fixed sufficiently large \(C_0\). The count m of successful small-gcd links and failed fold events is
\[
                      O\big(R/A^4+W(f+hJ)+Y\big).               \tag{5}
\]
The expensive offers are covered by (4). For the remaining offers repeat the [packet proof](small_gcd_chains.md#packets-of-small-gcd) on disjoint windows of W sites in the original maximizing coordinates. Omit a tested link unless both its endpoints are in its window. This costs \(O(R/W+f)\) links. In a window with at least \(W/A^4\) tested links, choose a common \(d\le1000\), and keep one offer followed by \(2L^2+3\) links as a change packet, repeating this operation in order. Each packet supplies an actual step d by the cited normalized sum argument, which uses the true diameter and difference gcd.

In the baseline coordinates of the lower packet choices thin the offered sites by coordinate modulo d and **arm power modulo d**, losing a factor at most \(1000^2\). It is unnecessary to thin to a common exact power. Their number is at least \(W/A^{10}\). The span is at most W by original maximality. For each pair of retained sites the correction is the sum of their true arm powers, at most \(2K\). It is congruent to twice one of those powers modulo d. Thus by the two-part divisibility, among any d successive exponents above \(\log_2(2K)\) at least one power is eligible. All tests use one full packet per intervening gap.

By [Vivian 439's variable-correction lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/e57e174c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md#1-a-variable-correction-integer-selection-lemma), at most \(O(\log^2 A)\) eligible powers above its lower cutoff and through the occupied span can be missed. The number in range is at least \((\log_2 W-\log_2(2K)-O(\log A))/1000-O(1)\). The choice of W suffices, so each such window supplies one power opening. Their supports are disjoint off H across windows. Projection and the sparse windows prove (5).

## Runs split only at ordinary links

Take maximal runs of all links other than ordinary ones. In particular keep every small-gcd, failed and expensive link in its old place. No cut is paid per such link. Omit single-bridge runs for now. Write e for the length of a remaining run. It is at least two. In a given run count the small-gcd links and failures by \(m_e\), long-link prices by \(D_e\), and offers above K in the second family by \(X_e\).

Offer at each available **internal** position of the run on its maximizing passage, using the service rule in the successful exact and large-gcd blocks, and the bridge-joint rule. If two choices occur at one joint use just one. Discard prices above K. This leaves at least
\[
          e-1-(1/10+2/1000)e-O(L^2m_e+D_e)-X_e                 \tag{6}
\]
positions. In fact a large-gcd varying link has \(p\ge1000\). Any uncovered junction other than a failed bridge joint borders a link already paying for its endpoints. These choices keep the matching of possible conflicts. Their total high price count satisfies (4).

### Long runs

For \(e>100K\), apply the [two-image count](two_direction.md#two-image-count-with-both-orientations) inside each such run to the retained positions. The images of an offer of cost p at j are \(j+p,j-p+4K\). Different resources colliding produce a physical power opening, including the actual intervening rail. Keep a maximal disjoint family of collision spans. A resource can be used twice because of the paired offers, so keep a third of those spans by avoiding reuse before applying the projection. There are \(O(hJ)\) spans before thinning. Delete positions within \(4K\) of the original spans at total cost \(O(KhJ)\). There are no remaining collisions between different resources. Each paired resource contributes at least three images for two offers at distinct sites. A singleton contributes two.

For each run all images lie among \(e+4K+1\) possibilities. Thus (6) bounds the total length of long runs by
\[
                        O(L^2m+E_L+\textstyle\sum X_e+KhJ).    \tag{7}
\]
This uses \((3/2)(1-1/10-2/1000)>1.3\) to absorb the boundary term \(4K+1\).

### Short runs, pooled

For \(2\le e\le100K\) keep at least half of the offers in (6) so their resources are private. Use the original windows of W sites. Discard a block's offers unless the whole block transit is in one window. A bridge joint must only be in the window itself. This costs \(O(L^2(R/W+f))\) offers in total, since only blocks with maximum at most \(L^2\) supplied offers. At the ordinary blocks put a lower price from a unit pair. Keep all other maximizing passages. The resulting coordinates in each window still have span at most W.

Order the retained marks in a window. Between the marks of ranks i and j, \(i<j\), there are at least \((j-i)/(100K)-1\) independent unit changes. Indeed a short run supplies at most \(100K\) marks, and different short runs are separated by a whole ordinary link. This argument survives deleting any marks and crossing any set-aside regions. Each endpoint arm has a fixed real price at most K, so the correction for the pair is at most \(2K\).

Fix a sufficiently small absolute \(\delta_0>0\). If there are at least \(\delta_0 W\) marks in a window, apply (3) with \(T_0=100K,\ M=2K\) and \(\rho\ge\delta_0/2\). There are at least \(\log_2 W-2\log_2 K-O_{\delta_0}(1)\) powers in range and the missed count is only \(O_{\delta_0}(\log(2K))\). Thus each dense window gives a genuine power opening at the indicated labels. As before the supports are disjoint off H across windows. Projection bounds these windows by \(O(hJ)\). The other windows have together at most \(O(\delta_0 R+fW)\) retained marks.

By (6), whose leading terms for \(e\ge2\) are at least \(0.398e\), the total length of the short runs is
\[
       O\big(\delta_0 R + L^2 m+ E_L +\textstyle\sum X_e
                              +L^2(R/W+f)+ W(f+hJ)\big).       \tag{8}
\]
The constants multiplying \(\delta_0 R\) and \(L^2m\) are independent of the final choice of W. No term \(K m\) or \(K\sum X_e\) occurs.

## Reassembly

In each chain let \(D_i\) be the length counted in (7) and (8) and \(P_i\) the sum of ordinary maxima. If there are \(u_i\) ordinary links then at most \(u_i+1\) isolated bridge runs remain, so \(r_i\le 2P_i+D_i+1\). Apply the [ordinary sum reserve](physical_chain_prices.md#a-signed-bill-on-the-original-terminal-menus) to the actual ordinary spectra of maxima at most \(L^2\). Up to \(L^2\) unit changes suffice to fill the other intervals by addition of extrema, with endpoint cost \(O(L^4)\). Pay all other links at their original prices. The surplus one from each ordinary block pays for all but at most one isolated bridge. There is an actual interval of signed cost
\[
                 s_i\le D_i+1-\gamma P_i+O(L^4)
                       \le -\gamma r_i/2 +O_\gamma(D_i+1+L^4).
\]
None of the off-route arms used to prove the constraints is part of this final sum.

The same estimates work on every subcollection with the same H and Y, since the components are separate. Minimize the signed cost on each full terminal menu and apply the bounds to those with \(s_i>-\gamma r_i/4\). Using (4), (5), (7), (8), the term proportional to R in the summed error has coefficient at most \(\gamma/4\) on taking \(\delta_0\) small, then \(C_0\) large, then the absolute constant in the cutoff and W sufficiently large. Absorb all fixed polynomial factors in the multiplier of \(f+hJ\) into W by increasing C in (1). This proves (1) with \(\eta=\gamma/4\).

The [control](check_two_active_scales.py) and [receipt](check_two_active_scales.txt) test the numerical spacing and the pooled-run inequalities. The structural steps retain the written and finite-check dependencies of the cited proofs. There is no formal verification or unconditional circumference ceiling here.
