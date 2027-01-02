# Dispersing the last arrival without assuming a degree bound

2 January 2027 UTC. Continue the [ordered-list selection](activation_screen.md). We need offers that can be made simultaneously after a parity assignment. Their most important feature is that a seemingly ordinary contact with a repeated vertex can serve as the **last** alternative in the assignment. It carries a reserve of unused contacts, even after other changes are made on the opposite rail.

## 1. Uniform counts and order of choices

Use all hypotheses and conventions of [§1 there](activation_screen.md#1-hypotheses-throughout-the-argument). Put \(\rho=\eta/1000\). Given sites Z off P, let J have the original positions, P steps and links through R internally missing Z. Write M for the P ends and the positions incident to active ears through R whose whole open support misses Z. Only \(R|Z|=o(m)\) will be used. For any set of at least \(\rho m/2\) positions there are at least \(c m\) vertex-disjoint J paths to M each of at most K steps, with trivial paths allowed and \(c>0,K\ge2\) fixed independently of Z. This is [the localized expansion and cut bound](activation_parity.md#2-a-sparse-loss-off-the-path). It applies on the **whole** P. Indeed a cut of size at most \(c_1m\) leaves at least \((\rho/2-c_1)m\) starting positions in components disjoint from M, which the cited bound precludes for small fixed \(c_1\). Drop the longer paths by the total number of positions.

Choose a fixed large number C depending only on K, allowed to be as large as required in [the thinning below](activation_band.md). We choose
\[
                       \beta=C\delta,\quad 0<\beta\le1/20.
\]
There are just finitely many possible choices of the positive exponent \(\delta\), fixed in advance. All estimates as m tends to infinity can therefore use the chosen one without uniformity at a moving exponent.

For each original coarse bin pair with nonempty matching, and each of its two rails, count the actual number of P sites in each rank class of that rail. Use the resulting multiset across **all** these lists, keeping the pair, rail and rank as labels. The sum is at most \(C_\eta m\) by the constant number of coarse bins. Order the multiset by nonincreasing mass, breaking ties arbitrarily. Choose \(\delta\) so that entries numbered
\[
                \lfloor m^\delta\rfloor+1,\ldots,
                                      \lfloor m^{10\beta}\rfloor
\]
have summed mass at most \(cm/20\). Indeed one may fix more than \(20C_\eta/c\) disjoint ranges of exponents \([\delta,10C\delta]\) geometrically decreasing from \(10\beta\le1/2\), and use the smallest sum. Missing entries have mass zero. Entries before, in and after this range are called heavy, intermediate and light. In particular **each light rank on its own rail** has at most \(O_\eta(m^{1-10\beta})\) positions.

Now make the selection of I,V,W using this \(\beta\) in [the shortest-interval construction](activation_screen.md#4-the-shortest-interval-with-small-end-portions). We call W the two end portions, retaining them in I. Every contact through D from V ends in I.

## 2. A sparse set of destinations and a measure on positions

For each heavy rank put into an initial forbidden set \(Z_0\) the open supports of the matched ears of this coarse pair within four ranks of it. Put their tips in I into H. Also put into H every recorded repeated destination in I from [the exit test](activation_screen.md#2-keep-the-original-matchings). Use the whole two end portions W as two additional arrival intervals. We have \(O_\eta(1+m^\delta)\) point or interval destinations and \(|Z_0|=O_\eta(Rm^\delta)\). No site outside I will be a required destination.

Consider a position x in V outside H and outside every intermediate class, in whatever list. If an active ear from x avoids \(Z_0\) and has a heavy starting rank for its own coarse pair, its other tip is in H or W. Indeed maximality gives a meeting with some matched closed support. A meeting off P can involve only the matched ranks put into \(Z_0\), by fact 1 of [§2 there](activation_screen.md#2-keep-the-original-matchings). A matched tip equal to x was included in H. A meeting at the other tip has rank within three of the starting rank by the cross-rail bound, so that tip too was included. This argument covers meetings on unused variable sites as well.

For each such x choose, if possible, **one** active ear starting at a light rank and ending at a position \(y(x)\) of V, of cost and support through R. Forget its actual interior for now. This choice is made before any further blocking, and need not avoid \(Z_0\). A position for which this has been done has a pointer. Positions without pointers can have surviving active offers only to H or W, by the preceding paragraph.

Give each integer position p on the whole P weight
\[
                 v(p)=1+\#\{x:y(x)=p\}.
\]
We have
\[
            \sum v\le2(m+1),\qquad
              \max v=O_\eta(m^{1-10\beta}+1).                    \tag{1}
\]
In fact in each coarse pair p receives only from starting ranks within three of its own rank in that pair. Each such class used is light. This controls **multiplicity of the chosen pointers**, including arrivals at original vertices of very high degree.

Represent the ordered positions by the centers of consecutive real intervals of lengths \(v(p)\), and interpolate linearly between integer positions. Write \(\xi\) for this increasing coordinate. Distances in \(\xi\) dominate original P distances. A real interval of length s in this coordinate contains centers of total weight at most \(s+2\max v\). The measure is used only for spacing and counting. Every price and original length budget is still in physical edges.

## 3. Many nearby ranks in both coordinates

Subdivide each coarse bin, splitting also at W and V boundaries, into consecutive fine bins of \(\xi\)-diameter at most
\[
                            w=m^{1-\beta}.
\]
Use \(O_\eta(m^\beta)\) bins in total by (1), for example by intersecting with a regular grid and dropping empty intersections. For two such bins in V in different coarse bins, their common matched indices are those whose two tips lie in the indicated bins. They form a consecutive interval, possibly empty. Call the bin pair ample if there are at least \(m^\beta\) such indices.

Discard x with a pointer whose bin pair is not ample. This costs \(o(m)\) positions. Indeed the rank ranges on two fine bins are integer intervals. All ranks strictly inside their overlap are realized by matched tips in both bins, since every intermediate rank has exactly one matched tip per rail. The left and right extremes can lose at most two ranks. An x pointing between these bins has rank within three of the opposite range. Hence there are \(O(1+m^\beta)\) possible starting ranks per nonample pair, all contributing only the light bound for this count. Summing over ordered pairs costs
\[
                       O_\eta(m^{2\beta}(1+m^\beta)m^{1-10\beta})
                                                     =o(m).    \tag{2}
\]

Each ample pair has at least \(m^{\beta/2-o(1)}\) short exits at mutually separated ranks (by more than ten), having origins in one or the other of these two fine bins. Indeed apply [the shortest-interval conclusion](activation_screen.md#4-the-shortest-interval-with-small-end-portions) repeatedly on blocks of \(\lceil m^{\beta/2}\rceil\) matched indices separated by buffers of twenty indices. Their strict interior ranks lie entirely in the fine bins. The origins are in V, the destinations in I. By [the joint exit test](shared_anchor_return.md#1-one-alternative-per-outside-bin), after dropping \(O_\eta(1)\) exceptions and pigeonholing, retain at least \(m^{\beta/3}\) of them with **one common actual destination h** in H or W and **one common origin bin** of the two. Call this the selected bin for this pair. Their open parts are pairwise disjoint, since two intersecting ones would give a same-rail connection through \(2D\) between ranks differing by more than three.

The original pointers need not agree on which side supplies the exits. For each remaining pointer use the following rule. If x is in the selected bin, x can request a departure there to h. If \(y(x)\) is in the selected bin, append one step from x to \(y(x)\) and request a departure there to h. The appended step can be supplied by an actual matched link of this ample pair within the two indicated fine bins. The precise realization of the final departure is given in §5. This is the reason for the weight in (1).

## 4. Ordinary steps and direct active requests

For every ordered fine bin pair and for each of the ordinary and active lists through R, ask if a set of at most \(\lceil m^{\beta/3}\rceil\) off-P sites meets all the open supports of the corresponding links. For the active list use the entire support. A chord with no open part cannot be hit. Include one such hitting set in Z when it exists, taking their union with \(Z_0\). Then
\[
                R|Z|=O_\eta(R^2m^\delta+R m^{2\beta+\beta/3})=o(m).
\]
In particular §1 holds for this final Z. For each J step other than a mere P step and for every actual active offer counted at M, its bin pair supports the corresponding request in the original host while avoiding any prescribed off-P set of at most \(\lceil m^{\beta/3}\rceil\) sites. Otherwise the surviving witness would already have been blocked. When an active offer ends in W keep the fine bin there, so all subsequent landings are in W. When it ends at h in H the landing can move within w in \(\xi\). The robust realizations need not avoid the exploratory Z. Appended steps of §3 have their own disjoint list of at least \(m^\beta\) matched rungs, even though their original pointers did not have to survive this final Z.

## 5. The reserve on one side of the departure

Here we require \(C>1000\). Allow at most \(O_K(m^{2\delta})\) simultaneous requests after selecting the actual path assignment. For a departure in a selected bin in §3 one of the two P directions is specified as the direction of the portion kept from that departure. We can realize the primary link from a position a of that bin to h and also reserve a second link from the same bin, at a position b **farther in the kept direction**, to the identical h. Between a and b reserve
\[
                           j=\lceil m^{6\delta}\rceil
\]
matched active ears with tips inside both fine bins. The A tips, using A now for the selected rail, are strictly between a and b. We require all these actual open supports mutually disjoint, both for individual links with all choices and between different requests, ordinary requests included. Only the protected A portions of P need be reserved in the layout. No B portion is assumed clear in this selection.

To see this, use the requests one at a time. Even after all selections the number of off-P sites occupied is \(O_K(m^{2\delta}(D+jR))=m^{8\delta+o(1)}\). The ordinary and direct active requests and the appended steps can therefore be realized as in §4. At a selected bin, fewer than this bound on exits are spoiled by previous selections, since their open parts are disjoint. Take the first and last unspoiled exit in the indicated order. Their ranks have difference at least \(m^{\beta/3}/2\). Among the matched indices strictly between the two ranks and separated by at least two from each end rank, discard every one meeting a previous open support or either exit internally. This removes at most the same order of magnitude by disjointness of the matched supports. More than j remain, with the required tip conditions. This proves the assertion. All steps, including auxiliary witnesses, still have their actual length bounds through R or D.

The meaning of a reserved departure in a realized path is checked in [the last switch](activation_band.md). A primary and a backup are **never** lifted by visiting h twice.
