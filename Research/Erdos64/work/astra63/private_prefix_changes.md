# Short returns with a private initial change

30 December 2026 UTC. This applies the [ordered rails](five_rung_windows.md) and [two free turns](ordered_donor_turns.md) to the adjustable prefix outcome of [the first inner test](first_bare_rung.md). In particular the whole components outside the path can be shared between records. The initial part where a length changes must have the specified separation.

## 1. Statement

Use the stopping rail A, common initial nonbare cut and terminal width w of [the placement](far_bare_returns.md). Let
\[
       d=2^{(\log_2 m)^a},\quad 0<a<1,\qquad
       F=2^{(\log_2 d)^{10^{-8}}}.
\]
Besides the initial deletions with a fixed power saving in m, allow another \(O(m/d^2)\) deleted sites. Put them all in H and call a surviving A site a terminal for this proof. Retain A itself for actual price tests. All proper returns off the cut are bare.

Take disjoint records with two distinct tips x,t on A, at logical separation at least d, missing the cut and the protected ends. Each offers two proper returns of prices at most F differing by one or two. They are made as follows.

* A first part links x to a specified site v of the return, possibly t. Take both prices by varying this part, keeping the suffix from v to t fixed. In the logical graph off H, the open first part lies in a private connected region U meeting no A site and having **only** x,v as outside neighbors. Both choices are in this region with those ends. At a minimum the first part has an open site on its selected original route.
* Include the suffix when checking disjointness between records. Each U avoids all other records, the suffix after v misses its U, and the different U's are disjoint. It suffices to have the [low-rank prefix geometry](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces). All through choices are actual paths. No restriction on how a link can intersect the open suffix is imposed.

Then the number of records is less than \(m/F\) for all sufficiently large m.

## 2. Extracting ladders

