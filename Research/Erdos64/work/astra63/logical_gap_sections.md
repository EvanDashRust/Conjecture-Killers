# Logical cleaning, short physical approaches and disjoint return sections

This note supplies the geometric part of a true-slot version of [connected detours](connected_detour.md), [arbitrary returns](arbitrary_return.md) and [the return gap argument](return_gap_rate.md). It stops at the occupied-cell conclusions. A logical shortest path and a physical shortest path generally have different projections. The last section treats a gap in **physical** prices separately and uses two subsequent consequences of the logical argument for that application.

## Data and the polynomial input

Work with a connected simple logical graph \(X\subseteq H\) in a finite simple 3-connected H, using the complete private physical slots of [logical saturation](logical_extremal_mesh.md#class-and-two-length-conventions). The expansion is simple, dyadic-free and of order at most N. For logical subgraphs keep only whole slots. Count marks at the logical sites that lose an H incidence. For an edge e write \(a_e,p_e\) for its minimum and maximum true passage prices. Use fixed \(J_0,\delta_0\) as there and \(L=J_0(1+1/\delta_0)\). Then
\[
       1\le a_e\le p_e,\qquad
       \sum_{e\in Q}p_e\le L|E(Q)|                           \tag{1}
\]
on each simple logical circuit Q. Let \(B\to\infty\) bound the lengths of **all actual lifts** of simple logical circuits of X. No upper bound on the sizes of slot interiors is assumed. The applications concern growing sequences in which the requisite one-defect comparisons are available.

Use [the polynomial input](logical_polynomial_interval.md) for a connected logical subgraph with terminal distance D in logical edges. If \(D\to\infty\), the number of damaged sites is \(O(D^{1-\gamma})\) and the physical maximum is at most
\[
                 D^{1+e(\gamma)},\qquad
                 e(\gamma)=\min(10^{-8},\gamma/100),
\]
its terminal spectrum has an integer interval whose excess (upper endpoint minus twice lower endpoint) divided by D tends to infinity. In particular there cannot be a genuine outside return of \(O(D)\) **logical** steps. Indeed on each return slot use the given interval above \(J_0\) and a singleton otherwise. The sum has excess at least \(-J_0\) times the step count. Independent combination with the terminal interval gives positive excess, forcing a physical dyadic. All uses require distinct logical terminal sites and a return disjoint from the open subgraph, with no common edge. A virtual marker or a different realization of a slot already in the subgraph does not suffice.

## The basic section

A section F has a spine I which is a logical interval of a protected path P, with \(F\cap P=I\) including the interval edges. For initial logical applications take \(I=P\). Require these conditions.

* I is geodesic in F for edge lengths 1, or for edge lengths \(a_e\). Use the same metric throughout the corresponding application. Its metric length d is at most B. Even for the second choice it has at most \(B+1\) logical sites.
* Simultaneous substitutions in disjoint intervals of I by simple ears with interiors in F off I have total physical cost at most B. This holds if the spine is part of a terminal path whose substitutions close with a fixed outside return. Every simple logical path of F has at most \(B^{O(1)}\) steps.
* Except at u marked sites of F, every H incidence is present there or is an actual X edge to a label in \(Y\subseteq V(X)-V(F)\). Count only the distinct sites needed as labels. Set \(u+|Y|=O(B^{1-\mu})\), for fixed \(\mu>0\).
* For simultaneous shortening of arms to Y only, it suffices that Y be covered by a bounded number of connected subgraphs of X outside F. Their orders may be arbitrary. When shortening to a target inside F no such condition on Y is needed.

The bounded number of exterior subgraphs can be the two tails of P and a bounded list of connected deleted pieces. Put
\[
              \nu=\min(10^{-10},\mu/10),\qquad
              r=\lceil B^{1-2\nu}\rceil,\qquad
              S=B^{1-\nu}/(4L).
\]
Throughout, the length of an approach before its last edge and the distance to its marked point are measured in logical edges.

### The two approach bounds

For Z a single logical site off I in F or a single nonempty interval on I, take approaches from different \(I-Z\) sites to Z internally off I and Z in F. Approaches are vertex-disjoint except for allowed equal last targets. Their number is
\[
          O\big(B^{1-\nu}+(u+|Y|+|Z|)\log(2B)\big).             \tag{2}
\]
For any family from I to Y, through F up to the last edge and otherwise disjoint in the same sense, all but
\[
               O\big((B^{6\nu}+B^{1-\mu+\nu})\log(2B)\big)   \tag{3}
\]
can be realized simultaneously, at the same starts and prescribed targets, with **sum of slot maxima** at most \(B^{1-\nu}\) on each surviving arm. The realization can change the interiors. In (2) the short arms can also have this physical bound. The term involving \(|Z|\) in (2) has no additional \(B^\nu\) factor.

### Moving the cut

Minimize total logical length subject to the prescribed ends and disjointness. In the local test work with \(F-Z\) and terminals \(T=I-Z\). In the exterior test work with F and \(T=I\). Remove the final approach edges to the targets, leaving disjoint rails. Include singleton rails at any unused T sites. Each original prefix is shortest subject to avoiding all other rails, the target set and every T site except its own start. An improvement would concatenate with the suffix and allow loop deletion. Mark the site at index r on each rail long enough.

There are \(O((1+B/r)^3)\) disjoint T paths through these marks. Use the [first foreign rail operation](long_access_cut.md#a-large-packing-meeting-s). Trim at T and choose a mark on each path. Extend from that mark in both directions up to the first different rail or a path end. Follow the owner's rail from its start to the first hit of this segment, then traverse through the mark to a different rail. The direction exists because if the owner's source is a segment end it is the first hit. The new route is simple and has at least r steps up to its mark by prefix minimality. Retain a constant fraction with red owners and blue destinations by coloring rails. Complete a single hit at a blue rail by going to its T site. For multiple hits use any hit at the T site separately, and pair consecutive remaining hits on the rail, discarding a possible odd last hit. This leaves a constant fraction in disjoint ears, each with a designated red owner and its mark. From that owner's real target go backwards on its rail to first hit the ear, no later than the mark. The hit is internal and these third paths miss all other ears and each other except for possible common targets.

Disjoint closed spans on I permit simultaneous substitutions so at most \(B/r\) can be disjoint. Greedy earliest right endpoints stab all spans at that many sites. For one stabbing site, omit at most one ear touching it as a tip, put the two tip classes on opposite rails, and classify by exterior connecting subgraph. In the interval-Z case also split by the at most two components of T on I containing the tips, so both rail segments avoid Z. For a monotone ladder, join its first and last rung interiors by the third paths and a path between their targets, trivial for a shared target. The connector is disjoint from the ladder elsewhere. Crossing all but at most one strictly intermediate rung gives a simple logical cycle and a physical length of at least r per crossed rung. The [index calculation](distant_rails.md#ordered-rungs) bounds the ladder by \(O(1+B/r)\). Erdős–Szekeres and the stabbing count give the claim.

Use the prescribed-visit transversal of [gap sections](gap_sections.md#proof-of-1) to delete \(Q\) of size \(O(B^{6\nu})\) meeting all these marked T paths. Drop all rails meeting Q. The return core on \(T-Q\) in the remaining graph contains no surviving mark. Each remaining long rail has a last core site x before its mark. Its prefix has length less than r and its suffix is in a single component V hanging at x. No other surviving rail visits that component, since it would need x. Discard components bearing old damage, at cost at most u. If there are fewer than three possible starts, the claims are immediate. Otherwise every retained V has all its H incidences, counting x and the labels in
\[
          Y\cup Q\cup Z \quad\text{or}\quad Y\cup Q
\]
respectively. It has at least two different outside labels besides x by 3-connectivity, and the originally prescribed target is one of them.

### Folded sockets

For each V lift every internal slot and every slot from V to its contacts, keeping x with only the V incidences. Fold all label ends besides x to a fresh vertex. Charge one record for a duplicate or a dyadic, via a physical opening of power price, including two for a duplicate. The two old labels must differ. A same-label cycle was already a dyadic in X and a same-label duplicated neighbor would violate physical simplicity. Across these tests the open paths are private off the label set, including any use of x. Each opening uses \(B^{O(1)}\) **logical** steps by the section path bound and the two final slots.

There is no need for an upper bound on a particular physical exit slot. Openings of price greater than L times their own logical length give a forest on the labels. A circuit, including two parallel edges, would lift to a simple logical circuit contradicting (1). Every remaining price is a power bounded by \(B^{O(1)}\). At each price repeated pairs give a dyadic and a projected simple dyadic lifts with that multiplier. The pair graph has order below N, hence is 2-degenerate. The bill is \(O(\log(2B))\) per distinct available label. This is the [logical opening argument](logical_geodesic_split.md#testing-the-hanging-parts).

On a success the merged vertex has degree two and x has at most two physical incidences, by the one-defect test after pruning a possible leaf x. In particular the two label slots lead to different labels with just one actual incidence at each. In the remaining geometric argument count **logical** incidences at x. If there is one, remove x and its complete slot to the inward neighbor u, even if that slot used two physical incidences at x. Otherwise include x in the piece and use \(u=x\). Write v,w for the inward logical bases of the two exits, v assigned to the prescribed target y. When \(|V|\le2\) the unmodified suffix already has bounded logical length. Otherwise the resulting W has distinct logical sockets u,v,w, is 2-connected and has lost H incidences at most at these sites. Indeed the single-contact case has three logical incidences and any component after a separation at one vertex would need at least two of them. In the double-contact case a component separated away from x would require both other exits, leaving the nonempty remainder of V behind x and the deleted vertex. Coincidence of two sockets is excluded by the same three-neighbor test on the remaining open sites. The W slots and their prices are unchanged.

Put \(d_i=\operatorname{dist}_W(u,v)\) logically. When \(d_i<S/2\), the prefix, optional lead, a shortest W passage and the actual exit give a route of at most S logical steps for large B. This includes the bounded-V cases, since \(r=o(S)\). Replacements are simultaneous as the retained prefixes and the individual V components are private. All original short rails with their final edges also have at most S steps.

### Excluding pairs of large logical distances

Consider the remaining \(d_i\ge S/2\). Their dyadic floors D are polynomially bounded by the logical path bound. For each D bin the starts by **logical** coordinate on I with width D. In the exterior case classify also by actual target y. In the local off-I case the target is a single point. In the local interval case classify by the side of Z containing the start and by the D-bin of the target along Z. The target itself need not be fixed in this last case.

Two records in one class are impossible. From the first W follow its optional lead and the prefix back to its start. Go on I to the second start, take the second prefix, possible lead, a shortest W passage and its exit. End at the first prescribed label, using the intervening Z segment if the two Z labels differ. Take the first label slot to the first v. The two I segments used in the interval case are disjoint because both starts are on the same side of Z. In the other cases the common target is off I. The return is simple, uses \(O(D)\) logical edges and meets the first W only at its two endpoints. It may restore Q sites on the spine. No simultaneous use of other comparisons is required. Every W passage closes to an actual simple cycle in X, so its maximum is at most B. For \(d_i\ge S/2\), \(B\le d_i^{1+10^{-8}}\) eventually. The polynomial input with just three damaged sites excludes this return.

In the exterior case there are \(O(|Y|B^\nu\log(2B))\) classes. Locally the two-coordinate version costs only \(O(B^{2\nu}\log(2B))\) in total. This is why the size of a possibly very long Z interval is not multiplied by \(B^\nu\). This argument needs neither unweighted isometry through a removed label nor a comparison asserting that the physical length of a logical shortest route is small.

### Upgrading logical shortening to physical shortening

Among arms now of at most S steps, test those with sum of slot maxima greater than \(2LS\). For targets off I drop singleton **expensive** targets first, at most \(|Y|\) in the exterior test or one locally. For Z on I ignore for this count the at most two direct boundary spine edges from \(I-Z\) to Z. Every remaining tested arm lies on a circuit in the union with I. For off-I endpoints use a mate at that same target. For endpoints on I use the corresponding span. The interiors are private, all edges are off the spine, and the starts are distinct. For q such arms the nonbridge estimate by uniform even-set averaging gives
\[
                         2LSq < L(B+Sq)
\]
when \(q>0\). Thus \(q=O(B^\nu)\). After these exceptions the entire physical maximum of each arm is at most \(2LS\le B^{1-\nu}\), for every choice in its slots. This gives (3), including the losses for the initial transversal and failed openings.

For the local off-I target any two surviving starts are at I distance at most \(2B^{1-\nu}\) in the applicable spine metric. Join by the two arms and use geodesicity in F. For Z an interval the surviving starts are within \(B^{1-\nu}\) of the corresponding end of Z. Each unit of coordinate span contains at most two logical sites in either metric. Adding all previous exceptions gives (2). In particular the estimate is on the **original** number of disjoint approaches even though the proof changes their interiors.

## Logical cleaning and the rail test

Take an original connected subgraph \(X'\subseteq X\) with a protected logical path P of at least three sites. Use a list of boundedly many connected deleted pieces in \(X'\) off P, allowing none. Perform [fan cleaning](distant_rails.md#cleaning-off-the-geodesic) in \(X'\) before removing those pieces. It uses logical vertex separators only. Each nonempty off-P set behind at most two sites must contain an original damaged site, since a site of P remains outside those separators. First remove maximal one-neighbor sets, then maximal two-neighbor sets in the remainder. Submodularity and connectivity give the two charges in that proof. The retained component of P has at most twice the old number of damaged sites, and each retained off-P vertex has a three-fan to P in the **original** \(X'\). Keep the component of P after the further deletion, using actual edges to the original deleted sites for exterior labels.

When P has at most B logical edges, every simple logical path in the cleaned graph has length \(O(B^4)\), sufficient here. Add the terminal edge to \(X'\) if needed, for this block test only. P and every cleaned site lie in a single 2-connected block by the fans. A logical terminal passage in \(X'\) splits at successive P visits into \(O(B)\) pieces, each costing at most B steps by closing on P or using one common edge. Thus even cycles through the added edge have length \(O(B^2)\). Apply the [vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits). This does not insert the edge into any physical pricing comparison.

Here is the two-rail version used in making cells. Use either unit logical lengths or the lengths \(a_e\), consistently for the rails, distances in private parts and all rung costs. Suppose all passages between the two designated intervals in F have metric length greater than q, with \(q\to\infty\). Also assume that in the original graph \(X'\) an isolated private component off the two intervals, missing the rest of P and all the deleted pieces, supplies no passage of length at most q between these intervals. This follows from geodesicity before cleaning for the logical applications. In the gap application it follows from a forbidden saving. In the \(a_e\)-metric require the individual jumps on the rungs to be \(o(q)\).

A disjoint linkage between these two intervals in F has size \(O((1+B/q)^4)\). Trim at the two rails and take a monotone subsequence. Its rungs can use P elsewhere. Give each rung its rank and interpolate along the rails. An additional path outside the ladder with contacts of index difference above \(J=\lceil B/q\rceil+4\) permits a weave crossing all strictly intermediate rungs with at most one omitted. The resulting cycle has metric length greater than B, impossible by actual independent lifting in X. This [index argument](distant_rails.md#ordered-rungs) works in the original \(X'\).

For an index farther than \(J+1\) from either end, a first link off the rails to another rung gives two same-rail returns whose sum exceeds \(2q\). Otherwise use the private component containing its interior, in the **original** graph with the two rails deleted. Omit at most three isolated components meeting the other P portions and at most one per connected deleted piece. In each remaining private component all rail contacts are within J indices of the rung. Distances within that component with its rail incidences put some logical site of the rung at distance at least \(q/3\) from both rails. Indeed take a first site at distance at least \(q/3\) from the first rail. Its preceding jump is \(o(q)\), and the distance across the component exceeds q. The original three-fan of that surviving site stays in this part until P, giving two arms to one rail. This gives a return of length at least \(2q/3\).

Select indices greedily at mutual distance greater than \(3J\). Their returns are disjoint since each component off the ladder has contacts of index diameter at most J. On the circuit with the two outer rungs replace those rail intervals simultaneously. Its length bounds the number selected by \(O(B/q)\), and so the original monotone count is \(O((1+B/q)^2)\). Erdős–Szekeres gives the claim. A physical slot is used at most once on every circuit in this argument. Where the metric is \(a_e\), use a fixed minimizing passage for each edge. Where it is unit, the true lengths are at least the counted lengths.

## Disjoint cells

Suppose the section and cleaning conditions above hold. Use distinct notation for the step scales
\[
  \tau=\nu/10^6,\qquad 0<a\le\tau,\qquad
  k=\lfloor B^a\rfloor,\quad h=d/k,\quad
  \Delta=\lceil B^{1-1000\tau}\rceil .
\]
Here d denotes the spine length in the chosen metric. Assume \(d\gtrsim B^{1-a/100}\). Cut I into k nearly equal intervals with intervening gaps of metric size \((1+o(1))\Delta\), each containing \(O(\Delta)\) vertices. This is possible in logical edges and also in the weighted case if the maximum spine jump is \(o(\Delta)\), by rounding breakpoints. Every cell has length \((1+o(1))h\). In using the preceding rail test for each pair take \(q=\lfloor\Delta/2\rfloor\) and require its original-private-component condition.

Take a vertex separator for each pair of intervals in F, allowing terminal deletions. By the rail test their union A costs \(O(B^{4000\tau+2a})\) sites. Put U equal to A and all gap sites. In \(F-U\) separate the remaining spine from vertices with a neighbor in U, including intersections in the separator. A disjoint linkage trimmed to last spine hits and extended once gives approaches to U. For sites of A outside gaps apply (2) separately to each singleton, including possible singletons of I. For a gap apply (2) just once to its entire interval. This gives a second separator Q with
\[
 |Q|=O\left((|A|+k)(B^{1-\nu}+B^{1-\mu}\log(2B))
                + k\Delta\log(2B)\right)
       =O(B^{1-900\tau}).                                      \tag{4}
\]
The \(|Z|\) term is paid just once per gap. There is no multiplication by separator degrees.

In \(F-U-Q\) keep components meeting the remaining I. Restore Q with induced edges inside \(F-U\), and restore the lost cell sites of A with their own interval edges. Mark all restored sites and surviving old marks. An unmarked retained site has lost no neighbor besides its permitted exterior labels. Indeed no site of its component could have been adjacent to U by separation. Before restoring the A sites, no component in \(F-U\) can meet two different cells. Restoring just the indicated interval edges joins parts of the same cell only. Keep the component of each cell. This gives disjoint connected sections \(F_i\) meeting P exactly in the respective interval \(J_i\), with the original Y only and in total \(O(B^{1-900\tau})\) marks. The interval edges are real slots and all substitutions in the different sections are independent. Each \(J_i\) is geodesic in its section in the same metric as I.

A cell is occupied if it has more than \(B^{1-500\tau}\) disjoint approaches from its interval to Y through the section, meeting I only at their starts, with repetition permitted only at the label ends. Apply (3) to the **union** of the selected approaches over occupied cells. Omit also shortened arms hitting a section mark before the last edge. Their number is at most the total mark bill because the arms are simultaneous. A remaining arm must stay in its own cell until its label edge, since all its other sites retain their full stars counting only Y. Both discards together are \(o(B^{1-500\tau})\), so one arm with sum of maxima at most \(B^{1-\nu}\) can be selected per occupied cell. In the first-side application with no exterior labels use only the disjoint sections, without this last test.

## Logical empty runs with a connected exterior

Take a connected deleted subgraph C of X. Suppose the original damage in X and the number of **distinct** C sites adjacent to the component under study are each \(O(B^{1-\mu})\). In that component of \(X-V(C)\), let s,t be different sites each adjacent to C. Use a logical geodesic P with length \(d\ge B^{1-a/100}\) and \(a=\tau\). Every terminal passage in the component closes through C and hence has maximum at most B. Take \(X'=X\) for cleaning and \(I=P\) for the section. The original fan test for long rungs omits at most one private component meeting C. All other tests in (2)–(4) therefore apply in the logical metric.

Suppose a maximal run of unoccupied cells has logical span n, including internal gaps. Then \(n\gtrsim h\). In each of these cells use Menger to separate the interval from all vertices in its section incident to C in X, at cost at most \(B^{1-500\tau}\). A linkage would trim at last interval visits and extend once, counting even a zero step before that last edge. Keep components meeting the surviving interval, restore the separator with induced edges and mark its sites. Keep the component of the interval. No unmarked retained vertex sees C, since a site of a surviving component would violate separation. Join the cleaned sections in order by P on the intervening gaps. Mark the gap vertices and joins. This creates a connected logical graph G with at most
\[
 O(B^{1-900\tau}+k B^{1-500\tau}+k\Delta+k)
                         =O(B^{1-499\tau})                    \tag{5}
\]
damaged sites. Its logical distance is n by isometry. Its physical terminal maximum is at most B by substitution and the original true return.

Choose the arms in the nearest occupied cells, using the direct edge to C at the respective end of P when there is no such cell. They meet the empty run only via the two end sites and the outside spine segments. Those segments have \(O(h)\) logical steps each. The arms are disjoint up to C and meet the spine only at their prescribed sites. If their contacts in C can be joined within C in \(O(n)\) logical steps, this constructs a genuine outside return with \(O(n)\) steps, including a trivial join for a common contact. This certainly holds when C has a contact-spanning tree of diameter \(O(B^{1-\mu})\). From \(n\gtrsim B^{1-a-a/100}\) and \(a=\tau\),
\[
     B^{1-499\tau}=O(n^{1-400\tau}),\qquad
                            B\le n^{1+4\tau}
\]
eventually. The polynomial input at \(\gamma=400\tau\) is contradictory. Under the stated contact condition **all cells are occupied**. This is an input to a subsequent price calculation, not by itself a contradiction to the original large distance.

## Logical displacement for an arbitrary outside return

Let \(G\subseteq X\) be connected, with genuine outside return in X at its two terminals, and assume both G and X have \(O(B^{1-\delta})\) damaged logical sites. Use
\[
 \nu_1=\min(10^{-10},\delta/10),\quad
 \alpha=\nu_1/10^6,\quad
 \delta_2=\alpha/2,\quad \nu_2=\delta_2/10,\quad
 \beta=\nu_2/10^6,\quad \xi=\beta/100 .
\]
Take an s,t logical geodesic P of length \(d\ge B^{1-\xi}\) in G. All terminal paths in G have physical price at most B by the return.

Apply cleaning and (4) to \(X'=G\), with no exterior labels, \(I=P\) and \(\tau=a=\alpha\). Put \(p=B^{1-\alpha/2}\). The number of cells with physical maximum above p is at most \(B/p\) by simultaneous substitution. In those keep only the straight P portions, marking all their **logical** sites. This costs \(O((B/p)B^{1-\alpha})=O(p)\). In the other cells keep their terminal cores, marking the joint of each removed hanging component against an internal damaged site. An unmarked hanging component with all its incidences and no label could have only its one joint as an exterior neighbor in H, impossible. Join in series by the spine gaps, marking the gap sites and joins. Call the resulting logical graph K.

K is connected with \(O(p)\) damaged sites. Thus only \(O(p)\) distinct sites of K can have neighbors outside K in X. Attach every site of K to a root on P by a shortest-path forest toward P within its own cell and include P as the spine of the tree. The root coordinate \(\pi(y)\) of each y uses **logical** steps. The distance to that root is at most p since each retained core site is on a cell passage with maximum at most p. On a replaced straight portion the root is the site itself. The tree path between \(y_i,y_j\) therefore has at most
\[
                          2p+|\pi(y_i)-\pi(y_j)|
\]
logical steps. No physical upper price p is being inferred for a replaced straight portion or for a single arbitrary path in this tree.

A portion of K retaining only whole cells, and allowing straight links and their subsegments at the ends, has \(O(p)\) damaged sites and terminal maximum at most B. If its logical span n is at least \(B^{1-2\beta}\), it cannot have an outside return of \(O(n)\) logical steps. Indeed
\[
              p=O(n^{1-\alpha/4}),\qquad B\le n^{1+\alpha/400}
\]
eventually. Use the polynomial input with \(\gamma=\alpha/4\). In particular this rules out a direct original return or one with a single internal site.

Let u and v be the first and last internal logical sites of the given outside return. They lie in the same component of \(X-V(K)\). A logical shortest u,v path T there has length l with \(l>d\) eventually, since adjoining the original two end edges to it gives a return for all of K. Also \(l\le B\). Apply the connected-exterior preparation above at \(\mu=\delta_2,\ \tau=a=\beta,\ C=K\) without yet using a diameter bound. Thus \(h=l/\lfloor B^\beta\rfloor\) and
\[
                   h\ge B^{1-\xi-\beta},\qquad
                   p+B^{1-\nu_2}=o(h).
\]
Use one shortened arm per occupied cell, recording logical start \(x_i\), actual target \(y_i\in K\) and logical root \(w_i=\pi(y_i)\). Include the two end edges to s,t as extra tags for empty-run comparisons, using such a tag only against a different cell or the other end.

For any two distinct compatible starts at logical T distance \(O(R)\) with \(h\le R\le B\),
\[
                             |w_i-w_j|=o(R).                   \tag{6}
\]
Suppose their displacement were at least \(cR\) on a subsequence with fixed \(c>0\). Between the roots on P omit any cell containing one of the roots at an end. The logical span lost is at most \(2p\), since even a replaced cell has at most \(O(B^{1-\alpha})\) logical length. The remaining whole-cell portion has span at least \(cR-2p>B^{1-2\beta}\) eventually. Follow the omitted spine ends, the two tree leads, the two arms and the T segment between their starts. The tree leads stay in the omitted end cells, meet P only at their roots and are disjoint by the displacement. An end on a straight portion may have zero lead. The arms miss K until their respective targets and meet T only at their starts. The resulting outside return is simple and has \(O(R)\) logical steps, a contradiction to the whole-cell test. This proves (6) uniformly by subselection.

For an empty run of span n use the two nearest occupied arms with the extra tags at missing sides. Their start distance is \(O(n)\), and (6) gives a tree connector of at most \(2p+o(n)\) logical steps. Use \(R=\max(h,n)\) there. Hence (5) and its outside-return contradiction apply. All the second-side cells are occupied, even without a diameter requirement on K.

### A physical upper estimate after occupation

In either logical application let T now denote the occupied spine of cell scale h. Join two selected arms with distinct starts by the actual tree path between the contacts. Use the end tags against different cells or each other. If the start separation in logical coordinates is w, the tree path uses \(o(w+h)\) logical steps by (6) and the root-distance bound, or by the small contact diameter in the connected-deletion case. Together with the two arms and the intervening T segment this is one genuine logical circuit. Hence the sum of **all slot maxima** on these four parts is at most
\[
                              L\big(w+o(w+h)\big).                \tag{6a}
\]
The connector is trivial at a repeated label. The actual arms have already been shortened, and their logical step counts are \(o(h)\). Surround any nonempty spine interval of logical length t by such two starts, allowing an adjacent cell or the original end tags when necessary. The resulting w is at most \(t+O(h)\) because every cell is occupied. This bounds the sum of maximum physical prices on that spine interval by \(O_L(t+h)\). In particular a tree connector for neighboring starts costs \(O_L(h)\) physically. The argument does not replace that bound by \(o(h)\).

## Starting with a gap in real prices

Here the argument differs from a substitution with a prescribed logical geodesic. Suppose X and a connected \(X'\subseteq X\) both have \(O(B^{1-\delta})\) damaged sites, with \(\delta>0\) fixed. Delete a bounded number of connected pieces of total logical order \(O(B^{1-\delta})\) in \(X'\) and take a component G. Assume a genuine outside return in X between two logical terminals of G. Suppose a physical terminal path has price p with no terminal price strictly between \(p-g\) and p, where
\[
                        B^{1-o(1)}\le g\le p\le B.
\]
Call the logical projection P. All prices here include the full two-terminal slots.

### Uniform control of a single jump

Put \(\sigma=\min(10^{-10},\delta/1000)\). Every nonbridge e of X has
\[
                      p_e=O(B^{1-\sigma}).                       \tag{7}
\]
Indeed the distance D between its ends in \(X-e\) is less than \(B^{1-\sigma}\) eventually. Otherwise \(X-e\) has at most \(O(D^{1-\gamma})\) damage with \(\gamma=\min(1/2,\delta/2)\), and its physical terminal maximum is at most B by closing through e. We have \(B\le D^{1+e(\gamma)}\) eventually, so the polynomial input forbids even this one-step outside return. Close a logical shortest alternative through e and apply (1) to obtain (7) uniformly. This includes a nonbare e of arbitrary physical order. The statement makes no claim on bridges.

Every edge on P is a nonbridge in X by the given outside return. Its chosen price must be \(a_e\), since a smaller individual choice would save less than g. Give every edge of X length \(a_e\) temporarily. These are genuine independently realizable lengths. Any path with its two ends on P and otherwise off P consists of nonbridge edges in X, as does any rung between separate subintervals of P. For a rung split it at all of its visits to P. A consecutive piece either closes on P or is a common edge.

### Getting an interval in the correct metric

Use [the gap extraction](gap_leaf.md) with physical coordinate bins on P but contacts and cuts only at logical sites. For clarity take \(q=\lfloor B^{1-\sigma/2}\rfloor\). The jumps (7) on P and on rungs are \(o(q)\), and \(q=o(g)\). Clean \(X'\) protecting P before deleting the connected pieces as above. Use a richness threshold \(C_*[q+(1+B/q)^4]\) in **numbers of disjoint ears**, with \(C_*\) sufficiently large for the fixed number of omitted pieces.

Here a P ear excludes edges of P itself. For a rich pair of bins there are two disjoint true P ears of price at most q with first-bin tips separated by more than \(4q\) in the \(a_e\) metric. They can avoid two earlier such ears with tips outside both bins. Here are the checks adapting the [two-rail extraction](gap_leaf.md#an-extraction-on-two-rails).

* The earlier ears cost at most \(2q+2\) logical sites, so first discard candidate ears meeting them. More than \(4q+1\) short candidate ears suffice by the separation of logical sites in the physical coordinate. Otherwise restrict to initial and final quarters of the long candidates and separate their second-bin ranges by the median cut of that proof. The first-bin ranges are separated by more than \(4q\).
* In each of these two groups the monotone-rung proof above forces a short passage in an isolated private original component. Indeed if there were none, its proof with either metric would give \(O((1+B/q)^4)\) long candidates. The same-rail fan uses a logical site at distance at least \(q/3\) on both sides, possible by (7). The isolated component avoids all deleted pieces and the rest of P. Its contacts lie within the selected ranges by the rung-index bound. Thus the short passage is a P ear in G. Distinct groups cannot use the same isolated component, and a previously chosen ear cannot enter it without touching the two rails.
* Use \(\lceil50p/g\rceil\) equal coordinate bins, assigning boundary sites consistently. Their actual diameters are between \(g/100\) and \(g/40\) eventually, by the negligible maximum jump. The two-ear reversal and four-ear comparison in [the leaf argument](gap_leaf.md#a-leaf-of-a-noncrossing-dissection) use **the actual physical lengths**. A saving between zero and g contradicts the gap. Therefore the rich pairs form a noncrossing graph, with no edge skipping just one intervening bin. The bin strictly inside a shortest nonconsecutive rich edge has only consecutive rich neighbors. When there is no such edge use any bin.
* Take the middle half in coordinates of this bin for I. To the near portions of the same bin set aside as labels the sites within distance q from the respective interval ends, costing \(O(q)\). A rich pair from I to either remaining portion or either immediate neighbor is impossible by a short ear. The other bins are already nonrich. Menger and the restoration in [gap extraction](gap_leaf.md#retain-only-the-required-damage) give a section F with \(F\cap P=I\), its original tail labels and the connected deletions as labels. The loss and label bill is
\[
 O\big(B^{1-\delta}+(1+B/g)(q+(1+B/q)^4)\big)=O(B^{1-\mu}),
       \qquad \mu=\min(.05,\delta/2,\sigma/4).
\]
The diameter of I in coordinates is \(d=\Theta(g)<g/10\). It is geodesic in F for the \(a_e\) metric, since a shorter traversal would produce a positive saving below g. This does **not** establish that I is an unweighted logical geodesic.

Apply the disjoint-cell proof with this \(\mu\), its corresponding \(\nu,\tau\), and any fixed \(0<a\le\tau\). In particular \(1000\tau<\sigma\), so (7) suffices even at the smaller gap test \(q'=\lfloor\Delta/2\rfloor\) in (4). In an isolated private component avoiding the old tails and the deleted pieces a passage costing at most \(q'\) would save a positive amount below g. This verifies the original-private-component condition. Cell lengths are \((1+o(1))h\) in **minimum physical prices**. The original P tails and outside return furnish a real outside path for each cell. These conclusions through the two cuts and simultaneous shortening use the polynomial input, without any further completed distance theorem.

### Every interior cell of a large physical gap is occupied

Use the [short-path estimate](dyadic_sweep.md#total-price-of-every-short-logical-path-on-a-circuit) with exponent \(\chi\) and the [arbitrary-return theorem](logical_arbitrary_return.md) with exponent \(\Xi\), the \(\xi\) in that result. The dependency order matters. The short-path argument uses only occupation with a connected exterior of small order. The arbitrary-return theorem next uses the logical displacement result above. Neither uses this physical-gap conclusion. In particular no general bound for distance after an arbitrary connected deletion of small order is needed.

Choose
\[
             \zeta=\min(\tau,\Xi(100\tau)),\qquad
             \chi_*=\chi(\min(\zeta,\delta)),\qquad
             0<a<\min(\tau,\chi_*/4)
\]
before making the cells. If a cell is unoccupied, clean its access to all Y by the same Menger cut and restoration used for (5). Its damage is \(O(B^{1-500\tau})\), its real outside return survives, and its terminal distance in the \(a_e\) metric is still \((1+o(1))h\). By the arbitrary-return theorem at \(100\tau\) its shortest **logical** route has length at most \(B^{1-\zeta}\). This route has the genuine outside return, so its total slot maximum in X is at most \(B^{1-\chi_*}=o(h)\) by the short-path result. Indeed \(h\gtrsim g/B^a\) and \(g\ge B^{1-o(1)}\). This contradicts the minimum-price distance. Every cell is therefore occupied. The proof covers the initial gap above an artificial zero as well.

## Boundary of the transfer

The direct logical conclusions through empty runs use only the polynomial input and the stated actual-slot, order, damage and projected cycle hypotheses. The physical-gap occupation test additionally uses the two results specified in that last step. A weighted-geodesic gap cell need not have a prescribed number of logical steps. The conclusion gives independent short exits in every cell. It does not give a quantitative bound on the remaining gaps between successive actual prices.
