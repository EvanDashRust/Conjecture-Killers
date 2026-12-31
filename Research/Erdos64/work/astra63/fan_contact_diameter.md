# Approaching a private component while bypassing its other contacts

31 December 2026 UTC. An extension of [fan thinness](fan_thinness.md). It bounds **all** distances inside the component with its contacts restored as vertices. A path witnessing a short distance there is not asserted to have no intermediate contact visits. The [ordered placement](fan_height_dual.md) uses precisely this distinction.

## 1. Statement

In the ordinary logical setting strictly below N let \(G=R-e\) be the genuine opening, C a simple logical circuit of R through e, and X,Y,Z a minimum-total logical fan from three different sites of C to v, off C except at the starts. Orient the three arms from C to v. Let A consist of the arms and C. Call contacts on the arms except at their ends **ordinary**, and other contacts, on C or at v, **boundary**. Off A take n different open components \(U_i\) with all their original contact incidences (and full physical slots). Let \(H_i\) be the connected logical graph on the open component and all these contacts, with no edges between contacts. Denote the largest physical terminal interval width at the ends of e by w, with L and B bounds on logical simple path lengths in G and individual slot maxima.

Take \(n\to\infty\) and a scale D with
\[
     n^{1-\epsilon/32}\le D\le n,\quad
     L\le n^{2-\epsilon},\quad w=O(D),\quad
     \log(2+B)=n^{o(1)},\quad 0<\epsilon<1/4.
\]
There is no matching assumption on the components' contact sites.

* Suppose \(|C|=o(D)\) and a function f on G changes by at most one on logical edges. For any fixed \(c>0\), only \(o(n)\) of the components have an ordinary contact and a boundary contact whose f-values differ by at least \(cD\).
* For components meeting at least two different arms at ordinary contacts and having no boundary contacts, no upper bound on \(|C|\) is needed. Except for \(o(n)\) indices the contact sets have intrinsic diameter \(o(D)\) in \(H_i\), uniformly after subselection.

The first claim also works for separate heights at different components, provided they are 1-Lipschitz in \(H_i\) and the set of heights of their boundary contacts can be covered by a bounded number of intervals of length \(o(D)\). For global f these values are covered by the height range on C minus e, and the value at v.

## 2. The sparse contact set

