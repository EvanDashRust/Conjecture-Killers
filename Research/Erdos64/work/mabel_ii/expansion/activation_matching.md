# A polynomial matching of widely separated physical adjustments

2 January 2027 UTC. We quantify [the simultaneous checkpoint argument](activation_parity.md) with a variable localized wave cost. The number of proposed hub sites can now grow as a power. A main difficulty is that arbitrarily many nearby hubs can leave no room to move a checkpoint in one direction. We let that direction also declare its gap saturated, and merge those gaps **after** the simplex calculation.

## 1. Result and genuine geometry

Use the hypotheses, path P, tested prices, active ears and support convention of [the fixed matching result](activation_parity.md#1-physical-conclusion). In particular an active realization has at most R sites and at most R edges of cost on each choice, enlarging R by a fixed factor as needed. Its anchors are true P sites and all adjustments inside the ear are private off P. Fix k and \(0<\eta<1/4\). Assume
\[
                    1+z+\tau_s=o(m),\qquad M=m/R^2\longrightarrow\infty.
\]
The latter condition holds eventually at bounded damage on any polynomial m using the fixed-power rank theorem, by choosing a sufficiently small *fixed* power for s.

If no path in this test permits k independent unit changes with the entire list within \([m-\eta m,m+\eta m]\), there is \(\delta>0\) depending only on k, the fixed local inputs and \(\eta\), such that one can choose
\[
              \boxed{\lfloor M^\delta\rfloor\text{ active ears
                          with all tips mutually at distance }
                                      \ge 10mM^{-1/4}\text{ along P}.}
\]
The open supports are disjoint including all their options. These are ears, not simultaneously chosen changes on P. The root obstruction holds in a full physical graph, with no upper degree bound.

By [the order and separation calculation](shared_anchor_matching.md#2-no-short-connection-between-two-open-supports), on a common pair of short bins a sublist of \(\Omega_\eta(M^\delta)\) already has opposite orders and mutual distances above \(\eta m/5\) between open supports off P, measured in the working graph. In particular these demands cannot all use one true high-degree vertex. At the same time [the single-hub test](shared_anchor_portal.md#1-result) still requires a separate linear incidence list at **some** P vertex. The two conclusions hold on the same price path.

## 2. Robust box choices

We work with ordinary edge coordinates from 0 to m. Put \(w=\lceil mM^{-1/4}\rceil\). All subsequently chosen small constants, including \(\delta<10^{-3}\), are fixed independently of m. Assume along a denying sequence there is no list of size \(\lfloor M^\delta\rfloor\) with separation \(10w\). Take a maximal such list without the count requirement. Let H be the set of all its tip sites together with 0 and m. Its order is at most \(2+2M^\delta\). Forbid all off-P supports of this initial list by adding them to a set Z, of initial order at most \(M^\delta R\). Each further active offer avoiding Z has at least one tip within \(10w\) of H, since its own span exceeds \(\eta m\).

Partition P into bins of at most w consecutive sites. For every ordered bin pair and each of the ordinary and active lists through R, test for a set of at most \(\lceil R M^{1/20}\rceil\) sites off P hitting every support joining these bins. Use full supports for the active list, and a single genuine path per ordinary offer. Include single chords as permitted in the ordinary test. They cannot be hit off P. Add one such hitting set to Z whenever possible, making these choices independently in the original graph.
There are \(O(M^{1/2})\) queries, so
\[
       R|Z|\ll R^2(M^\delta+M^{1/2+1/20})=o(m).
\]
Use the position graph J of [the sparse-loss argument](activation_parity.md#2-a-sparse-loss-off-the-path) avoiding this final Z. Write A for the positions incident to surviving active ears as well as the two original ends. Thus (1) there applies to every set of internal sites avoiding A. For every fixed \(\rho>0\), from any set of at least \(\rho m/2\) P sites we have \(c_\rho m\) vertex-disjoint paths in J to A of length at most some fixed K. We use this with \(\rho=\eta/100\), increasing K to at least two. Fix K before choosing \(\delta\). Even though J depends on \(\delta\), these constants can be fixed first by the uniformity of the preceding estimate on \(R|Z|\).
Every actual ear step used in this graph, including the chosen witnesses at A outside the two poles, has a bin pair that cannot be blocked at the cost in §2. Hence \(O_K(M^\delta)\) such requests can be implemented together with disjoint open supports if we allow motion of up to w in their tips. Indeed at each step all previously selected open supports together have order \(O_K(RM^\delta)<R M^{1/20}\) eventually. Use the unblocked bin pairs in the original working graph. No P edge step is covered by this assertion. These steps will disappear during the thinning.

## 3. Selecting all necessary sides simultaneously

Number the directions into consecutive H gaps from their two ends, q in total. Thus \(q=O(M^\delta)\). On the simplex \(u_i\ge0,\ \sum u_i=\rho m\), let \(I_i\) be the open interval of length \(u_i\) from its point of H into its gap, truncated at the opposite end. Write D for the closed union of these collars with H. Put
\[
                             B=m M^{-10\delta}.
\]
This is much larger than w, and \(qB=o(m)\). A gap of length l with directions i and j is saturated when
\[
                            u_i+u_j> l-100B .
\]
Call i available if \(u_i>0\) and either its gap is saturated, **or** there are at least \(\lceil m M^{-2\delta}\rceil\) disjoint paths in J of a common length at most K with the following properties.

1. The first point is in \(I_i\) at distance strictly greater than \(200B\) from both ends of \(I_i\).
2. Every later point is at distance strictly greater than \(200B\) from D.
3. The last point is in A and has an active witness avoiding Z ending within \(10w\) of an H site. A path of length zero is permitted.

Availability is an open condition on the simplex, using the strict inequalities and finiteness.
At each vector some direction is available. If any positive width faces a saturated gap this holds already. Otherwise all positive widths fit without overlap. The original P sites in D number at least \(\rho m-O(q)\). Use the disjoint paths of §2. Discard all those having a point within \(201B\) of any H site or collar endpoint, at cost \(O(qB)=o(m)\) paths by disjointness. Trim to the last D occurrence and retain the suffix from there. This gives the first two conditions. Its endpoint in A is far from H so by the maximal list the *other* tip of its surviving active witness is within \(10w\) of H. Pigeonholing the starting direction and length proves availability since \(q=O(M^\delta)\).

Use the [open simplex covering lemma](activation_parity.md#4-simultaneous-choice-of-collars) to take a vector with every direction available. Merge all saturated gaps, taking their connected components among H as the new root checkpoints. Their total internal length is at most
\[
                      \rho m+100qB=\rho m+o(m) .
\]
Enlarge each by \(20w\) at both ends within P. These disjoint root intervals cover every possible hub landing up to a further w displacement. An unsaturated gap still has at least \(100B-40w\) space beyond its two collars and these enlargements. There must be an unsaturated gap since \(\rho<1\). Ignore all directions in saturated gaps. The surviving ones are exactly the inward sides needed at each root. Every such direction has its own disjoint list as in §3. No disjointness between lists belonging to different directions was asserted.

## 4. Scales and tuples

Use
\[
 P_*=(K+2)^2+1,\quad F_*=100(K+4)^3,\qquad
   \alpha_j=100\delta F_*^j\quad(0\le j\le P_*).
\]
Take \(\delta>0\) so small that \(\alpha_{P_*}<1/10\) and the earlier restrictions hold. For any one tuple of at most \(K+1\) positions there is a consecutive pair of scales
\[
                       S=m M^{-\alpha_j},\qquad
                       E=m M^{-\alpha_{j+1}}
\]
such that no two coordinates have separation in \((E,S]\), by counting pairs. Here
\[
                            w\ll E\ll S\ll B
\]
with ratios tending to zero. Being within E is then an equivalence relation on the tuple, since \(2E<S\). Erase loops in this sequence of equivalence classes by taking the **last** representative of the initial class and continuing from its next position in the original tuple, again taking the last representative of that class, until the terminal class is reached. All retained coordinates have mutual separations above S. The first coordinate stays fixed by the clearance from D, and the last is the actual terminal of the tuple. At each ordinary step from a retained coordinate we have a true original J edge to within E of the next retained coordinate. It cannot have been a P edge since \(S-E>1\). There is an active ear at the final retained coordinate with landing near H as specified.

Treat the direction lists one at a time. After pigeonholing the scale pair and pattern of retained indices, each direction still has \(\gtrsim_K mM^{-2\delta}\) different tuples. For each direction keep one sublist in which each retained index has its own single coordinate interval of length at most \(S/100\), called its box, and use disjoint boxes across all directions.
To do so, first drop tuples hitting previous boxes enlarged by \(2mM^{-\alpha_0}\) at either side. This costs only \(O_K(qm M^{-\alpha_0})=o(mM^{-2\delta})\) tuples, since the original paths of this one direction are vertex-disjoint in J. Subdivide the coordinate line into intervals of length \(S/100\) with a possible shorter final one. For each retained index choose the most frequent interval, retaining that sublist before the next choice. At most \(K+1\) successive choices at cost \(O(M^{\alpha_j})\) leave at least
\[
                        m M^{-\beta},\qquad
                         \beta=(K+4)\alpha_j
\]
tuples, eventually. Boxes of different indices of this list are at distance at least \(0.98S\), since there is a tuple witnessing them together. The original margins of §3 are much larger than these box lengths. In particular each box except the initial one is disjoint from D even after extending it by \(S/10\), and avoids every merged root. The use of previous enlargements ensures all boxes may be extended by \(S/10\) at their **own** scales without collisions between lists.

## 5. Two usable departures per new checkpoint

In one such final list denote retained coordinates by \(x_0,\ldots,x_\ell\). Set
\[
                d_1=S/100,\qquad
                d_{i+1}=d_i M^{-2\beta}\quad(1\le i\le\ell).
\]
Then \(d_{\ell+1}/E\to\infty\) by the choice of \(F_*\). At each retained index the coordinates of different tuples are different integers. Construct the sublists **backwards**. Start with the full list \(\mathcal T_{\ell+1}\) and put \(\mathcal T_i\subseteq\mathcal T_{i+1}\) at each \(i=\ell,\ldots,1\).
Keep a tuple if on **each** side of its ith coordinate there are at least \(100\cdot2^K d_{i+1}\) tuples of the current list with that coordinate at distance between \(10E\) and \(d_i\). For the count split the line into bins of length \(d_i\). Only the first and last \(O_K(d_{i+1}+E)\) ranks within a bin can fail, by distinctness at this index. Thus each pruning loses at most
\[
                    O_K((m/d_i)d_{i+1})=O_K(m M^{-2\beta}).
\]
The initial sublist \(\mathcal T_1\) is nonempty. The loss is summed over K steps, not multiplied at every selection of the next tuple.

At the considered direction choose a tuple in \(\mathcal T_1\). Its first coordinate gives the root departure. For \(\ell>0\) its next coordinate defines a checkpoint at depth one. Otherwise use the final active offer to a root. At each checkpoint just defined at depth i from a tuple in \(\mathcal T_i\), take two further tuples of \(\mathcal T_{i+1}\) furnishing one departure on each side in the indicated distance range. If \(i<\ell\), send these alternatives toward the next coordinates of the chosen tuples and make those the next checkpoints. Ensure all new checkpoints at that depth in this direction have separation greater than \(10d_{i+1}\) from one another. Indeed each of fewer than \(2^K\) previous choices at that depth rules out at most \(20d_{i+1}+2\) candidates by the different values of their next coordinates. Otherwise, at \(i=\ell\), use the active offers toward roots.

This gives a fixed finite-depth directed system, with \(O_K(q)\) names in total. Each nonroot uses a joining interval of radius \(2E\), large enough for its incoming error \(E+w\) and small enough for both departures even after their w movements.
Each root uses its enlarged interval, which already covers all possible active arrival errors. An active alternative at depth zero cannot return to its own merged root. Indeed every point of its own root is at distance at most \(2\rho m+o(m)\) from this proposed departure whereas the actual active ear must have span above \(\eta m\) up to rounding. At positive depth no root equals the current name. All nonactive alternatives lead to a name at the next depth.

## 6. Completing the physical change

In the true order of the joining intervals, use one segment between each two consecutive names. Every endpoint has its unchanged choice and the indicated alternative. The two departure sites per segment appear in the required order even allowing w movement. At the roots this follows from the unused \(100B\) gap and from all noninitial boxes avoiding the whole original collars. Elsewhere this follows from the separation of the extended boxes and of the same-depth centers. In particular no new center cuts a root departure off from its own name.

Apply [the depth balance and endpoint assignment](activation_parity.md#6-why-some-activation-survives). Some active offer must be chosen. Realize all the requested offers sequentially by the robust bin choices at the end of §2. Use the resulting genuine paths, joining them in the individual checkpoint intervals. At a root containing many initial hub sites there are still just **two** incident ends at an internal name, one at either extreme. Hence one actual interval within that merged root suffices, even if its two arrivals land at two different original hubs. All joining intervals are disjoint. The retained pieces and the links form just one simple terminal path. The exterior marker if prescribed is untouched.
The lengths of the root neighborhoods sum to at most \(\rho m+o(m)\), and the sum of the root collar budgets is \(\rho m\). The sum of all further movement budgets, joining radii and bin errors is at most \(O_K(qm M^{-\alpha_0})=o(m)\). All off-P steps together cost \(O_K(qR)=o(m)\). Thus at least \(m-2\rho m-o(m)\) original edges remain and the upper cost is at most \(m+o(m)\) under every option. This gives a legal interval of width k in the prescribed band, the contradiction proving §1.

In particular the cost-based scale \(M=m/R^2\) can increase arbitrarily slowly. The exponent supplied by §4 may be extremely small. This estimate by itself neither gives a linear matching nor excludes the coexistence of one large matching and a separate collection incident to the same hub. See [finite controls](activation_check.py) and [receipt](activation_check.txt) for the simplex, spacing and parity operations.
