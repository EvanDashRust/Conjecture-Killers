# Physical chain pricing with a quasipolynomial error in circumference

29 December 2026 UTC. Written improvement of [physical chain pricing](physical_chain_prices.md). It uses the [large-gcd passage count](large_gcd_service.md), the same terminal and signed-count inputs as the original argument, and the same integer selection lemma. No raw interval test is imposed.

## Statement

Keep the exact hypotheses and notation of [the original physical statement](physical_chain_prices.md#statement-on-actual-paths). The finite simple dyadic-free graph G has order at most the one-defect minimum N. The h actual labels H include every vertex of degree below three. All cycles off H have length below \(L\ge4\). J, at least two, bounds the number of power prices on simple paths of G, allowing one and two. In each of f different components of \(G-H\), specify two distinct terminals and choose a longest simple terminal path, of length \(r_i\). Write \(R=\sum_i r_i\).

There are actual terminal path intervals \([a_i,b_i]\) in those components with
\[
       \boxed{\displaystyle
              \sum_i(2a_i-b_i+\eta r_i)_+
                 \le 2^{C\log_2^2(2L)}(hJ^2+f)}
                                                                    \tag{1}
\]
for absolute \(C,\eta>0\). The earlier bound had an extra factor L in the exponent.

Remove any components with \(r_i\le 10L^2\), paying their original singletons at cost \(O(fL^2)\). Use the [block-chain decomposition and attachment convention](physical_chain_prices.md#at-a-block-of-a-prescribed-chain) on the others. In particular each nonbridge block on a chain has maximum terminal length at most \(L^2\), and its actual prescribed subroute is maximizing. At any interior site on the bare block chain, all missing incidences are either to H or to components meeting the chain only there. Each such component sees H by the one-defect test. Keep a full attachment at every bivalent needing one. Their open interiors are private. Choices off a block do not pass through another chain site.

## Classification and prices

Keep ordinary links as before. These are nonbridge blocks with every internal site full, ignoring any additional available attachments. They have a unit change and
\[
                   p-2d\ge1+\gamma(p+1)                        \tag{2}
\]
at their maximum p and minimum d, for the same absolute \(\gamma>0\).

At every other nonbridge block fold the chosen attachments at internal bivalents to a single apex. Do a separate fold for every joint between two successive bridges at its own attachment. A failed fold gives a genuine power opening between distinct H labels, including price two for a duplicate. At most \(O(hJ)\) folds fail by the [power projection](two_direction.md#two-local-comparisons), taking alternating block indices to separate adjacent blocks. A successful fold uses only genuine retained incidences. The order test is strict since the other sites of the long chain are omitted. A designated arm or spare power from a successful fold returns to a true H label, with a label change allowed between different choices.

Let \(G_0=1000\). For a successful nonordinary nonbridge block write g for its difference gcd, setting g to zero at constant length. Separate the cases.

* **Small gcd:** \(1\le g\le G_0\). There exists a through route with a power arm c disjoint from that route except at its base, with \(2^{\nu_2(g)}\mid2c\). Use the [varying-slot assertion](nonbare_path.md#what-a-varying-slot-must-offer) as in [the earlier estimate](physical_chain_prices.md#at-a-block-of-a-prescribed-chain). The minimum two-valuation of differences is exactly \(\nu_2(g)\). Nonordinary means there is an internal bivalent, as required there. The route need not be maximizing.
* **Large gcd or exact:** \(g>G_0\) or \(g=0\). On the actual maximizing route of length p the [new power service](large_gcd_service.md) supplies offers at all but at most \(p/10\) **internal** sites. In the exact case every internal site is covered. Each block has such a position, since every variable block in this class has length at least \(G_0\) and an exact nonbridge block has length at least three. Offers in the same block are private outside H except for a matching of possible conflicts from shared unused parallel alternatives.

At an exact nonbridge block **both poles** can also be covered. Its whole opening is parallel, since a series root would contradict 2-connectivity and a rigid node cannot be exact. The two alternatives of its parallel root have equal length at least three. Use the unused-alternative test of the service proof, allowing the possible conflict just between the offers at the two poles. These offers stay off all internal positions of the chosen path. If a chain joint can be offered power from two blocks, keep only one source. At a successful joint of consecutive bridges the terminal identification supplies its ordinary power arm. We will split the bookkeeping at a failed joint.

We record a uniform large-offer count, using the smallest dyadic \(A\ge C_0 L\) for an absolute sufficiently large integer \(C_0\). In any of the above tests in which the offered bases are on simultaneously selected routes of the chain, take one offer per site, with at most the indicated matching of conflicts. For either cutoff \(K=A^4\) or \(A^{30}\), the number with price above K is
\[
                          O(R/K+f+hJ).                            \tag{3}
\]
Indeed take at least half with mutually private supports. Every power uses at most \(L^2\) initial edges in a single block, then one attachment, missing the chosen passage everywhere after its start. At the last actual exit the attachment has maximum at least \(K-L^2\). Its folded terminal degrees are at most two, by the one-defect test on that attachment separately, and its open interior has circumference below L. Thus [the prescribed-exit estimate](terminal_omission.md#recovering-the-arm-and-prescribing-a-label) supplies an actual interval of signed cost at most \(-c_1 K\) after keeping the same prefix, for an absolute \(c_1>0\). As in [the large-price count](physical_chain_prices.md#a-counting-estimate-on-the-chains), put these chosen through routes together and pair consecutive offers in disjoint bins of length at most \(c_1K/2\). The price tests give private power openings except for one unpaired offer per bin, proving (3).

## Packets of small gcd

Take
\[
              W=\left\lceil 2^{C_2\log_2^2 A}\right\rceil ,
\]
with \(C_2\) a sufficiently large absolute constant chosen after \(G_0\). We claim the number m of small-gcd links and failed folds is
\[
                  m=O(R/A^{20}+W(f+hJ)).                         \tag{4}
\]
First discard the offers above \(A^{30}\), using (3) on the through routes carrying them. Cut the original maximizing paths into disjoint windows of W consecutive sites and one possible remainder per path. Discard a tested link unless both ends are in the same window, at cost \(O(R/W+f)\).

In a window with at least \(W/A^{20}\) remaining offers keep one common \(1\le g\le G_0\). In the selected list allocate one link to carry its offer, then use the next \(2L^2+3\) as a packet, and continue in this order. Each packet admits two combined costs differing by **exactly g**. Indeed subtract each minimum and divide each menu by g. This gives integer sets of diameter at most \(L^2\), difference gcd one and at least two values. Here is an elementary proof. Use \(2B\) sets with \(B=L^2\), fixing any extra terms. Sort the selected sets by increasing diameter. Their first B together have at least \(B+1\) sums and cover every residue modulo each \(1\le d\le B\). Indeed each term contains zero and generates the residue group, so adding it to a nonempty proper subset of residues strictly enlarges that subset. For any subsequent term of diameter d the two translates by 0 and d alone now increase the number of sums by at least d, using the largest member of each old residue class. Thus the sum has size at least \(B+1\) plus the sum of the last B diameters, which contribute at least half the total diameter. A set of this size cannot avoid consecutive integers. After undoing the scaling all passages are actual paths in their own blocks. Nothing requires their entrance and exit positions to be interchangeable with those of other blocks.

Put the cheaper packet choices, actual offered routes and fixed intervening passages on a common baseline. Its span is at most W by original maximality. Thin the offers by position modulo g and exact arm power c, with \(O(G_0\log A)\) possibilities. At least \(W/A^{27}\) positions remain. Their increasing baseline coordinates, translated to start at zero, are \(F_1,\ldots,F_t\) with \(F_t=U\le W\), and \(\rho=t/(U+1)\ge A^{-28}\). In every gap a full packet still lies between the offered positions, so the coordinates are distinct and all prices
\[
                         F_j-F_i+2c+g[0,j-i]
\]
are realized between the two terminal labels for \(i<j\). Each of these tests uses the two arms once each and only independent choices in the interior. Even for an offer at the pole of its block the adjacent packet is available.

Powers congruent to \(2c\bmod g\) occur at least once per \(G_0\) consecutive exponents after the exponent of \(2c\), since the two-part of g divides \(2c\). Apply [Vivian 439's integer selection lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/e57e174c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md#1-a-variable-correction-integer-selection-lemma). In the range above \(2^{14}(2A^{30}+1)/\rho\) through U the number of eligible powers is at least \((\log_2 W-O(\log A))/G_0-O(1)\), above the \(O(\log^2 A)\) exception allowance. Thus the window produces a power opening. At identical labels it would already be an actual dyadic. The openings at different windows are disjoint off H since all the used links were wholly inside each window. This pays \(O(WhJ)\) offers. The other windows pay \(O(R/A^{20}+fW)\), proving (4).

## Runs between ordinary links

Set aside the small-gcd links and failed nonbridge blocks and one incident bridge at each failed bridge joint. At most m links are set aside. This is bookkeeping only. For tests crossing such a link one can still use its original through passage. Inside the resulting strings take maximal nonempty runs of large-gcd blocks, exact blocks and bridges. Leave the isolated single-bridge runs for the final cost calculation. Let n be the number of all other runs. They are vertex-disjoint, since distinct maximal runs are separated by at least one whole positive-length link.

Every counted run has a power offer at an internal site, either in a block or at a joint between two bridges. Keep one per run and discard the last counted run of each string for this test only. Each remaining run is followed by at least one ordinary link in the same string before the next counted run in that string. This also ensures an ordinary change between retained offers in different strings of the same component, by the discarded final run. The original order of the offers has not been changed.

Use (3) at \(A^{30}\) and the very same windows on the original maximizing paths. Discard a tested block only when its endpoints are separated by a window boundary, rather than discarding its full run. At a bridge joint only that site needs to be retained. Every remaining window containing at least \(W/A^{20}\) offers again gives an opening. Use the preceding argument with \(g=1\), an ordinary link with a unit change between successive offers in place of a packet, and the indicated maximizing passages through the offered positions. All material between two offers is in the same window. Even if the discarded final offer of a string is outside this window, the chosen ordinary link is inside whenever the next retained offer is in the window. Thus
\[
                        n=O(R/A^{20}+W(f+hJ)).                   \tag{5}
\]

Write E for the total length of the n counted runs on the original paths. Give their sites the power offers from the service construction. An internal joint not between bridges is covered unless one incident block is of large finite gcd and its terminal was not covered. The two endpoints of each such block can simply be charged in addition to its internal losses. The exact-block endpoint observation is essential here. Large finite gcd entails at least \(G_0\) edges on that block's chosen route. The total number of served sites is therefore at least
\[
                    E-2n-(1/10+2/G_0)E .
\]
Use only sites internal to runs. By (3) at \(K=A^4\), discard \(O(R/K+f+hJ)\) positions for having larger power prices.

On each remaining assignment put positions \(i+c_i,\ i-c_i+4K\) as in [two directions](two_direction.md) on the physical run, where i is the distance from its beginning. A collision between different resources gives a true power opening. A same-sign collision uses the difference of the powers as the rail distance and gives twice the larger power. An opposite-sign collision uses the rail distance \(4K-c_i-c_j\), giving \(4K\). In both cases the attachments miss the rail and each other off H. A same-label closure is an actual forbidden dyadic. Keep a maximal disjoint family of such conflicting spans over the runs. Each span requires two resources and any one resource can enter at most two spans. After retaining at least a third by the maximum-degree-two conflict graph, the paths are private outside H, as in [the two-direction count](two_direction.md#two-image-count-with-both-orientations). Thus the original maximal family has size \(O(hJ)\), and each span covers at most \(4K\) steps. Removing positions within \(4K\) of every span in the original maximal family costs \(O(KhJ)\) and leaves no inter-resource collisions.

A pair from a shared resource can lose at most one of its four images: a same-sign equality requires separation below K, whereas an opposite-sign equality requires separation at least \(2K\), and the two same-sign equalities cannot both hold. Thus the occupied images number at least \(3/2\) times the retained positions. Different runs use separate coordinates. There are at most \(E+n(4K+1)\) possible images. Since
\[
                      \tfrac32(1-1/10-2/G_0)>1 ,
\]
this proves
\[
          E=O(Kn+R/K+f+KhJ)=O(R/A^4+A^4W(f+hJ)).                \tag{6}
\]
In particular no comparison of arbitrary distances between labels in different runs was used.

## Terminal prices

Let \(D_i\) count the original length of the set-aside links and the counted runs on chain i, \(m_i\) its number of set-aside links. Equations (4)–(6) give
\[
             \sum_i(D_i+m_i)=O(R/A^4+A^4W(f+hJ)),
\]
since a set-aside link has length at most \(L^2\). For \(u_i\) ordinary links with sum of maxima \(P_i\), at most \(u_i+m_i+1\) isolated single bridges remain. Hence \(r_i\le2P_i+D_i+m_i+1\).

Use the [ordinary sum and reserve calculation](physical_chain_prices.md#a-signed-bill-on-the-original-terminal-menus), now keeping every other link at its original length. Inequality (2) on the ordinary links and a reserve of at most \(L^2\) unit pairs, sufficient to absorb all other ordinary spans, give a genuine interval of signed cost
\[
                   s_i\le D_i+m_i+1-\gamma P_i+O(L^4)
                        \le -\gamma r_i/2+O_\gamma(D_i+m_i+1+L^4).
\]
These are through lengths using independent choices in the original terminal chain. None of the folded arm choices enters this sum.

Apply these inequalities to any subcollection of chains, with h unchanged and R now the corresponding length sum. Taking minimum possible signed costs and applying the calculation only where \(s_i>-\gamma r_i/4\), choose \(C_0\) sufficiently large to absorb the term \(O_\gamma(R/A^4)\) and obtain (1) at \(\eta=\gamma/4\). All constants outside W here are absolute once the fixed comparison inputs are set. In fact this proof only needs \(hJ\) in place of \(hJ^2\), since no other projection label set was needed.

## From chains to paths and order

In the [physical cut theorem](cut_path_bound.md) replace its chain estimate by (1). In this application the label set includes the original a cut sites. The only uses of J above are counts of private power openings. Thus [the temporary ratio](cut_path_bound.md#a-self-contained-power-budget) still gives \(J_*=O(\log(2D_*))\) in those counts even if an isolated offer has much higher price. Small offers were counted at \(A^{30}\), independently of J. The old chain selection and weighted circuit test therefore give
\[
               D_*\le 2^{O(\log^2(2L))}\log^2(2D_*),
\]
with the trivial case \(D_*=1\) allowed by increasing the constant. Absorb the last logarithm as before. Thus every k disjoint paths off the a cut sites cover at most
\[
                         (a+k)\,2^{O(\log^2(2L))}
\]
vertices. In particular the new bound on long physical ears follows also with repeated tips.

In the [order refinement](cut_order_bound.md) put \(B=2^{O(\log^2(2L))}\). Its final order estimate \(O(aB^3\log(2B)3^{2L})\) now gives
\[
                                  |G|\le a\,2^{O(L)} .
\]
For an unbounded ratio \(|G|/a\), the complement of such a cut containing every defective site consequently has a cycle of length \(\Omega(\log(|G|/a))\).

These conclusions retain the original strict comparison at the local folds, the external-label accounting and the prior analytic dependencies. Neither the path nor the order assertion gives an absolute numerical bound independent of the given cut.