Set \(T=\lceil n^{1-\epsilon/8}\rceil=o(D)\). On each open arm, take a maximal family of triples of contacts from the individual components, one triple per used component, all designated sites distinct. In each triple require the three sites pairwise separated by at least T in **logical position along that arm**. Every proper passage between them costs at least their gap in logical steps by minimum total fan length. The [three-tip traversal](three_tip_path.md#1-statement) gives \(L\ge c_\epsilon T r^{1-\epsilon/4}\) for r such triples on one arm, hence \(r=O(n^{1-\epsilon/2})\).

Put all designated sites in S and discard all used components. Independently repeat the selection using separation at least T in **the heights for that component** rather than along the arm. The same bound holds by the height inequality on \(H_i\), since the internal passages in each test use only its own graph. For the second assertion choose the heights in advance as distances from a contact at one end of a diametral contact pair in \(H_i\). These functions need not agree on shared sites. Include the new designated sites too and discard the new used components.


We have \(|S|=o(n)\). In each surviving component the contacts outside S on each arm fit in two intervals of radius T in logical position, by maximality in the first selection. Under either set of assumptions this bounds the number of *all* contacts, including those in S, by \(O(T+|S|)+o(D)=o(D)\). Also the ordinary contacts outside S fit in at most six intervals of radius T in their own heights, by the second selection. We used two selections because contacts close on the arm may be distant within \(H_i\).

## 3. Choosing the two arrivals

Suppose a linear list violates either assertion at a fixed positive fraction of D. Fix the roles of the at most three arms by passing to a linear sublist. We describe a legal route, always closed by the arc of C through e and then opened at e. Its two entries into \(H_i\) will be contacts p,q at height separation \(\gtrsim D\). All estimates refer to the height function of i.

In the second assertion choose p,q on different arms with such separation. If the diametral pair is on a common arm, compare with any contact on another. For the first assertion do this too whenever the heights on the ordinary contacts have diameter at least \(cD/3\). In this case with several ordinary arms the pair can be taken on different arms at separation at least \(cD/6\). The two prefixes from C give the arrivals. When there is only one ordinary arm, on the first assertion always use the far boundary pair as follows instead.

In the other cases of the first assertion use p on an open arm X and q a boundary contact at height difference at least \(cD\), with the following possible decrease to \(2cD/3\). If q lies on C, prefer an ordinary arm whose start differs from q, changing p if necessary. Such a change is needed only when there is more than one ordinary arm and the ordinary height diameter is below \(cD/3\). Use the prefix of X from C to p and close from q. If q is the sole ordinary arm's own start on C, take the suffix from p to v and a different arm back to C. That arm has no ordinary contact with \(U_i\). If q is v, use the prefix to p and another full arm back to C. In this last case the ordinary contacts, if present on more than one arm, have height diameter less than \(cD/3\); we can choose the intervening height interval away from them. If there is only one ordinary arm the full returning arm has no ordinary contact.

In every case choose an interval \(J_i\) strictly between the heights of p and q, of length \(\gtrsim D\), avoiding all boundary heights and all heights of ordinary contacts outside S. In the v case with more than one ordinary arm avoid the whole ordinary height range as well. This is possible by §2, using a middle subinterval with a fixed margin to the specified ends. In particular each access along an arm to p or q can see a contact of i with height in \(J_i\) only at S positions. A whole returning arm or the closing arc can see none. The intervals \(J_i\) need not be common between records.

## 4. Entering without crossing the height interval

Roles and orientations of the at most two arm accesses are now fixed on the list. Treat one access on X going from the appropriate end toward the target \(p_i\). Other than a possible whole returning arm there is no second access on that rail. If this segment has no i-contact with height in \(J_i\), use it as is. Otherwise let \(a_i\) be the **first** such contact, strictly before \(p_i\). It belongs to S.

Partition the ordinary rail positions into the singleton sites in S and the intervening gaps, in the specified direction. In each part group the records needing this bypass by membership of \(p_i\) in that part. Set aside the first two records in increasing \(a_i\) order within each such group, breaking ties arbitrarily. This costs \(O(1+|S|)=o(n)\) indices. Every other i needing the bypass has two possible helpers j with
\[
         a_j\le a_i < p_i,\qquad
         p_j,\ p_i\ \text{in the same part}.
\]
Here coordinates are read in the access direction. Use the old rail to \(a_j\), a proper passage in \(U_j\) to \(p_j\), and the rail from \(p_j\) to \(p_i\) in either direction, possibly trivially. This is simple because \(a_j\) precedes both positions. The last portion has no S site except possibly the common target of a singleton part. The open passage has no other contact visit. Thus the new access encounters at most **one** i-contact with height in \(J_i\), namely \(a_i\) if \(a_j=a_i\).


Make these selections for both accesses when two are needed. For the actual test at i choose different helpers, possible by having two choices per access. A record set aside as a helper may still be used for that purpose even if itself set aside on the other rail. The two resulting accesses are disjoint since their rails are different and their helpers are different open components. The other fixed parts of the route still occupy only the unused arms and C. There is no use of a second occurrence of a common target within one test.

## 5. The isolated thinness test

Adjoin to \(H_i\) just the two actual tails just constructed from the marker ends to p,q, including the required portions of C minus e. They have no internal meeting with the open part of \(H_i\). Let F be their union with p,q deleted. Some contacts of \(H_i\) can be on F. The height interval \(J_i\) contains heights of at most two such contacts. All open sites retain all their stars. Outside F at most the \(o(D)\) contacts are damaged. Other sites of F may all be damaged.

A shortest p,q path in this graph off F exists by open connectivity. It extends by the two tails to a true route between marker ends. It uses only \(H_i\), so passes through a site h in a fixed positive fractional subinterval of \(J_i\) at height distance \(\gtrsim D\) from p,q and every contact on F. Any path from h to F must stay inside \(H_i\) up to a contact on F or go through p or q before entering the tails. Thus in this graph h has actual logical distance \(\gtrsim D\) from \(F\cup\{p,q\}\). The price width of the whole terminal graph is bounded by w, since it is an actual subgraph with the original marker terminals. We have \(L\le D^{2-\epsilon/2}\) eventually.

This contradicts [sparse thinness](fan_thinness.md#8-sparse-damage-and-auxiliary-terminals), using the following detail of its proof. The sparse-damage assumption is only needed **outside** F. Indeed F is a union of at most two paths here. In the initial cuts and distances use the original proof with F included. The isolated sections of §3 there miss F by distance. The through cores of §4 and the private sides of §5 are formed **off** the union of the tested rail and F. Every contact used on F in the later comparisons is an exterior site, either available only at its specified last incidence or kept as part of a prescribed actual route. For the initial cut to F use a vertex cut allowing the final tips as there, so an uncut component with ordinary rail neighbor has no F incidences except to the cut. The losses requiring intact stars concern only open parts of these components, or the stated local rail sections. No degree condition was used on other sites of F. This permits the possibly long true tails with arbitrarily many missing stars on the tails themselves.

The first assertion follows. For the second, discard the \(o(n)\) exceptional indices at a threshold tending to zero sufficiently slowly. This gives the uniform version. The proof controls distance in the full \(H_i\), and does not turn a walk through several contacts into a proper single crossing.
