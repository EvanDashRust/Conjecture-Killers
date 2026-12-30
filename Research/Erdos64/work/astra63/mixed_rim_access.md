# Large-degree access is compulsory from the same maximizing rim

30 December 2026 UTC. Written strengthening of [the neighborhood concentration result](circumference_concentration.md). The higher incidence is now reached from **distinct sites on one specified rim**. This removes the fixed circuit-cost hypothesis of the earlier [route access theorem](high_route_access.md) in the qualified top-opening setting here. No raw interval test or degree condition is imposed.

## 1. The escape

Use an actual rigid opening G of a derivation strictly below the one-defect comparison N, with a circuit of length at least \(cM\) for fixed \(c>0\), M the maximum opened logical circumference across the derivation. Assume G is proper, enclosed, or at an excess-bounded root as in [clipped routes](clipped_routes.md#1-scope). Let C be **any** [maximum mixed-score circuit](mixed_score_ladders.md#1-mixed-score-and-statement) with the indicated coefficient for c, and put \(A=V(C)\), \(m=|A|=\Theta(M)\).

Let \(\mu(A,Y)\) be the maximum number of paths from distinct sites of A to Y, vertex-disjoint except for possible repetition of their **last sites** in Y. Use trivial paths at \(A\cap Y\), and trim at first Y visits. All paths are in the actual opening without the marker. Write \(Y_D=\{v:d_G(v)>D\}\) using logical degree.

On any proposed sequence with \(M\to\infty\),
\[
          \boxed{\displaystyle
       \lim_{D\to\infty}\limsup_i \mu(A_i,Y_{i,D})/m_i>0 .}       \tag{1}
\]
Thus, on a subsequence, there are linearly many such paths to sites of uniformly diverging degree. One can keep the interiors off C. On restriction to a subsequence we have at least one of these two alternatives, with linear counts on the M scale.

* The targets can be required **distinct**, including possibly trivial access on C.
* They can all be taken from a set of \(o(M)\) actual sites, each receiving a uniformly diverging number of paths. The receiving sites can all be taken on C or all off C. In this case the arms are proper off C apart from their tips, even when the final tips are on C.

Indeed from (1) take thresholds going to infinity slowly along a subsequence. Trim the paths to start at their last C visit before the terminal, taking trivial paths separately. Starts of the nontrivial paths stay distinct, outside the chosen high target set. If linearly many targets are in use we can keep one path each. Otherwise discard trivial paths and any actual C edges (at most two per target). Retain a positive fraction with the same on-rim status and drop all targets of multiplicity below a sufficiently slowly growing threshold. This gives the alternatives. There is no uniform price or length claim yet for these approaches.

## 2. A second cut charges a rim partition by access, not incident degree

Here is the finite tile observation. Partition A into p consecutive nonempty **vertex classes** of at most B sites each, \(p\ge3\). Delete the C edges temporarily. Let S hit every path linking different classes with interior off A, allowing also deletions on A. Then
\[
                           M\le C_2(p+\mu(A,S)+B) .             \tag{2}
\]
The constant can depend on c and the fixed enclosure data. Neither the total size of S nor its individual degrees enter.

In the graph without C edges take a vertex cut X of size at most \(\mu(A,S)\), disjoint from S, separating \(A-S\) from S. Give every vertex outside S capacity one, including the starts, and give vertices of S unlimited receiving capacity. The integral flow and cut comparison gives X. Also \(|A\cap S|\le\mu(A,S)\) by trivial paths.

In the graph without rim edges and without S, each component meeting surviving rim sites sees just one class. Within it keep every component after removal of X that meets a remaining rim site. Restore its edges to X **including their endpoints in X**. Each of these latter endpoints is assignable to just this one class by its component before removing X. In particular an X site on C assigned this way lies in the correct class. Every site in the kept components has its entire nonrim star back, since no such component has an edge to S. There is no need to keep other incidences at X.

Now put back each class path on C including its X and S sites. This yields connected disjoint logical pieces, since all restored parts touch their assigned class path. Omit singleton pieces, using no attachments assigned to a singleton. Outside the class breaks and the marker, only sites of X or \(A\cap S\) can have lost incidences on the retained pieces. Thus the total site charge is at most \(2p+2+2\mu(A,S)\). There are p uncovered logical edges. Apply [linear spans](linear_rim_spans.md#1-statement) at \(m=\Theta(M)\), proving (2).

## 3. Consequences of failure

Assume that the left side of (1) is zero. Thus for every \(\epsilon>0\) some fixed D suffices eventually for \(\mu(A,Y_D)\le\epsilon m\). Then
\[
 \begin{split}
       |S|=o(m)&\quad\Longrightarrow\quad \mu(A,S)=o(m),\\
       |S|\le\alpha m&\quad\Longrightarrow\quad
                 \mu(A,S)\le\beta(\alpha)m+o(m),\qquad
                            \beta(\alpha)\longrightarrow0 .
 \end{split}                                                    \tag{3}
\]
Indeed those paths ending at degree at most D cost at most \((D+1)|S|\). Among the others trim at first visits to \(Y_D\). They are still disjoint up to shared final sites. This proves (3) by first fixing D and then reducing the input fraction.

**Bounded balls at ordinary rim roots.** At a uniform C site all original degrees in any fixed-radius ball are tight. At radius zero this follows from the trivial paths to high sites. If it holds through radius r, first discard arbitrarily few roots to bound their r-ball degrees by a fixed K. For remaining roots seeing a vertex of degree above \(D>K\) one step farther choose an approach of length \(r+1\) to such a site. All sites before the last have degree at most K. Every one of those sites can occur on only boundedly many chosen approaches by counting back to a root with that bound. A greedy selection therefore retains a fixed fraction private except at the high tips. Let D tend to infinity to get the induction. In particular every set of \(o(m)\) sites has only \(o(m)\) roots within fixed graph distance. For the quantitative small-fraction version first limit the size of doubled balls, then reduce the site fraction. A retained root seeing a given site sees all other such nearby roots in its own doubled ball.

**A bank on two arcs.** Use \(B=\lfloor\xi M\rfloor\) with \(\xi>0\) sufficiently small for (2), and \(p=\lceil m/B\rceil\) classes divided as evenly as possible. Then a positive fraction of m disjoint C-ears go between different classes. Indeed if their maximum number were \(o(m)\), vertex Menger in the graph without C edges gives an \(o(m)\)-site separator for every pair of classes. Any packing between one pair can be trimmed to subpaths between successive visits to different classes. Thus its size is no greater than the original maximum. The union of the bounded number of separators hits all crossings. This contradicts (2) and (3). By taking a single pair and discarding tips too near class ends we can require fixed positive fractional cyclic span.

## 4. Tight logical lengths of all disjoint ears

Let \(a(d)\) be the maximum number of disjoint C-ears with at least d logical edges and at least one nonbare slot. For every \(d\to\infty\) we have \(a(d)=o(m)\). Use the [off-rim cut and middle test](mixed_rim_localization.md#2-a-cut-for-cost-ladders-without-bounded-degree) at \(H=d\). Apart from \(o(m)\) losses each of the surviving rungs lies internally in a different off-C component E after deleting \(o(m)\) sites S. As proved there, E must touch S. Instead of counting the degree sum of S, use a path from one of the matched tips through E to a first S contact. This gives distinct starts and private interiors, so (3) suffices.

Now suppose there are \(\delta m\) disjoint bare C-ears of diverging minimum length. Take fixed D with \(\mu(A,Y_D)\le\delta m/8\). Separate \(A-Y_D\) from \(Y_D\) by at most that many sites outside \(Y_D\), using the vertex cut in §2 now on G itself. Denote the cut by X, adding both marker ends if outside \(Y_D\). Let F be the union of components of \(G-(X\cup Y_D)\) containing surviving A sites. Thus
\[
                  \partial_G F\subseteq X,\qquad
                     d_G(v)\le D\quad(v\in F\cup X).            \tag{4}
\]
Only \(|X|\) original ears can hit X, and only \(\mu(A,Y_D)\) can hit \(Y_D\), by their disjoint approaches. At least \(\delta m/2\) therefore lie wholly in F.

Use [common prefixes](unequal_prefixes.md) within F, taking prefix length h tending to infinity at most half the shortest retained length and \(d=\lfloor\theta h\rfloor\) for a sufficiently small fixed \(\theta>0\) depending on D. The terminals in F are precisely the surviving rim sites in F. The entire first section there requires only that the paths start and end on the terminal set and otherwise miss it. The output paths still have their two distinct C tips and interiors off the entire C, since only sites of F were used, with length at least d. Thus the marked cut there costs at most \(200h a(d)=o(hm)\). The bare-core count uses also the exterior losses at F. Every such loss and every one-joint component reaching outside F costs at most one of the at most \(D|X|\) incidences by (4), with the same factor two for joints allowed in the original argument. The marker ends are outside F. With k retained ears this gives
\[
           k(h-d)\le O(D)\big(m+kd+h a(d)+1\big).
\]
Absorb \(kd\) on choosing \(\theta\), and divide by h. This contradicts \(k\ge\delta m/2\).

This proves that every collection of disjoint C-ears with diverging minimum logical length has sublinear size. In particular for any fixed tolerance there is a fixed logical length bound such that the longer C-ears have maximum packing size below that tolerance times m, eventually. Otherwise successive counterexamples would give a contrary sequence. The bank in §3 can therefore be retained at positive density and bounded logical length.

## 5. A region with small boundary and bounded approaches

We spell out the cutoff order to avoid a factor D multiplying the boundary in the final estimate. Fix a small \(\alpha>0\). Use a fixed D with \(\mu(A,Y_D)\le\alpha m\) eventually, and take X as in (4). Take F as in (4). In **this F** use as marks the sites at intrinsic F-distance at least r from \(A\cap F\). A path between two different sites of \(A\cap F\), otherwise off that set and visiting a mark, gives an actual C-ear of at least r logical edges. Thus choose r sufficiently large but fixed that a packing of these paths has at most \(\alpha m\) members. Add to X a [marked-path transversal](https://arxiv.org/pdf/2009.12230v2#page=3) of size at most \(2\alpha m\). Call the graph before this last deletion \(F_0\), and recompute F afterwards. Then \(|X|\le3\alpha m+2\) and (4) still holds.

In F take the return core Q on surviving A. Its hanging components each have a single joint on Q and an edge to X, by 3-connectivity and (4). Any linkage in Q from surviving A to distinct such joints extends along separate hanging components to X. It gives paths private except at X. Thus by (3) and the [joint-cut observation](high_route_access.md#a-cut-around-joints-and-two-contact-sets) a further cut W in Q of size at most \(\mu(A,X)\) separates every joint from surviving A. Let U be the union of components still meeting A in \(F-W\). Then \(U\subseteq Q\), since every excursion off Q has to pass through a joint, and every path to the first joint can be taken in Q.

Take the induced logical graph on
\[
                              U^+=U\cup\partial_G U .
\]
Mark just its outer boundary \(\partial_G U\). This boundary lies in \(X\cup W\). Its size plus the count of C sites missing from U is
\[
                     O\big(\alpha m+\mu(A,X)+1\big)
                             =o_{\alpha\downarrow0}(m)+o(m).
\]
Every U site retains its whole star. All \(U^+\) vertices have degree at most D in G. Moreover each can be assigned to a rim vertex by a path of length at most \(r+1\) all of whose sites have original degree at most D. Indeed every Q vertex lies either on A or on a proper passage between surviving A sites in F. This passage misses the transversal, with no other \(F_0\) rim site internally, so the vertex is within distance r of \(A\cap F_0\) in \(F_0\). A boundary site takes one further step. Assign rim sites to themselves. These assignments have bounded multiplicity, giving \(|U^+|=O_{\alpha,D,r}(m)\). Bounded degree on the approaches, including their last sites, is needed for this assertion. It is why the distance for the transversal was measured in \(F_0\). The sites of an approach need not all be in U.

## 6. Local transfer and the contradiction

Color the arc classes of §3 separately, and take a uniform C root with the compactified prices, oriented lines and region flags as in [the price barrier](mixed_price_barrier.md). Use a sequence of tolerances in §5 tending to zero. There are boundedly many colors, so take them fixed by subselection. Tight balls from §3 give a locally finite limit with the full transport between line sites and the three-neighbor property for nonempty finite sets. A positive probability event E shows at least two line colors by the bank of bounded logical crossings in §4.

Here are the precise changes to [the integrable-degree proof](circumference_concentration.md#3-two-colors-and-the-price-barrier). We do **not** have its global degree condition.

1. For [the no-hanging conclusion](mixed_rim_localization.md#4-localization-and-visible-paths) the regions U have all the required facts. Their orders are \(O_\alpha(m)\), their outside boundaries and missed rim sites have arbitrarily small fractions, and they lie at bounded distance from the line for each tolerance. Every fixed-radius ball at the uniform root is contained with probability tending to one as the tolerance decreases by §3. A component off the finite-passage core would be infinite and would charge its joint to the outside boundary. Boundary intensity is at most the finite limiting normalized count by truncation. Thus all visible edges lie on finite passages or lines.
2. All prices are finite on E, with finite mean outgoing line maximum. Indeed the bounded-length conflict thinning in [the barrier](mixed_price_barrier.md#2-finite-monochromatic-ladders) uses the fixed-ball tightness at the proposed sources, and the exceptional tips with their fixed neighborhoods cost negligible **rim roots** by §3. The two-rail argument there uses only the degree-independent estimate for rungs with a nonbare slot.
3. For conditional fragmentation, take \(U^+\) with the marks of §5. Its bound D is fixed at this tolerance. The [fixed-cap fragmentation](finite_component_lines.md#2-fragmentation-at-a-fixed-true-cap) charges \(6A_0+1\) per mark with absolute bare-loss constant \(A_0\), independently of D and the eventual fixed price cutoff. Thus the required mark count can be prescribed before choosing D. Use the assigned roots of §5, accepting by an approximation to E at each assigned root in the **original** graph. Those missing from U can simply be flagged at the rim. The coefficient of their number in the final cost is absolute.

For the classifier disagreement estimate, roots assigned to ends of an edge in \(U^+\) are connected by a path of length at most \(2r+3\) consisting of original vertices of degree at most D. This test has a bounded number of possible targets in either direction. By line-site transport the probability of a classifier disagreement at such roots is bounded by a fixed constant times the approximation error in the limit. This is sufficient, along with bounded assignment multiplicity, for the \(o(m)\) disagreement-edge cost of [conditional localization](finite_component_lines.md#3-localizing-on-the-invariant-event). Choose the fixed slot cap large using finiteness on E in the original radius-\((r+2)\) ball, then take the classifier error sufficiently small. No ball-order estimate beyond local finiteness is required in that price test. These approximations and their flags transfer along the same slow diagonal there. Flags of small density have vanishing visibility in any fixed radius by §3.

Consequently [the end and lift proof](finite_component_lines.md#4-ends-clear-components-and-lifting) gives exactly one visible line on E. This contradicts its definition and proves (1).

## 7. Consequences and scope

The obstruction is stronger than incident mass alone. A large neighborhood behind very few compulsory sites need not give the required \(\mu\). Conversely if the arms share their final sites we cannot take two through such a site while assuming the rim still passes through it independently. Finiteness of individual slots in §6 was proved only on the contrary hypothesis.

See [finite controls](check_mixed_rim_access.py) and [receipt](check_mixed_rim_access.txt) on the two cuts and on the assignment estimates, also [joint-cut tests](check_high_route.py). No limiting argument is mechanically certified here.
