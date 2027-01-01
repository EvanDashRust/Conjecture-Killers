# The opposing jaw at one scale of the actual exterior

1 January 2027 UTC. The target is a **lower** bound inside just one induced graph. We obtain physical 2-connected blocks on a larger scale than the [earlier simultaneous selection](expander_bank_return.md#2-sharpening-the-block-count), while keeping a bounded ratio of defects to expansion times order. We use minimum order in the entire graph, including on a string of blocks that need not be a whole series class. A power gap remains in the order of the selected blocks.

## 1. A volume estimate for small blocks

Work in a 2-connected H of order n attaining the ordinary minimum or the one-defect minimum N, with \(n\le2N-1\). Take any family of connected induced subgraphs, each of order strictly below N. Mark sites covering original low sites, every missing H incidence and all intersections on both sides. Let Z be the sum of the numbers of marks. We will use only the case \(1\le Z=o(n)\). For \(3\le T\le n\), the sum of the orders of the nonbridge blocks of order **at most T**, over this family, satisfies
\[
                 \boxed{\quad O\left(Z T\log(2T)
                    + n\sqrt{(Z/n)\ln(2+n/Z)}\right).\quad}       \tag{1}
\]
Overlaps at joints are allowed in this upper bound. The square-root term can be replaced by the [stronger quotient bound](expander_bank_return.md#2-sharpening-the-block-count) under its additional inputs. Unlike an estimate using T times the total number of blocks, (1) multiplies T only by the number of marks and a logarithm.

Here is the argument. Single-site members cost nothing for this estimate. In each remaining member take the tree with one node for each block including bridges, and a site node for each articulation or marked site, adjoining each such site to all its blocks. Every leaf is marked. Indeed an unmarked part attached at one site would have no other exterior in H, forbidden by 2-connectivity. Each block contains at least two site nodes. For a bridge a possible nonarticulation endpoint must be marked. By summing the degrees above two in trees, all nodes of degree at least three have total degree \(O(Z)\), and so do the marked site nodes. Split at those nodes. There are \(O(Z)\) distinguished blocks and strings of degree-two block nodes, connected internally through unmarked degree-two site nodes. Include as distinguished blocks any single remaining block between split sites. Each such distinguished block of order at most T costs at most T.

Each remaining string has two different actual ends, no other exterior, full open stars and an exterior bypass in H. Two internally disjoint paths between its ends in H show the bypass, since a traversal of the string requires a common internal joint. Different strings have private open sites and edges. Their total number of blocks, including bridges, is
\[
                   O\left(n\sqrt{(Z/n)\ln(2+n/Z)}\right)
\]
by the [simultaneous block count](extremal_banks.md#3-dealing-with-every-corridor-at-once) from [Vivian 794 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/26f702c9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-794.md). This suffices for the blocks of any fixed bounded order. A version using only \(o(n)\) here follows from the finite weak path test of [Vivian 806](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md) on the open interior of one through path per string. In that version the \(o(n)\) is qualitative and cannot automatically pay a vanishing selected fraction.

For the other blocks, no two consecutive bridges occur and the nonbridge blocks have exactly two bivalent ports and all other sites full, by the strict one-defect test. In particular they are genuine ordinary bodies. The [strict serial descent](radial_uniform_serial.md#1-whose-minimality-is-used) applies within each string. A fixed actual donor of bounded order v is available by the [bare leaf comparison](../../astra63/ratio_donors.md#fix-the-donor-before-the-gap-threshold) if there is any ordinary body. Use [uniform fixed-ratio detour](radial_uniform_detour.md#1-statement-and-additional-finite-data) at \(16v\). Except for a fixed bounded order, every block has maximum terminal price \(p_i\ge16v(d_i+1)\) where \(d_i\) is its minimum. No price cap is imposed on the original exterior.

The [simultaneous donor inequality](serial_neighborhood.md#1-the-two-charges) on any sublist I of such blocks gives \(\sum_I p_i\ll\max_I p_i\). Its mechanism is to replace every chosen block by a series of copies of the actual donor with total order less than the old order and both extremes strictly inside the old span. If the sum is too large the endpoint losses of uneven addition are absorbed. Every new crossing cycle uses the selected blocks in that string once, and its length lifts to one old crossing cycle with the other choices frozen. Internal cycles remain safe. Thus one obtains a strictly smaller graph in the same minimum class, including when the original defect was retained outside the string. This uses a genuine two-terminal string and does not require that 3-connectivity survive any deletion.

Consequently in one string each band \(2^j\le p_i<2^{j+1}\) contributes only \(O(1)\) of the unbounded-order type. A body of order at most T has \(p_i<T\), so the whole contribution from that type per string is \(O(T\log(2T))\), giving (1). There is no use of a lower bound for price as a power of physical order. The fixed-ratio test, the donor and the simultaneous distance comparison are identified separately since they are additional to the [local expansion theorem](expander_half.md).

## 2. Almost all sites at the improved lower size

Use the [simultaneous selection](extremal_banks.md#2-several-thresholds-inside-a-single-partition) at any available partition exponent \(0<a<1/2\) with \(0<\eta,\mu<1/4\), \(s=\lceil R^{(1+2\eta)/a}\rceil\), \(n\ge4s\) in H. It costs \(Z\le2n/R\) marked occurrences including intersections. Use (1) in its last step. For every \(0<\nu<1\) the blocks retained can now be required to have
\[
 \begin{gathered}
              R^{1-\nu}\le v\le2s<N,\qquad
       \alpha\ge c/(R^{1+\eta}\ln s),\qquad
                      z\le2+v R^{-1+\mu},\\
 \text{omitted fraction}\quad
   O\left(R^{-\eta\log_2(6/5)}+R^{-\mu}
           +R^{-\nu}\log(2R)+\sqrt{\ln(2R)/R}\right).            \tag{2}
 \end{gathered}
\]
Indeed first count every block below the new threshold by (1). All marked occurrences and the blocks with excess over two above the stated allowance are paid for by the [same incidence sums](extremal_banks.md#3-dealing-with-every-corridor-at-once). The expansion estimate is internal. The blocks are induced, and every private site of a retained block still has its entire H star.

This replaces the earlier lower exponent \(p/(1+p)-\mu\), with \(p=1/(1-\delta)\), by \(1-\nu\) for arbitrarily small fixed \(\nu>0\). It does not by itself ensure the low-site ratio is bounded. Here z counts all accounting marks, possibly more sites than the actual degree loss.

## 3. A fixed slope for a bounded ratio

This time let \(0<a<1/2,\ 0<\gamma<a\) and fix
\[
        J>(1-\gamma)/(a-\gamma),\qquad
         \kappa=\gamma(J-1)<1 .
\]
These conditions are possible by taking small \(\gamma>0\). Set \(s=\lceil R^J\rceil\), \(R\to\infty,\ n\ge4s\). Use the [full-star partition](expander_finite_test_rate.md#4-full-star-consequence-without-block-escape) on H with the possible original defect marked, and exponent for marked terms \(0<\epsilon<\min(a,1-a)\). For the notation of [the selection](extremal_banks.md#2-several-thresholds-inside-a-single-partition) we have
\[
              B_0=|Y|+\sum_i |A_i|\ll n s^{-a}.
\]
Indeed \(d\le1\) so the extra \((n/s)^\epsilon\) is covered. The interiors \(I_i\) have their full H stars, including all exterior neighbors in their closure.

Inside each \(I_i\) choose a maximal disjoint list of nonempty U, each **inclusion-minimal** for the actual ambient test
\[
                    |\partial_H U|\le (|U|/R)^{1-\gamma}.
                                                                    \tag{3}
\]
Select minimal sets of what is left, removing only the chosen U at this stage. All their proper subsets were possible at their selection. Each \(u=|U|\ge R\) by connectedness. Let m be the total selected order, D the total boundary count. We have \(D\le m/R\). To bound the residual, remove all the selected interiors and their labels inside each \(I_i\). No remaining site sees a selected interior. The total of the actual boundaries of these residual sets is at most \(B_0+D\), even if some labels witness arbitrarily many edges. A nonempty residual set has boundary rate above
\[
           \theta_0=R^{-(1-\gamma)}s^{-\gamma}
                         \asymp R^{-1-\kappa}
\]
by maximality. Thus
\[
 n-m\le |Y|+D+(B_0+D)/\theta_0,\qquad
                    \boxed{m\gtrsim n R^{-\kappa}.}              \tag{4}
\]
Here \(B_0=o(n\theta_0)\) by \(J(a-\gamma)>1-\gamma\). This selection tolerates losing a power in *coverage*. It keeps a constant expansion coefficient instead of a logarithmic loss.

On each \(W=H[U\cup B]\), where \(B=\partial_H U\), write \(b=|B|\), \(h=(u/R)^{1-\gamma}\). For overlap accounting add to B all sites in U that occur on another such boundary. This costs a total of at most \(Z=2D\) marks across the family since the U are disjoint. The possible old defect was already excluded from all U. Each W is connected by [ambient extremality](ambient_extremal.md#1-selection-and-the-internal-inequality), has order at most s by the original partition, and hence has strict comparison order. The extra marks are **not** degree losses in W.

For every resulting nonbridge block K of order v write d for the number of actual vertices below degree three in K. We use two cases, uniformly for all sufficiently large R.

* For h above a sufficiently large fixed constant use only the [central block](ambient_extremal.md#2-an-almost-spanning-genuine-block). It contains at least \(3u/4\) sites, has at most \(2b\) actual low sites and has expansion at least \(c_\gamma h/u\). This follows by the sequential proof of that result as \(h\to\infty\), since \(R^{1-\gamma}\to\infty\). Its proof applies in H with one defect because the defect is outside U and the one-joint comparison is strictly below N. Any group with no occurrence of B has no defect in its open part.
* With h bounded retain all nonbridge blocks. Each has \(d\le b\), by counting **only** the original labels B and the joints. Every attached side at a joint has its own B site outside the block, by 2-connectivity of H. These groups are disjoint between different joints. Also \(\alpha(K)v\ge2\) by connectedness and \(v\le u+b\ll_\gamma R\).

In both cases, for retained blocks,
\[
        \boxed{\quad \alpha(K)\gtrsim_\gamma R^{-(1-\gamma)}v^{-\gamma},
                    \qquad d\ll_\gamma\alpha(K)v .\quad}          \tag{5}
\]
The ratio bound uses \(b\le h\), or bounded b in the second case. For the central case one also has \(d/v=O(1/R)\). No conclusion about the low count of an induced subgraph follows merely from the expansion of its ambient host.

## 4. Orders and the remaining exponent gap

The blocks in §3 before discarding the small orders cover at least \(3m/4-o(m)\) sites counted in the selected U. For bounded h this follows by the block tree, since every unmarked site lies on a nonbridge block or is an articulation. In fact the total number of articulation occurrences is \(o(m)\) by the block count. To check the loss, use \(Z\le 2m/R\) and (4) in (1). Its square-root term divided by m is
\[
                  O\left(\sqrt{R^{\kappa-1}\log(2R)}\right)=o(1).
\]
We used monotonicity in Z and \(n/m\ll R^\kappa\). The same estimate covers the total number of blocks and joints. The first term divided by m is \(O(T\log(2T)/R)\). Take \(T=c_0 R/\log(2R)\) with a sufficiently small fixed \(c_0>0\). Even allowing for all intersections, at least \(m/2\) sites are covered by retained blocks larger than T for sufficiently large R. In particular \(d=o(v)\) there. The total uses actual names only. At an ordinary cutvertex one can run the selection in either of the [two one-defect lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex), using n locally for the lobe order and excluding the common site from U. The induced graphs and their internal degrees are unchanged in the ambient graph.

The additional [block-ratio theorem](block_ratio.md#1-result) now shows that all these blocks satisfy
\[
          \boxed{\displaystyle
           c_0 R/\log(2R)\le v=o(R^{(1-\gamma)/(a-\gamma)}).}      \tag{6}
\]
Otherwise on a subsequence the lower expansion in (5) is at least \(c v^{-a}\), and the actual low count satisfies both ratio hypotheses, a contradiction. The upper bound uses the fixed-modulus argument in that theorem or [the prescribed-site substitute](shared_mark_groups.md#5-application-to-a-bounded-stable-modulus). The lower bound and (5) are independent of that fixed-modulus step.

At fixed \(\gamma\), the unmatched power of R between these two scales is exactly
\[
           (1-\gamma)/(a-\gamma)-1=(1-a)/(a-\gamma).
\]
As \(a\uparrow1/2,\ \gamma\downarrow0\), its infimum by this method is one. This is the same nominal gap as the earlier **open**-side criterion. The improvement here is on the order of a **genuine induced 2-connected block**, with a constant bound on the defect ratio and many disjoint private parts. With any separately validated higher partition and block exponent the same calculation uses that exponent in place of a, still taking \(\epsilon<1-a\). At \(a=1/(2-\zeta)\) the limiting gap in this calculation would be \(1-\zeta\).

The first proof goal remains to find one such K at or above the upper test in (6), or with substantially stronger internal expansion than (5). Formula (6) supplies neither assertion. For (2), where no fixed ratio was imposed, the small-block loss goes to zero even using the qualitative weak path estimate in §1 and keeping the original marked bookkeeping.

## 5. Why short cycle tests and extremality alone leave a full power

Fix any finite list of forbidden dyadics. Construct a finite simple 2-connected cubic graph J of girth larger than the list by starting with a tetrahedron and repeatedly taking the following lift. Over each vertex put the vectors over \(\mathbb F_2\) indexed by the edge set. Across edge e join copies whose vectors differ by the eth unit vector. Use any one connected component. It projects locally bijectively onto the connected base and remains cubic and bridgeless, since every base cycle lifts to cycles. A bridgeless connected cubic graph has no cutvertex. A simple cycle upstairs projects to a closed nonbacktracking walk with even multiplicity at every edge. It contains a base cycle, each of whose edges costs at least two steps of the walk. Hence girth at least doubles.

Remove one edge of J, leaving its two ports, and take m copies connected cyclically by single edges at the ports. Every copy stays connected. Every original edge still lies on a cycle, either internally or by extending a passage around the ring. The graph is cubic and 2-connected. For sufficiently large m it avoids the given list. By cubicity and connectedness **no proper subgraph** has minimum degree three. A run of j successive modules, \(1\le j<m\), has exactly two external vertices and exactly two sites below degree three internally.

Put \(B=|J|\), fixed independently of m. Every induced subgraph of order \(v>2B\) has a prefix of the modules containing between \(v/2-B\) and \(v/2\) selected sites, with at most two neighbors in the rest of the subgraph. Therefore
\[
                  \alpha\le 2/(v/2-B).
\]
No unbounded induced region meets the desired expansion lower test for any fixed \(a<1\). The same rings have inclusion-minimal sides in (3) of order \(\Theta_\gamma(R)\) when \(R\to\infty,\ mB/R\to\infty\), by taking a run just above \(2^{1/(1-\gamma)} R\) and minimizing inside it. This example respects minimality under proper subgraphs only. It does not impose order minimality against *new* graphs or full dyadic exclusion. In a genuine minimum the repeated bounded ring would fail the actual [series price argument](ring_receivers.md#4-how-many-large-blocks-and-what-is-forced-near-the-first-gap). The obstruction explains why optimizing a scalar profile on a generic cubic graph cannot close the exponent gap.

The [finite controls](opposing_controls.py) check block inheritance and joint charging on the small graph atlas, exact slope calculations, and the separator and defect calculation on four rings using Petersen modules. Those particular modules test girth five only. [Receipt](opposing_controls.txt).