Use the [direct bin selection](five_rung_windows.md#3-a-ratio-scale-consequence) with \(F'=2^{(\log_2 d)^{1/10^6}}\) and \(B=\lfloor d/4\rfloor\). Discard the bins hit by H, a protected end or a nonbare step, at loss \(O(m/d)+m^{1-\Omega(1)}\). This uses that each bin contains at most B of the distinct tips. The analogue of the light-pair estimate with \(h=\lfloor B/(F')^{2000}\rfloor\) follows from [private menu projection](menu_projection.md#1-a-projection-for-private-link-menus). The two prices differ by one or two and hence no odd prime divides both. Its logarithm condition holds since \(F'\) dominates every fixed power of \(\log m\). Thus the light pairs account for \(O(m/(F')^2)\) records. Take disjoint heavy bin pairs as there.

For either row of the [five-rung table](five_rung_windows.md#1-a-four-port-calculation), take any one of its displayed layouts. It uses a rung. We can change just that rung by one or two, without changing ports, pairing or any other selected route. Each ordered pattern on a disjoint bin pair thus gives one genuine change. Among all such patterns retain the majority change size. The reserved exterior unit yields a consecutive interval. Hence only \(O(w+1)\) disjoint bin pairs can contain the pattern or its reflections or exchanges. The rest of the selection and plateau argument is unchanged. In particular we have the two alternatives for V and the same total rung bound as in (3) there.

We can require that x is on the same chosen rail X at every site of one ladder. Choose a majority orientation and discard ladders if needed. Explicitly each ladder retains at least half its rungs. Use \(V/2\) in place of V for the minimum ladder length, renumber the rungs, and keep the estimates in terms of the original V, allowing absolute constant factors. Write Y for the opposite rail.

## 3. A link blocking two rungs pays directly

Use both routes of each rung for marking interference. Its closed support here means their union, of at most \(2F+2\) sites. It need not contain all of U. Work with a vertex-disjoint matching of extra proper A-links off H as in [the cut proof](private_tripod_windows.md#cutting-despite-foreign-visits). Keep source margin 128, spacing 256 and same-ladder displacement at least 33, in rank units, using one unit of slack in bucket tests. A reserve at a source consists of ten given records strictly before it and ten after it, at rank distance from two through twenty. The two rail intervals spanned by each reserve avoid the rail intervals of the other reserves.

Suppose the link hits the **open supports** of two of its own reserved rungs. In the component off A and H containing the open link, both separating sites \(v_i,v_j\) of these two rungs must be present. Indeed if \(v_i=t_i\), the whole open support is confined to \(U_i\) with no route off A to another support. Otherwise every open support site is linked off A to \(v_i\), by its prefix or fixed suffix. This also deals with visits to alternate paths. We can find a simple path from \(v_i\) to \(v_j\) in the component using only the two supports and the link, by retaining an actual subpath of the connected union with A removed. This path avoids both \(U_i,U_j\) since each outside connection off A would have to repeat its sole joint. Prepend either prefix from \(x_i\) and append the fixed choice back to \(x_j\). Thus a one- or two-unit change is available at the same two X sites. Neither through route uses Y or another X site.

These real changes have disjoint X intervals. To keep their open paths private, thin by a factor \(O(F)\). Indeed draw a conflict from the held supports of a reserve to every other tested link intersecting them. The outdegree is \(O(F)\) since the link family is disjoint. The same bound holds on every subfamily, giving an independent set at the indicated cost by greedy coloring. No limit on how many reserves one link can enter is being assumed. The retained changes are simultaneous using ordinary X substitutions. The reserved unit gives \(O(w+1)\) of them, so at most \(O(F(w+1))\) links hit two or more of their own reserved rungs.

For every remaining link thin at the same cost against foreign hits, now holding the entire twenty-rung reserves. A surviving reserve loses at most one rung to its own link. Use [the other-link and same-ladder calculations](private_tripod_windows.md#cutting-despite-foreign-visits). Both the two possible pairings for the same-ladder case and each six-port strip for other links have a single moving traversal through a free range of ranks. When its prescribed sides differ, cross a surviving rung and use the change there. Otherwise move across one surviving rung and back on a second one, using the change on the first. There is room in the reserves, and the other traversals in that layout are outside this range. The final connected pairing and retention of the protected steps are those of the cited proof. The changes are made only after the pairing has been fixed. This costs \(O(w+1)\) simultaneous uses, and at most d original links per ladder when taking just one same-ladder link there.

Consequently the matching counts, and then the bucket cuts, cost
\[
               O(F(p+d(w+1)))=O(Fm/V),\qquad
               O(F(m/V)\log m)
\]
respectively for p ladders, using \(d=m^{o(1)}\). Mark also every bucket whose rung support meets the cut. Each cut vertex hits at most one such support. Include H in the final labels.

## 4. Using the actual two turns

We specify the transfer of [the two-turn calculation](ordered_donor_turns.md#2-local-supports) to these supports. It uses original neighborhoods with the enlarged constant margins of [the close-tripod transfer](private_tripod_windows.md#4-the-two-turn-proof).

* After the cut, any component touching an open part of one option of an uncut rung contains that open part. The two routes through \(U_i\) could have disjoint interiors if \(v_i=t_i\). In this case each of the two open parts has the very same two rail contacts on the one rung. Thus in either case a component meeting either route has the two contacts of that rung. Conversely an uncut rung touched by a local resource has its rank in the same bounded neighborhood by the cut. An endpoint arm or local bypass cannot interfere with either choice on a remote intact rung.
* The same-side bound, large opposite-passage extraction, the one-extra-bivalent donor comparison, and the disposal of a possible second rail visit use only the confinement of these resources. Every extra link, including a whole nondirect rung when used as a link, has been included in the tests. The long double-contact exchange still uses a single fixed price on each transverse strand. The full-star check when a pair of contacts separates the strip retains every interior resource just as before.
* At the two final outer turns take a common price \(p_0\) for the chosen fixed rung option, thinning to a common value at cost at most F and fixing the parity of the coordinate sum. Use \(2p_0\) for the two endpoint charges. On each interior candidate gap use two disjoint pairs of unused rungs for detours from Y across X and back. At one member of each pair the two choices differ by one or two. Fixing the other member, we get an actual change of two on that gap, by using either one two-unit change or both one-unit changes. This works entirely between the two endpoints where X is free. No ternary signed identity is required.
* Use \(P,B_0,N_0\) of the two-turn proof and initially take one candidate per \(\lceil P^4\rceil+1\) records, before price and parity thinning. These choices are made after the local endpoint tests and any second-tip bypasses. Each two-rung detour uses the local positions near a good assigned rung, so its deviation from Y costs \(O(P+F)\). The deviations of the chosen baselines per candidate gap are \(O(P^2)\), whereas its coordinate separation is at least \(P^4\) up to rounding. The candidate density in the entropy calculation is at least \(P^{-6}\), since \(B_0^2 F=o(P)\). The common-price term is \(O(F)\). The modified tolerances and resulting power opening in [the close-tripod transfer](private_tripod_windows.md#4-the-two-turn-proof) apply. The extra factor F on the cut losses is \(V^{o(1)}\).
* The full-star contradiction in [the final strip](ordered_donor_turns.md#7-finishing-with-bare-interior-stars) is on the original A intervals. A whole component retained there contains only bare proper-return edges, since it has no contact with the cut and cannot hang by a single site in the 3-connected completion.

This proves §1. The nontrivial isolation used at the start is the separation of the **initial** changes. For unrelated adjustable paths, a link joining two interiors might remove every length choice when it takes the two tails toward X. The present proof does not ignore this issue.
