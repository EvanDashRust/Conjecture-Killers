# A vertex hitting set for the strict window or many small one-defect supports

31 December 2026 UTC. Written result using [the finite third-window theorem](third_window.md), [physical expansion from a boundary](physical_gap_boundary.md), [the protected three-port construction](three_port_buffer.md) and [the no-exception strand argument](clean_strands.md). All lengths are physical. No maximum degree is assumed. The constants have not been evaluated.

## 1. Statement

Use the strict window
\[
                {\cal W}=\{\ell:\ D/2<\ell<2D/3
                               \text{ for a power of two }D\}.
\]
A witness is a nonempty finite simple dyadic-free graph J of minimum degree at least two with at most one bivalent, together with a specified vertex z such that \(J-z\) has **no** cycle of length in \({\cal W}\). Its support is \(J-z\). An embedding of the support means an ordinary subgraph embedding. There is no added requirement on the outside ends of the edges incident with z. This convention allows use of the one-deletion test in the boundary theorem.

There are finite absolute \(B,C\) with the following property. Let G be finite, simple and dyadic-free, of order n, and let X meet all cycles in the window of length at most B. Let d count sites of degree below three. Let h be the size of any maximal packing in \(G-X\) of vertex-disjoint supports of witnesses of order at most B. Then
\[
                              n\le C(d+|X|+h).                   \tag{1}
\]
This is an alternative at arbitrary order. A witness gives an actual counterexample to Erdős–Gyárfás on at most \(2B-1\) sites by [the bivalent construction](terminal_comparison.md). In particular if the [one-defect order minimum](terminal_comparison.md) N exceeds B no allowance for h is needed.

The key point at the bivalent threshold is that the only connected three-bivalent graph left by the rank score is a triangle. Two marks in that triangle have a common neighbor. This will exclude every clean branch inside a two-contact piece, without passing a minimum through an identification of several old vertices.

## 2. The marked formulation and the bounded alternative

Call A a set of marks in a finite simple graph F, with at most one mark per site. Write \(d_A\) for the number of vertices with
\[
                         d_F(v)+{\bf1}_{v\in A}<3 .
\]
We prove there are absolute \(B_0,\epsilon>0\), with \(B_0\) integral, such that \(d_A>\epsilon |F|\) in every nonempty F satisfying the following conditions.

* F is dyadic-free and has no cycle in the window of length at most \(B_0\).
* There is no simple path between distinct A sites of length \(p-2\) for any power of two \(4\le p\le B_0\).
* No witness of order at most \(B_0\) has its support embedded in F.

This marked statement has no degree bound. To negate it we could use a sequence with cutoff \(B_i\to\infty\) and \(d_A=o(|F|)\). Define the loss on a nonempty induced region U by counting each of its sites once if it is among the \(d_A\) sites or if it has a neighbor in \(F-U\). Write this count as \(b(U)\).

Let \(C_0\ge1\) be a constant in [the all-length window bound](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere), and put \(\rho=1/(2C_0)\). Let \(C_1\ge1\) be the coefficient in [physical expansion from a boundary](physical_gap_boundary.md) at rate \(\rho\). Take \(0<\beta<1/(8C_1)\). We will fix \(0<\alpha\le\beta\) small enough in §4, before any sequence limit. Put
\[
                  f(s)=\alpha+\frac{\beta}{1+\log s}.
\]
Take a nonempty H of least order m among induced subgraphs of F with \(b(H)\le m f(m)\). Such a piece exists eventually. Let E count the exposed sites in H as a set, so \(|E|=b(H)\).

We claim \(m\to\infty\). Otherwise, along a subsequence, the cutoff exceeds \(4m+10\). Adjoin a single new vertex z to H, with an edge to every A site there. This graph L is simple and dyadic-free by the two first tests. If \(E=\varnothing\), it is a forbidden witness when there are at least two marks. With fewer marks, H itself is a forbidden witness using any distinguished site. In both cases deletion of the distinguished site leaves a subgraph of H and thus no window cycle.

