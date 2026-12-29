# Polynomial error on physical chains and paths

29 December 2026 UTC. This strengthens [the quasipolynomial estimate](small_gcd_chains.md). The key change is to count actual length charged in an interval before selecting the switches. The resulting positions have constant density **at their own spacing scale**. Only a fixed number of binary refinements is then needed.

Keep the [physical chain data](physical_chain_prices.md#statement-on-actual-paths). In a finite simple dyadic-free graph G of order at most the one-defect minimum N, take h actual vertices H including all sites of degree below three. Every cycle of \(G-H\) has length less than \(L\ge4\). Take f different components of \(G-H\), specifying two different terminals in each and fixing a longest terminal path of length \(r_i\). Let \(R=\sum r_i\). Let J at least two bound the number of power lengths on simple paths, counting one.

**Theorem.** There are absolute constants \(C,\eta>0\) and an interval \([a_i,b_i]\) of actual simple terminal path lengths in each specified component such that
\[
          \boxed{\displaystyle
             \sum_i(2a_i-b_i+\eta r_i)_+\le L^C(f+hJ).}         \tag{1}
\]
There is no interval assumption on any private body or attachment. Only the original one-defect comparisons and the earlier margin, unit-step and finite passage inputs enter.

As a consequence in [the cut-path theorem](cut_path_bound.md), if a set of a sites includes all deficient sites and meets all cycles of length at least L, every k vertex-disjoint paths outside it cover at most \((a+k)L^{O(1)}\) sites. All original requirements there are retained. The exponent here is not evaluated.

## Selection at the spacing scale

Fix \(0<\beta\le1\) and an integer \(G_0\ge2\). Consider n increasing integers in a range of W consecutive positions, \(F_1,\ldots,F_n\), with successive gaps at least B and
\[
                      n\ge \beta W/B ,
                      \qquad B\ge G_0 .
\]
Suppose \(1\le g\le G_0\), the numbers \(F_i\) agree modulo g, each arm cost \(c_i\) is a power of two at most K, all \(c_i\) agree modulo g and the two-part of g divides \(2c_i\).

If \(W\ge(2BK)^{C_{\beta,G_0}}\) for a sufficiently large constant, some pair \(i<j\) admits a dyadic in
\[
                       F_j-F_i+c_i+c_j+g[0,j-i].               \tag{2}
\]
The interval in brackets means integers. Arm costs need not be the same at different positions.

Translate \(F_1=0\) and set \(y_i=F_i+(i-1)g/2\). These positions still have spacing at least B. Use a dyadic containing length \(2W\le N_0<4W\). Take
\[
       s=\lceil\log_2(32/\beta)\rceil,\qquad
       \epsilon=\text{largest dyadic reciprocal at most }
                               \beta/(1024sB).
\]
Iterate s rounds starting with the single interval \([0,N_0)\). Each current interval has dyadic length M. Choose a dyadic D with
\[
               2^{-G_0-2}M\le D\le M/2,\qquad
                                      D\equiv 2c_1\pmod g.
\]
The choices below are made only at scales where \(t=\epsilon D\ge\max(B,K,1)\). Powers of the required residue occur at least once per \(G_0\) successive exponents above \(2K\) in value, by periodicity on the odd part and the two-part condition. Every choice is available through the s rounds because s and \(G_0\) are fixed and the loss in length per round is at most the factor \(2^{G_0+2}/\epsilon=O_{\beta,G_0}(B)\).

Split the interval into consecutive chunks of length \(2D\). Make dyadic children of length t and pair each in the first half of its chunk with its translate by D. Discard the last \(16t\) current marks in each aligned subinterval of length \(D/4\), or all if fewer. This costs at most \(64\epsilon M\) marks. If marks in paired children both survive, say \(y_i<y_j\), then their gap is at least \(D-t>D/4\), so \(j-i\ge16t\). Moreover

\[
       |D-(y_j-y_i+c_i+c_j)|\le t+2K\le3t<g(j-i)/2.
\]
This puts D in (2) by the residue condition. Otherwise keep just the occupied children. At every round the retained total length is at most half the previous total. The total loss of marks over all rounds is at most \(64s\epsilon N_0<n/2\). Each final interval of length m contains at most \(1+m/B\le2m/B\) marks by spacing. The remaining capacity is therefore at most \(2^{1-s}N_0/B<n/2\), impossible. This proves the selection claim.

## Which links pay for the price error?

Fix an arbitrarily small constant \(\delta>0\) to be chosen in terms of the absolute margin at the end. Use \(A=2^{\lceil\log_2(C_0L)\rceil}\) with a sufficiently large absolute integer \(C_0\), and powers of A
\[
           K_0=A^4,\qquad H_0=A^{12},\qquad B=A^{18},
                        \qquad K=A^{30}.
\]
Use all the [chain classes and separate folds](small_gcd_chains.md#classification-and-prices). We recall the details needed to identify precisely the costs. Chains of length at most \(10L^2\) can be set aside at cost \(O(fL^2)\). All calculations use the original longest paths, on which each nonbridge block's transit p has length at most \(L^2\). There is no use of a longest path of a graph containing H.

* An ordinary link has a unit step and satisfies \(p-2d\ge1+\gamma(p+1)\) for its minimum d and some fixed \(0<\gamma\le1\).
* Fold the complete attachments at the internal bivalents of every other nonbridge link, and separately at joints of consecutive bridges. Set aside failed links and one incident bridge per failed joint. There are \(O(hJ)\) such links, by the genuine power projection after taking alternating colors if necessary. This is bookkeeping only. Retain every original passage for physical use in tests. The strict comparisons omit other sites of the original long chain.

* At a successful nonordinary link with difference gcd \(1\le g\le G_0=1000\), use the [varying-slot test](nonbare_path.md#what-a-varying-slot-must-offer). It gives a through route with a power offer c to a real label, missing that route except at its base, with the two-part of g dividing \(2c\). This is called a small-gcd link. Its offered route might not be maximizing.
* Take maximal runs of the remaining links, which consist of bridges and successful exact or large-gcd blocks. Only runs other than isolated single bridges are called counted. On the **original** run path its internal sites can be offered powers to actual labels, with at most \(0.102\) times the run length in uncovered positions. Indeed on every large-gcd block use [near-total service](large_gcd_service.md), charging \(p/10\) positions and both poles, since \(p>1000\). On an exact block all positions including both poles are available by its productive parallel root. At a joint of two bridges use the successful joint decoration. Distinct resources are private except at H. Two ends of one unused parallel alternative may have conflicting offers. There is at least one usable offer in each counted run: use an internal one in a nonbridge block, or a joint of bridges.

The [large-offer calculation](small_gcd_chains.md#classification-and-prices) remains valid at either cutoff \(T=K_0,K\). On compatible through paths with at most one offer per site, even allowing a matching of conflicts, at most \(O(R/T+f+hJ)\) offers exceed T. Indeed retain a private half, use at most \(L^2\) initial steps in one block, and use the prescribed-exit estimate on the final attachment with exterior circumference below L. The resulting intervals pay for pairing consecutive offers in bins of size \(\Omega(T)\). Only the costs at a specified exit used on that offer are required.

### Runs too long for a single record

Over counted runs of length at least \(H_0\) let E be the length sum and n their number. Apply the large-offer count on just their n paths at \(K_0\), with E,n replacing R,f. It needs only the length and number of the paths bearing the offers. Assign to each remaining position i of power price c its two images
\[
                             i+c,\quad i-c+4K_0 .
\]
Use the physical coordinates separately on each run. As in [the two-direction comparison](two_direction.md), a collision between distinct resources gives a true power opening on its span, of at most \(4K_0\) steps between positions. Take a maximal family of vertex-disjoint such spans. **Thin by a factor at most three before projecting:** one resource may have two positions, so a span can conflict with at most two other spans by resource reuse. After thinning the openings are private off H. The maximal family therefore has \(O(hJ)\) members. Discarding positions within \(4K_0\) of their union costs \(O(K_0 hJ)\), leaving only possible collisions between paired offers of the same resource.

Such a pair can lose at most one image. Equal-sign collisions require a coordinate gap below \(K_0\), and opposite-sign collisions at least \(2K_0\). The two equal-sign collisions cannot both hold. Thus the occupied images number at least \(3/2\) times the retained starts. Their capacity is at most \(E+n(4K_0+1)\). This gives
\[
              E=O(nK_0+E/K_0+K_0 hJ)=O(K_0 hJ),                  \tag{3}
\]
since \(n\le E/H_0\). This uses the strict saving \(\frac32(1-0.102)>1\).

### Records with one offer and a local change

Charge as error the following lengths on the original maximizing paths:

1. every set-aside link,
2. every small-gcd link,
3. every counted run.

Write D for their total. We will prove
\[
                         D\le\delta R + L^{O_\delta(1)}(f+hJ).     \tag{4}
\]
The first class and the long counted runs cost only \(O(L^2 hJ+K_0hJ)\). A short counted run (length below \(H_0\)) ending the chain or immediately preceding a set-aside link costs in aggregate \(O(H_0(f+hJ))\).

Make records on the remaining intervals, using two kinds.

* Each small-gcd link is one record. Include also the short counted run immediately before it if present. Use the offer supplied by **the small-gcd link**, and take that same link's full spectrum as its adjustable menu in separate tests. Give the record its g as type.
* For a short counted run immediately followed by an ordinary link, use these together as a record. Take one internal power offer in the run, and the ordinary link as its adjustable menu. Give this kind its own type, with \(g=1\).

The records are disjoint in edges. Consecutive ones can share an end. Their total original lengths are at most \(2H_0\) individually. Every remaining error position in the edge count belongs to a record. Delete records of offered price exceeding K. They cost at most
\[
                     O\big(H_0(R/K+f+hJ)\big)
\]
in original length, by the large-offer count on their offered routes. For coinciding bases first thin the ordered records by parity, applying the estimate to both classes. The supporting block choices are compatible across records. No change and offer at the same small-gcd link will be used together.

## Using whole bins as the counting units

Take \(W=A^{C_1}\), a multiple of B, for an absolute integer exponent \(C_1>18\) sufficiently large as specified below. Partition each original path into successive disjoint windows of W **sites**, discarding one last incomplete window per path. Subdivide full windows into bins of B sites. Discard a record unless both its ends are inside the same full bin. At most one record per separating edge can straddle a boundary, so the total discarded length is
\[
                             O(fW+H_0(R+f)/B).
\]

Call a bin rich if it contains at least
\[
                         (G_0+1)(2L^2+4)
\]
remaining records. The other full bins together contain record length at most
\[
                       O_{G_0}(L^2 H_0(R+f)/B).
\]
All errors proportional to R incurred so far are arbitrarily small multiples of R by taking \(C_0\) large.

Within a rich bin take \(2L^2+4\) ordered records of a common type. Use the first with its offered path and retain its arm price \(c\le K\). Strictly later in the bin obtain a packet with two total prices differing by exactly g. For the ordinary type take a unit change on one subsequent ordinary link. For the other type use \(2L^2\) later small-gcd links with their independent spectra.

Here is the [elementary packet argument](small_gcd_chains.md#packets-of-small-gcd). Subtract each minimum and divide each spectrum by g. This gives \(2l\) integer sets containing zero with positive diameters at most \(l=L^2\), each of difference gcd one. Sort by increasing diameter for this sumset calculation only. The first l terms cover every residue modulo any fixed \(d\le l\), since each term strictly increases the occupied residues until full. Otherwise the current residues would be invariant under addition by that term, hence by the whole group. Each subsequent term of diameter d adds at least d to cardinality, using just zero and d in the d distinct residue classes. These last l diameters sum to at least half the total, while the first l sets already give at least \(l+1\) distinct sums. Thus the sumset has two consecutive values. Undo the normalization. All other passages can be fixed identically for the two uses of the bin.

Fix a small positive \(\epsilon\) in terms of \(\delta\). In any window with at least \(\epsilon W/B\) rich bins select one g and one parity of the bin indices carrying at least \(\epsilon W/(2G_0 B)\) of them. Use the offered routes and cheaper packet choices on these selected bins and leave every other original route unchanged. At an offered position measure the **actual physical length** from the start of the window on this baseline. These coordinates lie in a range of W consecutive positions, because all substitutions are within maximizing blocks. Two selected positions are separated by at least B because an entire unchanged bin separates the selected bins. We do not assume that prices within the altered bins have any positive fraction of their old length.

Retain a common pair of residues modulo g for these coordinates and their arm powers. There remain at least \(\beta W/B\) marked positions, where \(\beta=\epsilon/(2G_0^3)\). The spacing persists. Every pair \(i<j\) in this retained order admits (2) on actual paths between the two arm labels. Indeed the packet in i and each intervening retained bin up to but excluding j is wholly between these positions. The arms may start at block ends and still miss all packet interiors. Choices in distinct bins use disjoint interior supports. The two-part condition holds by the original offer. Take \(C_1\) sufficiently large to satisfy the spacing-scale selection test at B,K, with these fixed \(\beta,G_0\). The resulting price gives a power opening, since coincident labels would close a real dyadic. The openings are private outside H over the windows: all used records and intervening blocks are wholly inside the respective window on the chosen chain, and all departures use their private physical regions. Thus only \(O(hJ)\) such windows are possible.

Rich bins in other windows together cost at most \(\epsilon(R+f)\) positions. All exceptional windows cost \(O(WhJ)\). Combining the bounds with (3), first taking \(\epsilon\) small then \(C_0\) large enough and \(C_1\) as indicated, proves (4).

## Restoring the terminal estimate

On chain i let \(D_i\) be its error length and \(P_i\) the sum of maxima on its \(u_i\) ordinary links. The isolated single bridges number at most \(u_i+D_i+1\), by separating the runs at ordinary links, small-gcd links and set-aside links. Hence
\[
                    r_i\le2P_i+2D_i+1.
\]
Use the [ordinary reserve](physical_chain_prices.md#a-signed-bill-on-the-original-terminal-menus) with \(L^2\) unit pairs and remaining terms at their extrema. The resulting interval of signed cost \(s_i\) obeys
\[
          s_i\le 2D_i+1-\gamma P_i+O(L^4)
              \le-\gamma r_i/2+O_\gamma(D_i+L^4).
\]
The first bound uses the one extra margin unit in (2) of [the chain class estimates](small_gcd_chains.md#classification-and-prices) to pay for the isolated bridges. As usual no outside arm participates in this interval. Apply the whole calculation to a subcollection with minimum signed cost above \(-\eta r_i\) for \(\eta=\gamma/4\), taking \(\delta>0\) sufficiently small in terms of \(\gamma\). The R term of (4) is absorbed, proving (1).

In [the path bound](cut_path_bound.md#eliminate-the-temporary-ratio) use its temporary ratio \(D_*\) with \(J_*=O(\log_2(2D_*))\) instead of J. As before J is used in the chain calculation only for private power openings, so this is legitimate even at very large individual arm prices. The same proof yields \(D_*\le L^{O(1)}\log_2^2(2D_*)\) and therefore \(D_*\le L^{O(1)}\). This establishes the polynomial path conclusion. The exponent incorporates the nonevaluated upstream constants and no absolute order bound follows here.
