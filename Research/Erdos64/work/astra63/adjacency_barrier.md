# A girth-six obstruction to the binary adjacency projection

30 December 2026 UTC. A finite lemma and a probabilistic construction. The issue is the overlap of the branch and midpoint roles in the [binary adjacency test](cap_dynamic.md#why-varying-the-two-edge-roles-alone-is-insufficient-locally). We construct minimum-weight dependences of arbitrarily large weight. Each has a connected two-step projection, yet its full physical support avoids every dyadic cycle.

## 1. Statement

Fix arbitrary positive integers B and t. There exist arbitrarily large finite simple **3-connected cubic graphs of girth six** with no dyadic cycle through B, having the following properties. Write A for the binary adjacency matrix.

1. There is **no** subdivision of a nonempty simple graph of minimum degree at least two with at most two bivalents in which every edge has length exactly two and the open interiors are private and off the donor. In particular no independent nonempty set has at most two odd neighborhood counts.
2. The kernel of A has arbitrarily large dimension. Every nonempty minimum-weight kernel vector has weight at least t. For each such vector its support S induces disjoint seven-cycles and isolated vertices. On S the graph obtained by pairing the neighbors in S at each twice-hit row is connected. Its overlap is genuine. The physical subgraph consisting of the entire stars of S has **no dyadic cycle at any length**. The number of disjoint supports attaining this minimum tends to infinity.
3. The construction can require every nonempty kernel support of size at most any fixed multiple of the minimum weight to be a disjoint union of these supports.

We can insist that each host contain a specified larger dyadic cycle, so this is a control for the reduction. It does not meet a genuine order-minimum hypothesis. The length-four and length-eight projections remain open here.

## 2. One piece with a free entrance

Use 11 ordinary sites 0 through 10. Put a seven-cycle in order on \(4,\ldots,10\). Keep these seven edges direct. Subdivide each of the following nine edges **once** by its own distinct new site in the following list.
\[
  0\!-\!10,\quad 0\!-\!1,\quad 1\!-\!9,\quad 1\!-\!4,
  \quad 2\!-\!8,\quad 2\!-\!6,\quad 2\!-\!3,\quad
                      3\!-\!7,\quad 3\!-\!5 .
\]
Call the resulting graph L. The nine subdivision sites are terminals. The entrance 0 also has degree two and all other sites have degree three. The [finite control](check_adjacency_barrier.py) checks the following data directly.

* The 42 simple cycles have length set
\[
                 \{6,7,9,10,11,12,13,14,15,17,18\}.
\]
* After removing j sites, for \(0\le j\le2\), each component contains at least \(3-j\) surviving members of the nine terminals together with the entrance. The checker tests the counts themselves.
* The next table concerns selections of sites within L. Let u be the binary vector of selected ordinary sites and v the vector on the nine terminals. Require that the selection in L be independent and that the number of selected neighbors of **every ordinary site** be even, counting a future outside neighbor of 0 as unselected. At a terminal let w be the parity of its two ordinary neighbors. The pair \((v,w)\) at the terminal is one of \(00,10,01\) by independence. Call the last two signs plus and minus. The number of choices by total number of signed terminals has generating polynomial
\[
               f(x)=1+x^2+8x^3+5x^4+11x^5+27x^6+17x^7+4x^8+4x^9 .
\]
The sole term of weight zero is empty. The sole term of weight two selects just the entrance. One may compute the table by testing all \(2^{11}\) ordinary subsets. The nine terminal bits are unique when feasible, since the nine unsubdivided pairs form a forest and hence have independent binary edge-incidence vectors.

## 3. The larger fragment

Take an even integer \(\ell\ge2\), fixed for now, and a tree with \(\ell\) leaves and all other sites trivalent. Replace every leaf by its own L, identifying the leaf with its entrance. Subdivide each original tree edge once. Call all ordinary sites in copies of L, and all original nonleaf tree vertices, the ordinary sites S of the fragment. Every ordinary site now has degree three. There are two sorts of terminals in the remaining sites.

* \(d_0=9\ell\) local terminals from the L copies,
* \(d_1=2\ell-3\) tree terminals from the joining edges.

Thus \(|S|=12\ell-2,\ d=d_0+d_1=11\ell-3\). The fragment's cycles are confined to its copies of L. Every terminal has two ordinary neighbors, at least one off the seven-cycles. Every local terminal lies on a cycle. Every tree terminal subdivides a bridge.

After deleting \(j\le2\) sites, each remaining component contains at least \(3-j\) surviving terminals. Indeed if a component intersects a leaf piece, take a connected component there after its \(j'\) internal deletions. Apply the local count. When relying on the surviving entrance as one of the counted sites replace it by the adjacent tree terminal, unless that site was deleted, in which case \(j\ge j'+1\). A component containing a nonleaf tree vertex has at least \(3-j\) surviving adjacent tree terminals. A component consisting only of a terminal requires two deletions.

Take an even number n of disjoint copies of the fragment. Pair the \(d_0n\) local terminals uniformly at random, and independently pair the \(d_1n\) tree terminals uniformly at random. Add a single edge for each pair. The graph on fragment names given by the pairs is the base. Fix a girth request g larger than B, 8 and \(|S|\), increasing it above any desired multiple of \(|S|\). We will choose a pairing whose base is simple, 3-connected and of girth at least g.

For such a pairing the physical graph is simple and cubic. A cycle using a joining edge gives a closed trail of distinct base edges, hence has at least g edges. Thus the claimed local cycle restrictions hold. Three-connectivity is also physical. After at most two deletions all intact fragments are connected together by the base condition. With both deletions in one fragment every surviving component there has a terminal to an intact fragment. With one deletion in each of two fragments every affected component has at least two such terminals before discounting the possible single seam to the other damaged fragment. This proves connectivity after the deletions.

## 4. Elementary estimates on the pairing

We record three properties of the two independent matchings for fixed \(\ell,g\).

**Short cycles.** The probability of no base cycle of length less than g, including loops and parallel pairs, stays bounded below by a positive constant. The following count works for this two-type model. Count a given short cycle by its actual socket pairs, ignoring orientation and rotation. For each fixed pattern, using \(j_i\) pairs of type i, the probability that it occurs is
\[
             \prod_{i=0,1}\prod_{a=1}^{j_i}(d_i n-2a+1)^{-1}.
\]
There are a fixed number of possibilities for all local socket assignments at any named vertices. Each pattern on j vertices has a constant times \((n)_j\) embeddings, so the mean total count tends to some finite \(\mu\). In any fixed factorial moment of the total count, disjoint patterns give the corresponding power of \(\mu\), by the same product formula. Distinct overlapping cycles give zero when incompatible and otherwise their union has more edges than vertices, contributing \(O(1/n)\) altogether for each of finitely many patterns. Thus the j-th factorial moment tends to \(\mu^j\) for every fixed j. The finite inclusion-exclusion lower bounds, stopped at odd j tending to infinity **after** n, and the corresponding upper bounds at even j give limit \(\exp(-\mu)>0\).

**A larger dyadic.** Fix any power \(p\ge g\), and in the same designated leaf of each fragment take terminals \(\alpha,\beta\) on the pairs \(0,10\) and \(1,9\), respectively. Include in the forbidden family for the preceding calculation also all cycles of p distinct base sites using only matches from \(\beta\) at each site to \(\alpha\) at the next. Their mean tends to \(\nu=1/(p d_0^p)>0\) by counting directed cyclic orders with no distinguished start. The orientation is prescribed by the terminals, so no second orientation of the same matched edges can be counted. The same factorial-moment calculation gives limiting probability \(\exp(-\mu-\nu)\) for avoiding this enlarged list. Subtraction gives positive limiting probability for avoiding all shorter-than-g base cycles **and** having one of the specified p-cycles. Each such cycle lifts through the three-step path \(\alpha,10,9,\beta\) in each visited leaf to a physical cycle of length \(4p\).

**Connectivity.** The probability of a simple base for which the local-terminal graph alone fails 3-connectivity tends to zero. Put \(D=d_0\), even and at least 18. Failure in a simple graph leaves a side of size \(D-1\le a\le n/2\) after at most two vertices are removed, with at most \(2D\) local-terminal seams leaving that side originally. For any fixed a-set the probability of zero such seams is
\[
        P_0=\frac{\binom{Dn/2}{Da/2}}{\binom{Dn}{Da}}
             \le \binom n a^{-D/2}.
\]
Use two equal halves for the denominator and then \(D/2\) equal blocks for the numerator. The ratio to \(P_0\) for \(2i\) seams leaving is at most \((Dn)^{2i}\), by either counting pairings or switching i internal pairs from each side. Summing over \(i\le D\) and over the possible sides gives at most
\[
             n(D+1)(Dn)^{2D}\binom{n}{D-1}^{1-D/2}=o(1).
\]

**Small sparse sets.** For any fixed K, with probability tending to one no t base sites, \(7\le t\le K\log n\), span \(3(t-2)/2\) or more base edges. For \(j=\lceil3(t-2)/2\rceil\) use at most \(n^t(dt)^{2j}\) choices of sites and j pairs. The matching formula bounds the probability of each by \((2/n)^j\) for large n. Since \(j-t\ge t/14\), summing the resulting geometric bound tends to zero. Constants and the sufficiently-large-n condition may depend on \(\ell,g,K\).

## 5. Kernel supports

The indicator of S in any fragment is in the kernel of A. Ordinary sites have zero or two ordinary neighbors and each local or tree terminal sees its two ordinary neighbors. All other sites see none. Pairing the two neighbors in S at every twice-hit row gives the original nine pairs per leaf and the original tree links, plus the cyclic distance-two edges in each seven-cycle. This projection is connected because stepping by two traverses the whole odd cycle. In particular there is no smaller nonempty kernel support within one such S.

Write a general kernel vector in each fragment as ordinary bits u and terminal bits v. The equations at S force v to vanish at every tree terminal. Sum over all ordinary sites on one shore of its original tree edge. On each whole seven-cycle the ordinary adjacency terms sum to zero. Every terminal contributes twice or zero except the chosen one. This proves the assertion. For a terminal p let \(w_p\) denote the sum of its two adjacent ordinary bits. If p is matched to q, its equation is
\[
                                 w_p=v_q .
\]

Take as active base sites the fragments carrying a nonzero bit of either kind. Suppose there are fewer than g of them, so their induced graph is a forest. At a leaf or isolated active fragment, at most one of its v bits can be nonzero, since each would require an active neighbor. In fact there can be none because every terminal has an ordinary neighbor off the seven-cycles, whose ordinary equation would fail. Therefore u is constant on each seven-cycle, by the equations at the ordinary sites and odd length. All the w bits are zero except possibly one, necessarily at a local terminal. Even after dropping the corresponding local edge the unsubdivided ordinary graph stays connected, as the edge was on a cycle. Thus all ordinary bits agree, so all w bits vanish. This fragment sends no nonzero bits to any other fragment, and is a planted support. Subtract its kernel vector and repeat on fewer active sites. This proves that below g active fragments there are only unions of planted supports, giving the minimum-weight assertions by the choice of g.

## 6. Small possible branch sets

Suppose a length-two subdivision as in §1 exists. Let x indicate its physical branch sites, and call a site faulty if \((Ax)_i=1\). There are at most two faults. Indeed all edges out of a branch are used as first steps except for at most two omitted incidences, and every used midpoint joins exactly two different branches. An adjacency of two branch sites must use the omitted incidence at each, so any such adjacency is the only one and both ends are faulty. We will actually rule out every nonzero x with at most two faults and no induced edge except possibly between those faults.

Let U consist of the base sites containing a nonzero bit or a fault, and call a fragment faulty if it contains a fault. In a healthy fragment every ordinary equation holds. Thus v vanishes at its tree terminals as in §5. Each copy of L there obeys the independent local table of §2. Each terminal, including each tree terminal, has at most one sign because a selected terminal has no selected ordinary neighbor. A sign forces its paired fragment into U. In fact \(w_p=1\) forces \(v_q=1\) by the healthy equation at p. When \(v_p=1\), either \(w_q=1\) or q is faulty.

Each healthy fragment of U has at least **three** signed terminals. If at most two, every leaf piece must have no selected site except possibly one piece with just its entrance selected. In that case all its two available signs are spent and all tree terminals have \(w=0\), forcing agreement of all leaf entrance bits, impossible since \(\ell\ge2\). With all leaf pieces empty, any nonempty set of marked internal tree vertices uses at least three outgoing tree edges since these vertices are trivalent and induce a forest. Each such edge has a signed tree terminal. This proves the claim.

With simple base, every healthy site of U therefore has degree at least three in its induced subgraph. For \(7\le |U|\le K\log n\) this contradicts the small-set conclusion of §4. For \(|U|<7\) the base girth gives a forest. With at most two faulty sites of U, a forest in which every other vertex has degree at least three has no such other vertex, by degree sum. Hence \(|U|\le2\) and all these fragments are faulty.

If there are two, each has just one fault. The syndrome is orthogonal to each planted support since A is symmetric. Thus neither fault can be at an ordinary site. In each fragment at most one v bit can be nonzero by simplicity and the absence of other sites of U. As in §5 this single v is impossible since all ordinary equations hold. If U is one fragment then v is likewise zero, by the absence of base loops and external faults.

It remains to check possibilities supported on the ordinary sites alone. In such a fragment the syndrome is precisely the cut of the selected sites in the two-step projection of §5. A row is odd exactly when one of its two ordinary neighbors is selected. Within each leaf of that projection the edge cuts of size at most two have as shores just the empty set, the whole leaf, the entrance or its complement. This is the second small [table check](check_adjacency_barrier.py), on \(2^{11}\) subsets. The whole leaf or the complement of the entrance would select an entire seven-cycle in the physical graph, impossible. Thus the selected sites would be confined to the trivalent joining tree, including its leaf entrances. Their induced graph in the projection is a forest with each selected site of full degree three before restriction. Any nonempty selection there has cut at least three, the last contradiction.

## 7. The large-support count

We show that the expected number of remaining candidate vectors tends to zero, after taking K sufficiently large for the fixed \(\ell\). Put \(m=\ell n,\ N_0=9m\). These count the leaf pieces and the local terminals, respectively. Use k for the total number of signs at **local** terminals in healthy fragments. Among healthy tree terminals, at most \(2d_1\) can have nonzero w since their mates must be selected tree terminals in the at most two faulty fragments. The bound of three signs gives
\[
                           k\ge3(|U|-2)-2d_1 .
\]

For fixed k the candidate assignments, without testing any local-terminal seam, number at most
\[
                        n^{O_\ell(1)} [z^k] f(z)^m .
\]
Choose the at most two faulty fragments and all their bits freely. Count the remaining leaf assignments by f, taking the constant term on the omitted pieces. The healthy tree-terminal v bits vanish, and we may specify up to \(2d_1\) nonzero w sites on their trees at polynomial cost. The equations for the bit differences across those tree edges determine the remaining internal ordinary bits from the known entrances. This enumeration needs no knowledge of the random pairing.

Away from faulty fragments every signed local terminal must pair with an opposite sign or with one of the at most \(2d_0\) local terminals in faulty fragments. Indeed the two seam equations interchange v and w. There must therefore be at least \(j=\lfloor(k-2d_0)/2\rfloor\) pairs of opposite healthy signs. Disregard the ranges with nonpositive j, already covered by §6. For a fixed assignment, choosing the \(k-2j=O_\ell(1)\) unused signed sites and pairing the rest gives probability at most
\[
              n^{O_\ell(1)}\,j!\frac{(N_0-2j-1)!!}{(N_0-1)!!}.
\]
This union bound needs no independence from the other connectivity or girth tests.

For \(z>0\) the enumeration in §2 gives
\[
             f(z)^2\le (1+2z^2)^9-z^2(1+2z^2)^8 .               \tag{4}
\]
Indeed after multiplying the difference by \((1+z)^2\) all coefficients are nonnegative. Put \(z^2=j/(N_0-2j)\). By (4),
\[
        [z^k] f(z)^m\le z^{-k}(1+2z^2)^{N_0/2}
                                        \exp(-j/18).
\]
Here \(m z^2/(2(1+2z^2))=j/18\), and replacing \(z^{-k}\) by \(z^{-2j}\) costs at most a polynomial.

The matching factor cancels the main term up to a polynomial. In detail, by factorial expansion and the elementary Stirling bounds, with \(p=j/N_0\),
\[
  j!\frac{(N_0-2j-1)!!}{(N_0-1)!!}
  =\frac{2^j\binom{N_0/2}{j}}{\binom{N_0}{j,j,N_0-2j}}
  \ \le\ n^{O_\ell(1)}p^j(1-2p)^{(N_0-2j)/2}
  = n^{O_\ell(1)} z^{2j}(1+2z^2)^{-N_0/2}.
\]
Thus at each k the expectation is at most \(n^{O_\ell(1)}\exp(-j/18)\). For \(|U|>K\log n\), K can be chosen so the sum over the at most \(N_0+1\) possible k tends to zero. All polynomial exponents here are independent of K.

Combining this with §4 leaves positive probability for simultaneous high base girth, the larger prescribed dyadic, connectivity, small-set sparsity and exclusion of every candidate. Finally choose \(\ell\) with \(12\ell-2\ge t\), then g, then n sufficiently large even. This proves §1. The [finite receipt](check_adjacency_barrier.txt) concerns the local graph and polynomial calculations. The existence argument for large n is written.