For nonempty E apply the boundary theorem to L with boundary \(E\cup\{z\}\). The order test (T) is satisfied since the support after any one deletion in that test would be a subgraph of H, and hence would satisfy the window condition of our witnesses. A comparison with no deletion allowed to embed would also give one after a deletion. For (G) take any nonempty U with all its sites and neighbors off this boundary. In the graph induced by U and its neighbors, sites of U have degree at least three. It is a subgraph of H, missing the entire window. Thus \(|U|\le C_0|\partial_L U|\), which gives the strict expansion at rate \(\rho\). The boundary theorem gives
\[
                  m+1\le C_1(|E|+1)\le2C_1 m f(m)<m,
\]
a contradiction. This use of the theorem is on a bounded-order auxiliary graph only.

## 3. Expansion and a bounded palette

At a nonempty subset U of H with \(u\le m/2\) sites and k exterior neighbors in H, if \(k<u/2\), compare \(U\cup\partial_H U\) and \(H-U\) to the minimum. At most two copies of each of the k sites can be newly charged. Therefore
\[
                    2k>u(f(3m/4)-f(m)).
\]
In particular with \(t=(1+\log m)^4\) the expansion of H is at least \(1/t\) eventually.

For any fixed integer \(P_0\ge2\), there is an induced graph \(J=H-Q\), with \(|Q|\le t^{83}\) and expansion at least \(1/(2t)\), in which one common odd prime divides every link length at most \(P_0\). A robust site of J stays in the component of order greater than \(|J|/2\) after deletion of any at most two **other** sites. A link joins two distinct robust sites and is either a direct edge, or a passage inside one connected set of at most \(4t\) other sites with no further exterior neighbor. The endpoints are the only allowed robust-site visits for the links used here.

