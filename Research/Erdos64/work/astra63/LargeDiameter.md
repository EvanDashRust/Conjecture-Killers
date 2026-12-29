# Excluding large diameter in a compressed pair of paths

29 December 2026 UTC. Written asymptotic argument for the [independent flexible sites](GeodesicContacts.md#independent-prices-for-two-passages-through-a-flexible-site). All passage prices here are the independent per-turn references there. The upper bound on individual gaps matters in this version.

## Setting

Let \(H\) be the union of two Hamiltonian paths on the same \(n\) sites with the same two end sites. Distinguish parallel edges. Each edge is a private gap between different ports of flexible sites, of fixed price between \(100b\) and \(W\), where \(W\ge100b\) tends to infinity. Every gap bit is zero after coloring as in [flexible sites](FlexibleSites.md#compression-parity-and-a-stable-reference-length). Turns use the separate references at most \(21b\), and at each site complementary turns are independently realizable. Thus a closed trail gives a simple physical cycle and is tested for all the allowed variants. No such test may include a power of two of size at least four.

The common end sites have degree two and all others have degree four. For every proper nonempty vertex set avoiding both common end sites, there are at least four edges leaving it. Each of the two paths contributes at least two. This precise form, not a bound across cuts separating the two common end sites, is the cut hypothesis used below.

For every fixed \(a>0\), along
\[
                       \log_2 n \gg (\log_2 W)^{3.1}              \tag{1}
\]
with ratio tending to infinity, there is no geodesic \(P\) containing \(m\ge n/W^a\) vertices. A geodesic here is a minimum reference walk between specified sites, omitting turns at its two ends as in [the geodesic estimate](GeodesicContacts.md#geodesics-in-the-compressed-graph). It is a simple path. In particular this excludes ordinary hop diameter at least \(n/W^a\), since a shortest reference path is no shorter in edge count than the hop distance.

Throughout the proof an Euler tour or trail refers to the compressed graph. The lift at a repeated site has two distinct physical tracks. Gap prices and chosen turn references add along a specified tour, independent of other visits. For a closed trail of reference length \(F\), with \(F/W\gg b^5\) and the ratio tending to infinity, every even integer within \(F/(8W)\) is available. Indeed each gap and its following turn cost at most \(2W\), so the number of passages is at least \(F/(2W)\) and the [paired price argument](GeodesicContacts.md#independent-prices-for-two-passages-through-a-flexible-site) applies.

## A scaled contact estimate

Delete the edges of \(P\) but keep its sites. There is a single component with odd sites, the two ends of \(P\). Choose one open Euler trail on it between these two sites, and an Euler tour on each other component with edges. Write \(w_i\) for the total reference of the chosen trail or tour, and call the sites of \(P\) belonging to that component its contacts. At an interior degree-four site of \(P\) the residual degree is two, so this is a single occurrence on the residual tour. The common degree-two end sites of \(H\) and the ends of \(P\) will be set aside. We have
\[
                          \sum_i w_i \le 4nW.
\]
For any two contacts of one component, their span on \(P\) has reference length at most \(w_i+100b\) by shortestness, including a harmless endpoint allowance. An arc of that tour between the two contacts may be used for the comparison. These estimates also hold for the component with odd sites by using its trail.

Put \(\lambda=\log_2 W\) and \(V=2^{\lceil\lambda^{2.05}\rceil}\). For any dyadic \(R\ge2\), divide the rank order of the \(m\) sites of \(P\) into bins of \(R\) consecutive sites. For each fixed \(c>0\), the components with \(w_i> VR\) together touch at most
\[
                            O(nW^{1-c}/R)                         \tag{2}
\]
bins, with repetitions allowed in this upper count. Here and below there may be one final partial bin.

To see this, fix such a component, omit a starting site if the tour was cut open there, and omit exceptional endpoints if necessary. Keep one contact in every other occupied bin, so distinct chosen contacts are at least \(R\) positions apart along \(P\). With \(k\) of these contacts, use the notation \(x,y\) of the geodesic estimate in trail order. Divide both coordinates by \(R\). The \(y\)'s after division have gaps at least one by the span lower bound \(100bR\) on \(P\) and (2) of that estimate. The coordinate and cycle-reference errors are \(O(b)\) after division. For any two chosen contacts at index separation \(j-i\) the closed trail includes the whole intervening part of the Euler trail, of reference at least \(R(j-i)-O(b)\). It therefore has at least \(R(j-i)/(4W)\) passages when \(j-i\) exceeds a sufficiently large fixed power of \(W\). The unscaled test then supplies any power of two within \(R(j-i)/(16W)\) of its reference. A dyadic target after scaling is legitimate because \(R\) is a power of two.

Apply [the metric estimate](GeodesicContacts.md#a-metric-estimate) with \(N\) the next power of two strictly above \(w_i/R\), with \(A=W^{10}\), and with the permitted radius reduced to \((j-i)/(16W)\). Specifically take \(\epsilon\) smaller by the factor \(100W\), and discard \(\lceil1000Wt\rceil\) end candidates per coarse subinterval instead of \(\lceil100t\rceil\). The total discard bound is no larger than before, the matching and slope estimates are unchanged, and the refinement count now gives
\[
           \log_2 N=O\big(\log_2(2W)+
                          (\log_2(2N/k)+\log_2(2W))^2\big).
\]
Only the occurrence of scaled powers is needed in that proof. If \(k\ge N/W^c\) for fixed \(c\), this contradicts \(\log_2 N\ge\log_2 V\). A bounded number of omitted contacts is absorbed since \(N>V\). Hence the occupied bin count is \(O(w_i/(RW^c))\) for every such \(i\). Summing proves (2).

## Nested blocks and the price band

Let \(J=\lceil\lambda^{1.05}\rceil\), and for \(j=0,\ldots,J\) put
\[
            r_j=V^{2j+1},\qquad R_j=Vr_j,\qquad
            r_{j+1}=VR_j,\qquad g_j=r_j\,2^{\lfloor(\log_2 V)/2\rfloor}.
\]
Use aligned dyadic rank blocks of size \(R_j\) on \(P\). The central part of a full block omits its first and last \(g_j\) sites. Every block of level \(j\) lies either entirely inside or entirely outside the central part of any full larger block meeting it. Also \(g_j\gg r_j W^C\) for every fixed \(C\). We use the symbol \(r_{J+1}\) only for the final threshold. All these scales are \(o(m/W^C)\) by (1).

A block is clean at its own level if it is full and meets none of the following sites.

* Contacts of any component with \(w_i>r_{j+1}\).
* The common end sites of \(H\) and the ends of \(P\), and contacts of all components containing any of these at most four sites.

The omitted sites from dirty blocks are \(o(m)\) **even summed over all levels**. Indeed (2) applies at \(R_j\), and \(c\) may be taken larger than \(a+5\). Each exceptional component of smaller price touches at most \(O(1+r_{j+1}/R_j)\) blocks by the span estimate. Final incomplete blocks also cause negligible loss. Central omissions at all levels cost \(O(Jm/\sqrt V)=o(m)\).

Call a level-\(j\) block admissible if it is clean and lies inside the central parts of clean blocks at every larger level. Let \(G_j\) be the union of the central parts of all admissible level-\(j\) blocks. These sets increase with \(j\). Moreover **every site** of an admissible level-\(j\) block is in \(G_{j+1}\), for \(j<J\), even when the site is outside the central part at level \(j\). We have \(|G_0|\ge m-o(m)\).

Let \(S_j\) be the sum of \(w_i\) over the components with \(w_i\le r_j\) touching \(G_j\), counting each once. Here \(S_0\ge m/2\) eventually. In fact each contact remaining in \(G_0\) has residual degree two. Components above \(r_0=V\) touch \(o(m)\) individual sites by the same scaled contact estimate at \(R=1\) (or the unscaled estimate at \(V\)). Each counted contact uses one passage and each tour has at least as many units of price as contacts. For \(R=1\) one may retain every third occupied bin to give the spacing margin in (2).

The sequence \(S_j\) increases to at most \(4nW\). Since \(J/\lambda\to\infty\), there is a level \(j<J\) with \(S_{j+1}-S_j=o(S_j)\). Fix it and write \(S,r,R,g\) for \(S_j,r_j,R_j,g_j\). Call the counted components short. Give each short component's **whole price** to just one of its contacts in \(G_j\). Let \(S_B\) be the total assigned to an admissible block \(B\). These charges sum to \(S\). Call a component medium if it has
\[
                          r<w_i\le r_{j+1}
\]
and touches any admissible block. Every medium component is counted at level \(j+1\), and none at level \(j\). Thus their total price is \(o(S)\). A component of price at most \(r\) meeting an admissible block only outside \(G_j\) need not be charged. Its price still satisfies the same upper bound on a small step.

## Paying for full and partial overlaps

The following insertion observation will be used twice. Given a closed trail already using a portion of \(P\), take unused closed residual tours with a contact on that portion. Require their edges to be disjoint from the current trail and each other, and use a different such contact for each. One can insert each entire tour into the closed trail at its contact, joining two tours by changing the transitions there. Every other visit on the added tour uses its original transition. Extra contacts with the existing trail cause no problem because the two visits use complementary pairs of incidences. A residual component is disjoint in vertices from every other residual component. The increase in reference for an insertion lies between \(w_i/2\) and \(2w_i\). Indeed only two old and two new turns at the joining contact are compared, each at most \(21b\), and a closed tour has at least two gaps of price at least \(100b\).

In particular, start with reference \(F\gg rW\) and insert such tours of price at most \(r\). If the available sum of their prices exceeds \(2F\), a power is forced. The reference passes a power between \(F\) and \(2F\), in steps at most \(2r\). The passage count on the relevant closed trail supplies the reference interval of radius at least \(F/(8W)>2r\). Here \(F/W\gg b^5\) since \(r\ge V\).

For a medium component let its span be the interval of \(P\) from its first to last contact. If this span contains a whole admissible block, close the entire span by one arc between its extreme contacts in its residual tour. This is a closed trail with reference at most \(3w_i\) by shortestness and the end-turn allowance, and at least \(100b(R-1)\gg rW\). Insert the short components assigned inside all admissible blocks contained in this span. Their total charge is at most \(6w_i\), by the preceding observation. Consequently the blocks contained in **any** medium span have combined charge \(o(S)\).

On all other admissible blocks each medium component can meet at most two blocks, the partial overlaps at the two ends of its span. Thus the total, summed over these blocks, of the prices of medium components meeting a block is \(o(S)\). The blocks with \(S_B<R/10\) together have charge at most \(m/10\le S/5\). We obtain a remaining block \(B\) with
\[
                 S_B\ge R/10,\qquad
                 \sum_{\text{medium }i\text{ touching } B} w_i=o(S_B). \tag{4}
\]
This accounts for full tour prices rather than assigning a fraction of a long component's price to a single use.

## A chain covering part of the block

Use the spans of **all** residual components touching \(B\). They are closed tours of price at most \(r_{j+1}\). At most one cut between successive sites of \(B\) is uncovered by these spans. Otherwise take the nonempty subinterval between two uncovered cuts and all the residual components meeting that subinterval. Each such component has all its contacts in the subinterval. The resulting vertex set has just two edges leaving it, along \(P\). It avoids both common end sites by cleanliness, which violates the four-edge test. There are no missing isolated residual sites inside the block because every such site had degree four before the deletion.

The possible uncovered cut splits \(B\) into at most two runs. Take a run with at least \(S_B/2\) assigned charge. It contains an assigned site in the central part of \(B\) and reaches at least one end of \(B\), so has at least \(g\) sites. Choose a minimum-cardinality chain of spans covering every cut of this run. All intervals used come from components touching \(B\), even if some of their extreme contacts are outside \(B\). Index the spans by increasing left endpoint as \(I_i=[a_i,b_i]\), \(1\le i\le k\), reindexing the components and prices \(w_i\) accordingly. Distinct components have distinct endpoints. By minimality no span is nested in another, successive spans overlap and nonconsecutive spans do not overlap. Thus
\[
            a_i<a_{i+1}<b_i<b_{i+1},\qquad b_i<a_{i+2}
\]
when the indices exist. With a single span take the evident one-interval version. In particular the hull \([a_1,b_k]\) covers the chosen run. Write \(U=\sum_{i=1}^k w_i\).

## Three paths through the chain

Split each chosen residual Euler tour into two edge-disjoint trails from \(a_i\) to \(b_i\). These two pieces include every edge of that tour. Set \(b_0=a_1,\ a_{k+1}=b_k\). Layer \(i\) consists of the two trails just obtained and the **forward** part of \(P\) from \(b_{i-1}\) to \(a_{i+1}\). Between layers \(i\) and \(i+1\) there is one **backward** part of \(P\) from \(b_i\) to \(a_{i+1}\). All these parts together use the entire hull on \(P\) once.

They concatenate into three edge-disjoint trails from \(a_1\) to \(b_k\). At \(b_i\) send one of the two arriving tour trails forward onto the next forward part of \(P\), and the other backward along the specified overlap to \(a_{i+1}\). There it and the forward arrival at \(a_{i+1}\) start the next two tour trails. These choices can be arbitrary. Additional intersections at sites do not identify any edges. Each visit specifies its two ports, and no site can be visited more often than its available degree allows. Call these three trails the strands.

Any two strands give a single closed trail, by reversing one. For any consecutive range of layers \(p,\ldots,q\) they also give a single closed trail with ends joined at \(a_p,b_q\). Restrict the two strands to those layers and their intervening transitions. At the start, if one of them is the forward part of \(P\), extend it back to \(a_p\) by the overlap \(P[a_p,b_{p-1}]\). At the finish extend a forward strand from \(a_{q+1}\) to \(b_q\) in the same way. These are endpoint overlaps omitted from the interior of the range. With \(p=1\) or \(q=k\) the corresponding extension is empty. The two used trails have no repeated edge and all local state choices are simultaneous. This construction also works if an omitted third strand meets the two selected ones many times.

The sum of the gap prices along \(P[a_i,b_i]\) is at most \(w_i+100b\le2w_i\). It follows that \(U\) is at least half the gap bill of the whole hull, hence \(U\gg rW\). Conversely a closed trail formed from two whole strands has reference at most \(10U\). Indeed the gap bills from the tours total at most \(U\), those on the hull at most \(2U\), and each actual turn costs less than one gap.

## Two ways to reach the target

**When \(U\ge S_B/1000\).** Fix two strands whose total gap bill is greatest. It is at least \(U/3\), since together the three cover all the tours, their summed gap bill is at least \(U/2\), and two of the three suffice to retain two thirds. For these two strands in their forward direction assign the gap prices and the charges for turns following gaps to the corresponding layer. Assign the overlap between layers \(i,i+1\) to layer \(i\). Do not yet count the two closing turns. Let the cumulative sums be
\[
                          0=F_0<F_1<\cdots<F_k=F.
\]
We have \(F\ge U/3\), and \(F_i-F_{i-1}\le10w_i\). Indeed the forward portion and the following backward overlap both lie inside \(I_i\), and the tour portions cost at most their whole tour bill before any new turns. The closing reference for the subchain from \(p\) through \(q\) differs from \(F_q-F_{p-1}\) by \(O(w_p+w_q)\). Only the two end overlaps and boundedly many end turns change. All interior visits, including two separate visits at one site, retain their individual charges.

Mark an interval \([F_{i-1},F_i]\) bad if its component is medium. These intervals have total length \(o(F)\) by (4). Take a dyadic \(D\in[F/4,F/2]\). There is a real \(z\in(0,F-D)\) such that \(z,z+D\) both lie strictly inside good intervals. Indeed the two forbidden translates cost \(o(F)\) measure and endpoints form a finite set. Call their indices \(p,q\). Both corresponding tour prices are at most \(r\). The subchain just constructed has reference \(D+O(r)\). It has radius at least \((D+O(r))/(8W)\gg r\) since \(F\ge U/3\gg rW\). This forces the true dyadic \(D\).

**When \(U<S_B/1000\).** The assigned charge in the chosen run from short components **outside** this chain is at least \(S_B/2-U\). Each such assigned contact lies internally on a unique portion of \(P\) used by one strand. Indeed it is not a boundary contact of a chosen tour. Assign that charge to the corresponding strand. Assign the physical gap bill on the hull to the strands using those gaps. Omit one strand whose sum of its fractions in these two assignments is at most \(2/3\), which is possible by averaging. The other two strands retain at least one third of each total.

Close those two strands across the entire chain. Their reference \(F\) satisfies
\[
                       100b(g-1)/3\le F\le10U.
\]
In particular \(F\gg rW\). The unused closed short tours with assigned contacts retained on this trail have price at least \((S_B/2-U)/3>2F\). Their edges are unused because they come from distinct residual components outside the chain. The insertion observation forces a dyadic again.

This proves the stated large-diameter exclusion. It uses no artificial extra edge at a boundary. It does depend on the shared ends of the two spanning paths, the upper and lower gap bounds, and the strengthened independent turn menus. In particular no assertion about an arbitrary graph of minimum degree three follows just from this proof.

[Control](check_large_diameter.py) checks small covering chains, route restrictions, and the incremental counts against explicit transitions. [Receipt](check_large_diameter.txt). These tests exercise the topology and arithmetic inequalities rather than certify the asymptotic statement in a proof assistant.
