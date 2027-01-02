# Fans to whole regions, with a rank cost for a reserved set

2 January 2027 UTC. This gives two different ways to reach reserved positions on a family of disjoint connected sets. With few outside neighbors per set, keep the **entire** selected open regions available for subsequent endpoint choices or an actual weighted passage through two contacts. Without that hypothesis, still prescribe a list of endpoint colors. In both cases the lower estimate allows forbidding an arbitrary set even as centers, at the cost of its actual disjoint paths into the targets.

## 1. Set-up and bound

Use a finite simple 3-connected graph F with every simple path of length at most p in edges, \(p\ge3\). Let \(U_1,\ldots,U_m\) be nonempty pairwise disjoint connected sets and choose a representative \(y_i\in U_i\) for each, giving a list Y. Fix disjoint sets A and B off all the \(U_i\). Paths will avoid B completely. A sites are allowed as fan centers but nowhere else on the original arms. Charge
\[
          \rho=\max\{\#\text{paths from B to Y disjoint off B}\} ,
\]
where these paths avoid B after departure and have different ends. Take zero when B is empty. Centers outside \(A\cup B\) are unrestricted.

Take \(d\ge2\) and the function \(K(D,p)\) from [the simultaneous fan bound](shared_fan_packing.md#1-the-finite-statement). There exist a fans of d arms, disjoint across and within the family except for possible common centers, with **different target sets for all arms**. We have
\[
                m\le K(D,p)\big(1+|A|+\rho+2(Dp+1)a\big).       \tag{1}
\]
Here are separate choices of D and what they give.

* For \(D=2d+1\), each arm can have its own prescribed terminal color in its reached set. In each \(U_i\) specify one available vertex for each of d colors, possibly repeated. Each fan reaches all d colors once, each on a different set. The assignment is made by the construction. An arm can pass through other regions internally.
* Suppose each \(U_i\) has at most r distinct outside neighbors. Take \(D=2d(4r+1)+1\). Each arm can be stopped at its **first entrance** to a selected region. No other selected open region is met anywhere on this arm and no center is in a selected region. Accordingly each arm accepts an arbitrary continuation in its own open region, even with the endpoint chosen after the selection. The approach to the first outside contact is protected as in §4 below.

These statements need no bound on the order of a region. No assignment of previously specified regions to centers is required.

## 2. A separator payment for arbitrary B

First consider the [ordinary saturation proof](shared_fan_packing.md#3-saturate-from-every-site-then-pay-only-the-actual-separator) with fan size D. Start at \(Z=A\cup B\). Allow new fans at every center **off B**, adding all sites of the chosen fan to Z. Let \(W=Z-B\) at termination. The list \(Y'\) of remaining targets consists of all representatives off Z. Then \(|Y|-|Y'|\le |W|\).

Exactly the same argument works whenever \(|Y|-|Y'|\le |W|\), \(Y'\subseteq Y-Z\) and no D-fan from any v off B to \(Y'\) exists avoiding Z after its start. Indeed take the separator P off Z with the same number of paths from Z to \(Y'\) disjoint off Z. At most \(\rho\) of the paths start in B, and at most \(D-1\) at any one site in W. Hence
\[
                           |P|\le \rho+(D-1)|W| .                \tag{2}
\]
The suffix witnesses and the degree reduction in [§§3–4 there](shared_fan_packing.md#4-an-actual-bounded-degree-skeleton-away-from-the-separator) only need the fan bound at sites of \(F-Z\) and the existence of this separator with its disjoint suffixes. Thus
\[
 |Y'|\le |P|+ B_0(D_0,p)(D_0|P|+3),\qquad D_0=6(2D+5),
\]
where \(B_0\) denotes the volume factor called B in that proof. Consequently \(m\le K(D,p)(1+\rho+|W|)\). In the ordinary case use the same two-color thinning as there, now excluding B even as centers, giving \(|W|\le |A|+2(Dp+1)a_0\) with \(a_0\) surviving D-fans.

In particular an arbitrarily large excluded B incurs no extra size term even if its individual incidences have large multiplicity. The test does charge the distinct paths it can support.

## 3. Prescribing colors even on paths or very large contact sets

In this case saturate directly by the desired d-arm fans, allowing any center off B and requiring the d target sets to be **untouched by Z** before choosing each fan. Enlarge Z by the chosen fan sites only. At saturation let \(Y'\) consist of all representatives of untouched regions. Each region discarded from this list has a site of W, and the regions are disjoint.

There is no \((2d+1)\)-fan from a permissible center v to \(Y'\) missing Z after its start. Otherwise remove the arm to the region containing v if present, and take \(2d\) remaining arms. Group them into pairs, one pair for each of d colors. The two corresponding regions of a pair now supply candidate ends of that particular color. We claim d disjoint paths except at v, one reaching an available candidate for each pair.

Use the union of these arms and their \(2d\) regions. Add a terminal for each color adjacent to its two candidates and a common sink adjacent to these d terminals. If a cut of fewer than d sites between v and the sink deletes \(d-j\) color terminals, \(j\ge1\), it uses fewer than j other sites. Among the \(2j\) candidate approaches for the surviving colors, each such deletion kills at most one of the old arms and hits at most one of the disjoint regions. Thus some arm and its region are intact, giving a route to a surviving color. This proves the claim by Menger with unit capacities except at v and the sink. A family of d paths must use all d color terminals as their last sites before the sink, so they cannot use any of them internally. The d chosen candidate ends are in different regions. The paths have the required avoidance because the regions were all untouched. This contradicts saturation.

Now apply §2 with \(D=2d+1\). The two-color thinning of events in [the original argument](shared_fan_packing.md#5-removing-all-unwanted-intersections) depends only on freshness after the center. It leaves at least half the d-arm fans, giving (1). Target sets are distinct even between different events, because each chosen end made its own set unavailable. The proof permits other contacts with those sets.

## 4. Keeping the whole regions available

For the bounded-r case apply the ordinary version of §2 to one representative per region at \(D=2d(4r+1)+1\). Among its \(a_0\) fans discard those individual arms whose assigned open region contains any of the centers. There are at most \(a_0\) such arms, since open regions are disjoint and different individual arms were assigned different representatives.

Write \(L_i=N_{\rm out}(U_i)\). Make a conflict graph on the remaining individual arms, indexed by their target sets. Put an arrow from j to i for \(j\ne i\) if at least one of the following holds.

1. The j-arm **after its center** visits \(L_i\).
2. \(U_j\) meets \(L_i\).

The first rule costs at most r incoming arrows per i since the arms are disjoint after their centers. The second also costs at most r by disjointness of the open sets. The underlying simple graph is \(4r\)-degenerate by counting arrows in every induced subgraph. Its largest color class in a greedy \((4r+1)\)-coloring has at least
\[
                   (D-1)a_0/(4r+1)=2d a_0
\]
arms. Keep this class. If a j-arm now visits a different selected \(U_i\), it must leave it to reach its own set. The first site after such an exit is in \(L_i\) and is not the original center of that arm, contradicting rule 1. No selected open region contains a center. Thus after stopping at first entrance, the arms permit the independent continuations in §1. Dividing the survivors at each original fan into groups of d loses at most \((d-1)a_0\) arms and gives at least \(a_0\) new fans. This proves (1).

There is a useful **different** use of the same selection. Stop the i-arm at the first \(x_i\in L_i\), including its center \(c_i\) if already a contact. For any choice \(z_i\in L_i-\{x_i\}\) append any proper \(x_i,z_i\) passage through \(U_i\). The resulting routes from \(c_i\) to \(z_i\) have distinct ends on each route, since if \(c_i\in L_i\) then \(x_i=c_i\). All routes have private interiors and avoid every endpoint of every other route internally. Indeed every noncenter prefix misses all other selected \(L_j\) by rule 1, and selected interiors miss them by rule 2. The individual prefix misses its own contacts up to \(x_i\) by the first-hit choice. A center may be an end of other routes. The new ends \(z_i\) may be repeated, including sites of A or B. This last use protects avoidance of the reserved sites on the open parts, allowing the new terminal itself to be reserved.

For nonnegative edge weights and a path of positive weight \(b_i\) in each \(U_i\), [the protected crossing argument](expander_three_paths.md#2-three-exterior-labels-protect-an-entire-given-path) with the class \(\{x_i\}\) versus all other contacts gives an applicable \(z_i\) and passage retaining weight at least \(b_i/15\) of that path, provided there are at least three contacts. The choice of \(z_i\) is free in this quantitative version. On a true rigid skeleton, choosing one real passage per used edge lifts these routes simultaneously, since the only possible intersections are endpoints and each route crosses a different nonempty open set. A simple cycle in the multigraph of chosen endpoints lifts to one simple cycle. No closed walk with a repeated endpoint is being counted as a simple cycle.

## 5. A price test and the local scale

Suppose these routes have genuine private realizations in a simple dyadic-free graph of order at most \(2N\), using the strict one-defect comparison below N. For any subfamily each offering a power of two through physical price P, let h be the number of **distinct** actual ends in that subfamily, including centers. Then its number of members is at most
\[
                                 2h\lfloor\log_2 P\rfloor .
\]
Indeed every route has price at least two, since the passage has nonempty open interior. Choose one power for each. At a fixed power two parallel routes would give a genuine dyadic cycle. A dyadic in the resulting simple projection on h sites also lifts to a dyadic by equal costs and the disjointness in §4. For \(h<N\) every subgraph is 2-degenerate by strict comparison, giving at most \(2h\) edges. For \(h\ge N\) even the whole number of routes is at most \(2N-h\le h\), counting one private site apiece. Sum over powers. This is a conditional price test. The existence of a long passage does not imply that its length plus the incoming prefix can be made a power.

For a local graph of order u satisfying [the subpower path hypotheses](shared_damaged_paths.md), take F to be one of its rigid skeletons. Suppose \(m\ge u^\epsilon\), \(\epsilon>0\) fixed, and \(|A|+\rho\le m u^{-\delta}\) at some fixed \(\delta>0\). With a free path cap \(p=u^{o(1)}\) and
\[
                          (1+\ln D)\ln(2p)=o(\ln u)
\]
there are \(m u^{-o(1)}\) fans in (1). In particular bounded contact lists permit d tending to infinity sufficiently slowly while keeping the entire selected regions available. These are simultaneous routes with the intersection convention of the relevant case, independent of any degree bound. The quantitative price test requires the extra actual powers; no order ceiling is asserted here.

[Controls](shared_fan_regions_check.py) and [receipt](shared_fan_regions_check.txt) test disjoint target choices under interlaced supports, first-contact truncation, repeated centers, private lifting and the price screen.