Here are the parameter details for this version of [the short-link proof](short_link_divisor.md). All size and routing estimates of [the buffer selection](expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports) and [two separate triples](three_port_buffer.md#2-three-short-escapes-with-multiplicity-at-a-pole) hold with this t. They use \(\log m=o(t)\) for the diameters, and \(t^{300}=o(m)\) for the prunings. If every such J fails, apply the adaptive selection of that proof with \(Q_0=\lceil t^{13}\rceil\) as the bound on support size, first dyadic target above \(10^9 P_0^6 Q_0^2\), and a fixed number of chains sufficient for a homogeneous set of \(2d\) for \(d^2\) colors at each power of two \(d\le 2P_0\). Use the first \(10^5P_0^3 Q_0\) supports per chain and call a length frequent at \(1000P_0 Q_0\) occurrences. Whenever the current frequent gcd has an odd prime divisor choose a currently available length avoiding that divisor, hence not yet frequent. This reaches a power-of-two gcd within the budget, starting with arbitrary choices before the first frequent value. Fill remaining places arbitrarily.

Each of the selected frequent lengths p supplies at least \(300P_0 Q_0\) independent increments \(2p\) by [disjoint triple selection](three_port_buffer.md#5-matching-at-linear-cost). Within each chain take one such increment h and reserve h copies of each selected increment. They realize every multiple of that chain's gcd modulo h at costs bounded in terms of \(P_0\) alone. Using the remaining copies of h gives, from a bounded starting adjustment, all changes through \(16d Q_0\) that are multiples of d, where d is the maximum of the chain gcds. Each gcd divides d. The initial lengths cost at most \(10^5P_0^3 Q_0(2Q_0+2)\) and the previous construction and directed connector budgets now apply verbatim. In the [alternating cyclic order](short_link_divisor.md#3-phase-and-a-single-actual-cycle) the common directed residues occur exactly d times each way, so the held length and target agree modulo d. This gives a true dyadic as in that proof. The number of chains is fixed here, so the extra protected sizes still satisfy the same power bounds in t.

Let R be the robust set and \(r=|R|\). Use [the maximal small sides](pocket_torso.md#2-separate-all-small-sides-at-once) W of J. These are the maximal connected nonempty sets of at most half the order with at most two exterior sites. They have at most \(4t\) sites by expansion, are disjoint and nonadjacent, and together cover exactly \(J-R\). In particular \(r=\Omega(m/t)\). Indeed if \(r<m/4\), some union of the sides has size between \(m/4\) and \(|J|/2\) and all its exterior sites in R. There are no edges within R by the palette test at one. The simple graph on R using each distinct exterior pair of a side as an edge has minimum degree at least three. Otherwise deleting all at most two neighbors of a site in that graph would separate it from another surviving robust site.

## 4. The charge on dirty sides

Fix \(S\ge64\) large enough that
\[
           \frac{\beta s}{2(1+\log(s^2+3s))}\ge4
                            \qquad (s\ge S).
\]
Use the palette with \(P_0=S+2\). Let \(C_2\ge1\) bound the number of edges per vertex of a simple dyadic-free graph, by [Liu and Montgomery](https://arxiv.org/abs/2010.15802). Fix
\[
       A_0=2+(C_2+1)(1+\lceil\log_2(S+2)\rceil),\qquad
       0<\alpha<\min\{\beta,\ 1/(100SA_0)\}.
\]
These are fixed in this order. Conditions on powers, short cycles and witnesses involving a bounded number of vertices hold eventually at every use below.

We repeatedly use this projection. A collection of paths of one fixed power length \(p\ge2\) between distinct sites of a set Y, mutually disjoint internally and missing Y internally, has size at most \(C_2|Y|\). Two on one pair give length \(2p\), and a projected dyadic in the resulting simple graph lifts with multiplier p. In particular the number of W containing a vertex with two neighbors in Q is \(O(|Q|)\) by projection at two, choosing just one per W. Set these W aside. No bound on the degrees of Q has been used.

Put \(s=|W|\), \(e_W=|E\cap W|\). Except for sides of total size \(o(r)\), every W with \(s\ge S\) satisfies
\[
                          e_W\ge s f(m)+1/2.                      \tag{2}
\]
The argument is a grouping of lost labels as in [direct star extraction](direct_star_cutoff.md#the-number-of-copies-pays-for-all-their-boundary-labels). For any list of W take their union together with all their exterior sites in R and Q, obtaining V. For a list of b sides the total number of added sites is at most \(2b+q'\), with \(q'\) the number of different Q sites needed. All F stars of sites of the W outside E are now intact. Thus \(b(V)\le\sum e_W+2b+q'\), using the exposure function from §2.

For \(S\le s<h_0=\lfloor\sqrt{\log m}\rfloor\), there cannot be s violations of (2) of size s with the same set of Q neighbors. Indeed \(q'\le s\) by the first projection. Then \(s^2\le |V|\le s^2+3s<m\), and
\[
            b(V)\le s^2 f(m)+3.5s < |V|f(|V|).
\]
We used \(f(|V|)-f(m)\ge\beta/(2(1+\log(s^2+3s)))\), valid uniformly. The total number of exceptions in this range is at most \(h_0^2(1+|Q|)^{h_0}=m^{o(1)}\). For \(s\ge h_0\), take \(\lceil t^{84}\rceil\) violating sides if possible. We have \(q'\le |Q|\le b\), \(|V|\le 10t^{85}\), and
\[
                       h_0(f(10t^{85})-f(m))\longrightarrow\infty.
\]
The same comparison gives a contradiction since the total size of the sides is at least \(b h_0\). All these exceptional counts cost \(o(r)\) even after multiplying by \(4t\). A side of size below S with \(e_W\ge1\) satisfies (2) directly for large m by the choice of \(\alpha\).

Keep the sides satisfying (2) in a charged list. All still uncharged, nonexceptional sides have \(s<S,\ e_W=0\). Call them clean. For their **interior sites** only, a new mark means having a neighbor in Q. Retain the original A marks too. Every clean interior site now has degree at least three counting its J incidences and the marks. Each has at most one new mark. We next check that there is no double mark, and that these marks act as common-apex contacts where needed.

## 5. Simultaneous marks inside a small side

The following additional exclusions cost \(O_S(|Q|)\) clean sides, transferred to the exceptions. Within any remaining clean W, identifying all Q ends incident from W and the formal ends of all old marks there to a common fresh point gives a simple dyadic-free graph, using **just W** as the base. Indeed any double edge or new dyadic through this point opens at a power price \(2\le p\le S+2\).

* Two old marks are impossible by the A test, and an ordinary vertex never had two old marks.
* Two new marks give an actual Q-to-Q path, including the duplicate case. A common Q endpoint would give an old dyadic or a repeated actual incidence, impossible. Project at price p on Q.
* One new and one old give a path of length \(p-1\) in H from a Q site to an A site of W. For each Q site there is at most one such W at this price. Two would give a prohibited \(2p-2\) path between distinct old marks by using that Q site once.

Choose just one failure per W throughout. Thus the price projections use disjoint interiors, and the mixed test never tries to represent an artificial joining edge in a physical cycle.

Call a robust site bad if it has two distinct marked neighbors in the remaining clean interiors, with either kind of mark. The number of bad sites is \(O_S(|Q|)\). Two old marks already violate the A test. To each bad site assign a witnessing pair. Any one of the chosen neighbors can occur in the tests for at most two robust sites, since it belongs to a single side with at most two exterior J sites. Hence a fixed positive fraction of the tests can be selected with mutually disjoint chosen neighbors. Their paths through their distinct robust centers are now vertex-disjoint, and miss Q. For two new marks append the two Q edges and project at four, the same Q end giving a square. For a mixed pair the Q-to-A path has length three, so a repeated Q end gives length six between distinct marks. This proves the count. At every other robust site, called good, there is at most one marked neighbor in all the clean interiors together.

There is also a count for all clean W with **one exterior site** in J, and separately for all with both exterior sites bad. In the first count take \(Y=Q\cup R\), in the second take Q together with the bad sites only. Fold every incident end in Y at W, and all the formal ends of its A marks, to a common fresh site. All W vertices retain full degrees if there are no duplicates. If the resulting simple graph is dyadic-free, prune the new site if a leaf. What remains has minimum degree two with at most one bivalent, giving the forbidden witness supported on W, or on a subset of W in the leaf case by choosing any distinguished vertex. W has no window cycle by the size cutoff. Thus a duplicate or dyadic gives a power opening as in the preceding argument. It cannot be two A marks. Two true Y ends project at their common price, and one Y end and one A mark cost at most one per Y end at each price by doubling. Here a Y end used in doubling lies in H and might have been a marked vertex itself, which is permitted as an internal vertex on a prohibited A path. Therefore the count of one-site sides is at most \(A_0(r+|Q|)\). There are \(O_S(|Q|)=o(r)\) clean sides with both exterior sites bad, transferred to the exceptions.

## 6. Through pieces at the good poles

Take a clean W with two exterior sites \(x,y\) at least one of which is good. Let P consist of W, these sites, and all J edges meeting W. There is no hanging piece off its x,y through core. Otherwise by the block tree one obtains a nonempty connected U off that core with only one neighbor v on it. The neighbor cannot be x or y. Indeed W is connected and contains a site on an x,y path, so an attachment solely at an end would disconnect W. Thus \(U\cup\{v\}\subseteq W\). All its sites in U have full degree when their marks are counted.

If at least three marks lie in U, restore them to a fresh apex on \(U\cup\{v\}\). The test in §5 within W guarantees simplicity and dyadic avoidance. Prune v if a leaf. This gives a forbidden witness having at most one bivalent and with a physical base in W. If at most two marks lie in U, use the unaugmented graph on \(U\cup\{v\}\). All U degrees are at least two, and at most two are bivalent before pruning. Prune v if a leaf and continue pruning leaves. A cycle survives since only v could originally be a leaf. This leaves a connected graph of minimum degree two with at most three bivalents. At most one of the final bivalents can fail to have been an originally marked bivalent of U. Indeed the pruning follows a single path until an endpoint of degree at least three loses one, or v was initially the only possible further bivalent. By [the finite theorem](third_window.md#1-finite-theorem) only a triangle is possible. Its two surviving marked sites have a common neighbor inside W, excluded by §5.

Thus P consists entirely of the x,y through core, and its completion by the pole edge is 2-connected. Its internal bivalents carry marks. Their only possible two-edge paths to one another are through the single possible bad endpoint. Every x,y passage in P has length at most \(S+1\), and hence every length is divisible by the same odd prime by §3.

We record why this weaker two-edge test still permits the [zero-exception strand argument](clean_strands.md#decomposition-and-clean-pieces). In a simple through graph P with no square or octagon, let one original pole be allowed as a common neighbor of internal bivalents, with every other common neighbor prohibited. Suppose all through prices agree modulo \(g>2\). Root the reduced SPQR decomposition at the added pole edge. Each appearance of the permitted pole in a child is as a pole of that child, since an internal vertex has no incidence outside its child. At a deepest nonseries node the real links are paths of lengths at most three, since three successive internal bivalents are prohibited. Stretches, the links of length two or three, meet only possibly at the permitted pole. A parallel node cannot have two equal stretches because they would also meet at their other pole. Two different lengths cannot agree modulo g, and bare edges do not repeat. At a rigid node the [band argument](clean_strands.md#decomposition-and-clean-pieces) uses only the matching condition **at vertices other than its poles**. The internal links in every connected band are stretched by \(2w=0\bmod g\) and thus form a single rung. All other links touching this rung are bare, including those at original polar ends. Each local completion is \(K_4\). Comparing the two entries in the first band forces the rung to have length three and \(g=3\), so every rung has length three. One band gives a square, two successive bands an octagon. This excludes a deepest nonseries node and leaves only a path of at most three edges. There is no need for a six-edge test through the possible bad endpoint.

Applying this to P gives a path of exactly three edges, since its length is divisible by an odd prime and its interior is nonempty. Each endpoint therefore sees a marked neighbor in W. At most one such clean side touches any good endpoint.

## 7. The contradiction and the transfer

Let j be the number of charged sides. Apart from exceptions of total size \(o(r)\), the uncharged sides have total size at most
\[
                          S\bigl(r+A_0(r+|Q|)\bigr).
\]
Indeed every two-site side still counted has at least one good endpoint, and the one-site bound is in §5. Adding (2) over the charged sides and using \(|E|\le m f(m)\) yields
\[
                 j/2\le f(m)\big((1+S+SA_0)r+o(r)\big).
\]
This is less than \(r/4\) eventually by the choice of \(\alpha\). But each of \(r-o(r)\) good robust vertices needs at least three distinct neighbors in the graph on R, and at most one comes from a clean side. Each charged or exceptional side can pay at most two endpoints, and there are \(o(r)\) exceptions. Thus \(j\ge r-o(r)\), impossible. This proves the marked formulation for some fixed \(B_0,\epsilon\).

To prove (1), set \(B\ge B_0+2\). If necessary use a contrary sequence with \(d+|X|+h=o(n)\), and enlarge X to Y by the supports of a maximal packing in (1). Then \(|Y|=o(n)\) and no such support embeds off Y. Augment Y further by the vertices of original degree above a fixed threshold D chosen with \(D|\{v:d_G(v)>D\}|\le\eta n\). Such a D bounded in terms of any fixed \(\eta>0\) exists by [summing dyadic thresholds](marked_girth_density.md#4-passing-to-arbitrary-degrees). Hence \(D|Y|\le\eta n+o(n)\).

For every power \(2\le p\le B_0\) take a maximal family of paths of length p between distinct Y vertices, internally disjoint off Y. All interiors together use at most \(C_3 |Y|\) sites, say T, with \(C_3\) fixed in terms of the previous thresholds and \(C_2\), by the same projection. In \(F=G-(Y\cup T)\) mark all sites with an original incidence to Y. Such an incidence is unique by the length-two test. A path between two distinct marks of length \(p-2\) with \(4\le p\le B_0\) a power would close at the common true endpoint or contradict maximality at two different endpoints. Thus F satisfies the three conditions of §2. A site originally full and losing no incidence to T is full counting its mark. Since every T site has degree at most D before deletion,
\[
                d_A\le d+D|T|\le C_3\eta n+o(n),\qquad
                |F|\ge (1-(C_3+1)\eta)n-o(n).
\]
Choose \(\eta\) small against \(\epsilon,C_3\), a contradiction. Bounded orders with zero on the right of (1) are also impossible by the marked formulation with no marks. This finishes (1).

The order of parameters matters. In particular D is chosen **after** the bounded cutoff, which is why the high-incidence pruning in §§4–6 cannot simply be replaced by a factor D. Only the A-to-A tests in the original graph near the last display use the labels of Y. The large-order part of the proof does not identify two different such labels on a physical cycle.
