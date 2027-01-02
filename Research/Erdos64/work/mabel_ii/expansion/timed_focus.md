# One trajectory sends almost a full marginal price to a single vertex

2 January 2027 UTC. The [long-gate proof](timed_prices.md) forced many arms to a high vertex, but their starts could be scattered on unrelated rails. Here we force almost the whole marginal exponent at one label **on one path**. We first pack possible arms, set a small random list of labels aside for exchanges, then run the transport argument. A uniform test on the list applies even to a trajectory chosen after seeing it.

## 1. Statement

Use the hypotheses and notation of [the repeated-visit linkage](timed_prices.md#1-result-and-inputs), with its strict numerical and physical inputs. Add the [mixed window test](mixed_savings.md), in particular [the ordinary star count](../../astra63/signed_star_count.md) and [the colored integer calculation](colored_savings.md). The argument also applies to the [single rank payment](expander_actual_lows.md#6-all-time-intervals-can-share-one-rank-payment) with a physical 2-connected K and \(z_K=o(M)\) actual low sites in place of the missing-star hypothesis. In either version write G for the linkage graph. Unit changes are private in the host used for the service wave, which is K in the latter version.

Assume a feasible positive rank j, total minimum order M and certified marginal H satisfy
\[
                     H\ge n^\epsilon,\qquad jH\le M n^{o(1)}
\]
at a fixed positive exponent. There are \(M n^{-o(1)}\) short activated arms, disjoint in their starts and open supports away from their receiving sites, on one such linkage. Each receiving site y has the following additional property.

* One simple path P in G missing y contains at least \(H^{1-o(1)}\) of the starts sending arms to y. These arms with both choices are internally off P and disjoint away from y. The path has length at most \(4H\). Each arm has subpower prices and a unit pair at a bounded private network.
* The indicated starts are actual rail sites, in increasing time intervals along P except for ties in a single short interval. In fact the corresponding receiving site has duration at least \(H^{1-o(1)}\).

In particular one may first require \(H^{1-\eta}\) at each such y and \(M H^{-\eta}\) arms in total, at any fixed \(0<\eta<1/10\). The small losses in that assertion are made simultaneously. Paths witnessing different y need not be disjoint or realized together. No angle estimate after deleting only y is implied.

## 2. Initial packing and two tests on a small set of labels

Fix \(0<\xi<\eta/10^{10}\). In formulas below use p for the scale called P in the mixed window test, reserving P for a path. Put
\[
 p=H^\xi,\quad B=10^6,\quad L=\lceil p^B\rceil,\quad
 q=\lceil L^{1/3}\rceil,\quad K_0=L^2,\qquad
 W=K_0 L\left\lfloor\frac{H}{p^{200B} K_0 L}\right\rfloor.
\]
Use full time windows V of duration W with blocks of \(K_0\) intervals of length L and the same tail convention. Use \(r_0,r=p^{o(1)}\) of the wave, and all the original deep-start and clock conventions.

In each short interval I take one maximal packing of individual arms from deep sites to rail sites y **straddling a boundary of V**, with disjoint starts and open supports, as in [the arm definition](timed_linkage.md#3-expansion-or-a-supply-of-concentrated-arms). No lower group size is imposed. Write \(f_{I i y}\) for the count at incoming rail i and receiver y. Use a dot for summation over an index. Overall
\[
                       f_{\cdot\cdot\cdot}\le M .
\]
Indeed starts in different intervals are distinct and all open supports are confined to their own interval. Straddling sites cannot be starts in any interval and miss the open supports. By interior clock overlap and the old shortening argument the owner's rail is different from the starting one. There are at most \(2j\) candidate y per I.

Enable each such site y independently with probability \(p^{-20}\), **once globally**. Fix an outcome meeting both conditions below.

1. At most \(2p^{-20}M\) of the packed arms end at enabled sites.
2. For each short interval select either no rail or one rail. Let S be the union of all the different labels reached by packed arms from the selected entries \((I,i)\). For **every** such selection with \(|S|\ge H/p^{600000}\), at least \(|S|/(2p^{20})\) of these labels are enabled.

The first failure probability is at most half by expectation. For a fixed selection in the second test it is at most \(\exp(-H/(8p^{600020}))\) by the binomial lower tail. There are at most \((j+1)^{H/L}\) selections, and \(\ln(j+1)=O(\ln p)\). The union bound gives the required joint outcome. There is no random independence assumption about the choices of the eventual path.

## 3. A local estimate with starts restricted to J

Take all ordinary and active records, including the new records through y **contained** in V, from [the long window argument](timed_prices.md#2-which-arms-require-a-separate-payment). For any J of rail names and cover C as there we may replace \(f_I\) in its (2) by
\[
                       \sum_{i\in J} f_{I i\cdot}.                \tag{1}
\]
To see this, use the prepacking as initial hitting witnesses. Keep just its arms starting in \(J\cup C\), paying at most (1) plus \(L|C|\). Every possible arm from a deep start on \(J-C\) to a straddler of V is hit at a start or an open support site by these kept witnesses. Indeed it must meet the whole prepacking in this way by maximality. A hit only on witnesses from outside \(J\cup C\) is impossible. A common start is on the same rail. A common open site gives an ordinary connection by the two prefixes to it at cost at most \(2r_0\), missing all rails internally and contained in I. This works at a point of the private network outside the chosen route as well, using connected supports of order through \(r_0\) after omitting the final site. This would be an uncovered crossing.

Extend the kept list greedily as in the time wave. No additional arm to a straddler of V is needed. The remaining extra arms are bounded by \(O(q(jr+L|C|))\) by the comparisons for contained sites. The hitting-set conversion is unchanged, so (1) suffices. This argument also applies before summation in the joint wave of the actual-low version.

## 4. Updates and the price of available enabled arms

In addition to the records of §3, allow active swaps through enabled straddlers of V using two packed arms from different starting rails. On a common rail allow a loop through such a site if the old span is through \(L/(q-1)\). These use the same tips and receiving site for both choices, changing one arm by a unit. Carry mass one per rail as in [the prefix update](timed_prices.md#3-the-update-with-a-remembered-auxiliary-site). A block starts with all its weight unserved. Keep track of actual auxiliary visits across **all** windows. At a step write \(x_i\) for the unserved mass on i. For an enabled straddler y define
\[
                u_i(y)=\text{unserved mass on i with no prior visit to y}.
\]
Give an extra active record through this y at i,l weight \(\min(u_i(y),u_l(y))\), using \(l=i\) on a loop. Keep the old weights on all other records. Take the greedy matching in decreasing weight, E denoting the squared weight sum. There is still one record per matched end in the update.

Split off half of **each individual prefix** as idle, guaranteed to stay on its rail through I. On the other half do the following.

* For the old records, including auxiliary visits with site contained in V, use exactly [the previous update](timed_prices.md#3-the-update-with-a-remembered-auxiliary-site) on the rescaled half. A return arm to a previously visited such site gives service by an actual ear in V, as there.
* On a new record through an enabled straddler, of weight a, exchange \(a/2\) of the original mass in each direction using only free unserved prefixes, or change that much on a loop. That mass is available in the retained half. Serve it by the unit increase on this actual visit. There is no record of an ear across the ends of V.
* All unmatched or unexchanged mass stays on its own rail.

Call service by a real unit choice or an ear in V **first-type** service. On idle prefixes only, until service in this block, record the available arms of the fixed packing at the current rail to **disabled** labels. Once the recorded count for this prefix reaches \(\lceil K_0 L/p\rceil\), declare **second-type** service in this block. The path still stays unchanged. Counts restart at zero on the next block. For accounting retain also the list of all labels, enabled or disabled, at the entries where recording was done. Only disabled arms will be used as options through a shared label.

There is one outgoing unit of mass at every rail. Ordinary averaging on half the mass sends the coordinates to \((3x_i+x_l)/4,(x_i+3x_l)/4\) before any idle service. It drops the squared norm by \(3(x_i-x_l)^2/8\). On an active record of weight a at least one coordinate initially at least a decreases by at least \(a/4\), without increasing any other coordinate. Idle service only decreases coordinates. Hence
\[
                       \sum_{\rm block} E\le 4j.                \tag{2}
\]
Individual simplicity follows from [the owner check](timed_prices.md#4-individual-paths-and-private-ears), applied now to a straddler at **any** boundary. Neither earlier nor later use on its owner's rail is possible on a trajectory taking that swap or loop. The free-prefix condition prevents all auxiliary repetitions. An enabled visit with duration not contained in V uses off-rail sites only inside its own I. Its actual unit increase keeps exactly that vertex. Thus a first-type ear or increase and its alternatives stay on their portion of the path with the same support privacy across windows. A previously visited site of an ear recording is always a contained one. An enabled straddler cannot also be a contained auxiliary in any window.

For this paragraph use just the extra enabled records. In the following sum over I write \(E_I\) for E. We have
\[
 \begin{split}
   \sum_{i,y\ {\rm enabled}} f_{I i y}u_i(y)
            &\le 2jq+2L\sqrt{jE_I},\\
   \sum_I\sum_{i,y\ {\rm enabled}} f_{I i y}u_i(y)
            &\ll jH(q/L+1/\sqrt{K_0})
                              \le M/p^{650000}.                 \tag{3}
 \end{split}
\]
Here the restriction to enabled labels applies only to y. For each level \(0<t\le1\) keep arms with \(u_i(y)\ge t\). Ignore the ends of greedy matching records of weight at least t. Among the remaining starts no enabled y can receive q such arms, since two different rails or two close tips on one rail would give an active record of weight at least t disjoint from all these matching records. The ignored ends each cost at most L arms. Integrate and use (2). The last inequality uses \(jH\le M p^{o(1)}\).

## 5. Almost all length is served

Apply (1) at the common threshold \(J=\{i:x_i\ge t\}\) in each I and integrate. This requires covering only the old records of §3. The new records need not be covered. A greedy record f of any type responsible for covering an old record e has \(w_f\ge w_e\). For a crossing t is within \(w_f\) of a coordinate at an end of f, and for an old internal active record \(t\le w_e\). Thus the [integral bound](timed_prices.md#3-the-update-with-a-remembered-auxiliary-site) is still valid. The sum of the terms from (1) becomes
\[
                               \sum_{I,i} f_{I i\cdot} x_i,      \tag{4}
\]
with the incoming values at the respective intervals.

Enabled labels cost at most \(2M/p^{20}\) in (4). For disabled labels **half** this part of (4) equals the total weighted count recorded before or at service. Indeed exactly half the unserved mass on every rail is idle. Each individual trajectory records at most \(K_0L/p+1+L\) such arms per block since the last increment is at most L. Even across any splitting of weights this costs at most \(O(jH/p)=M p^{-1+o(1)}\) in total.

Keeping unserved length at block ends and charging the full tail, [the length calculation](timed_prices.md#5-the-price-count-along-the-path) with (2) now bounds its weighted total by
\[
 O\left(jW+(1+z+jr r_0 q)H/L+jH r_0 q/\sqrt{K_0}
                        +b+r_0 M p^{-1+o(1)}\right)=o(M).        \tag{5}
\]
Here the ambient z is subpower and \(b=o(M)\). For the actual-low version use the common integrated threshold in [the joint proof](expander_actual_lows.md#6-all-time-intervals-can-share-one-rank-payment). Replace the terms \((1+z)H/L+b\) by \(1+z_K+\tau_{s_K}(K)=o(M)\). The additional service does not increase any unserved length. Exchanges are of equal mass and loops still omit at most \(O(r+L/(q-1)+1)\) old edges. Thus total weighted length is at least \((1-o(1))M\), and individual length at most \(4H\). The weighted length is also at most \(M+O(jHr/L)=(1+o(1))M\) by the same preservation of old edges and the count of inserted edges.

Call a trajectory exceptional if its list of labels at recorded entries has more than \(H/p^{500000}\) different members. The fixed test of §2 shows that at least \(H/(2p^{500020})\) of these are enabled. Of these, at most \(H/L\) can have been visited in earlier auxiliary operations of this trajectory. Nor could an earlier visit on the owner's rail have occurred before the current recorded entry, by the same clock check. All other enabled members were available to a free unserved prefix on at least one recorded entry. By (3) the total **mass** of exceptional trajectories is therefore at most
\[
                             \frac{3p^{500020}}H\, M/p^{650000}.
\]
Every recorded entry is an idle step still unserved before that step, so (3) really does cover these tests. The weighted length lost in dropping those trajectories is \(o(M)\). Drop also trajectories of length below \(H/p\), costing at most \(jH/p=o(M)\). Finally discard trajectories with unserved length fraction above the square root of the total weighted unserved fraction, taking the threshold zero if that fraction is zero. These too cost \(o(M)\). All remaining trajectories have vanishing unserved fraction, and together they retain at least \((1-o(1))M\) weighted length.

## 6. One vertex on each retained trajectory test

Take any remaining trajectory Q. We claim that one disabled label gets more than \(H/p^{10^9}\) recorded arms on Q. Suppose otherwise. A disabled label cannot be an auxiliary visit. Those lying on Q can occur only on an old rail. At each time-window boundary there is at most one such old vertex on a trajectory straddling the boundary. Indeed at a raw visit to a straddler the trajectory stays on its owner across that boundary: no other interval update can use that vertex as a contact and all changes are at fully contained tips. For each boundary the trajectory has just one such continuing rail. The total number of raw straddlers of V on Q is thus \(O(H/W)\). Drop the arms to those labels, losing at most
\[
                     O\left((H/W)H/p^{10^9}\right)=o(H/p^4)
\]
records. The same labels cannot occur on any alternate of a first-type choice unless they were also on Q. The alternatives use the same actual auxiliaries, old sites wholly in an individual I, and off-rail sites. A label is itself a straddling rail site.

Use the portion of Q in each time window V as a physical window, of length l through \(4W\). Ignore empty ones. Unserved blocks, the tail and windows with more than a quarter of their length unserved cost only \(o(|Q|)\) in uncovered length, where \(|Q|\) here counts edges. In each of the other windows do the following.

* If at least one quarter of its length is in first-type served blocks, keep one first-type service from each such block. There are at least \(l/(16K_0L)\) changes, a unit option on each or a private ear to a previous auxiliary **in this window**. By [the private ear estimate](edit_prices.md#3-private-ears-are-enough) this gives a private family with excess at least \(l/p^{6B}\) and a unit pair. Indeed \(K_0L=p^{3B+o(1)}\), and the elementary changes cost \(p^{o(1)}\). The estimate uses the proof there with this many changes, independently of its coarser closing argument.
* Otherwise at least half of l is in blocks with second-type service. There were at least \(l/(8p)\) recorded disabled arms in those blocks. Discard the window if fewer than \(l/p^2\) remain after the raw-site losses. Over all such discards the length is at most \(16p\) times those losses, hence \(o(|Q|)\).

The remaining arm windows have at most \(H/p^{500000}\) labels altogether since Q is nonexceptional. Recording took place on unchanged portions through deep sites. Arm interiors miss Q, are disjoint from one another by the original packing and time separation, and miss all private options in other windows. The labels are off Q and those options as well. This is exactly the [mixed window test](mixed_savings.md#1-setup) on Q, since its ends belong to the original two terminal sets. Its contradiction proves the claim.

For each Q fix one such y. If y lies on the path, take the side with more starts and its portion from first to last retained start. Otherwise take that portion on the entire path. All these arms have the stated disjointness and both prices. Their number is at least \(H/(2p^{10^9})\). In particular the duration of y is at least \(H/(3p^{10^9})\) eventually. Indeed on Q the contributing intervals each supply at most L starts, and every such interval meets the duration of y in its interior. The count is therefore at most that duration plus \(2L\). Distinct intervals are encountered in increasing time order, and within an idle interval the starts occur in rail order.

The mass of retained trajectories is at least \(M/(5H)\). Their selected arms therefore total at least \(M/(10p^{10^9})\) with weights. A given packed arm can have been recorded on trajectories of **total mass at most one**, by the unit incoming weight at its rail and interval. The union of selected arms has at least this many different members. It is a subset of the fixed packing and includes the entire witnessing list at each chosen y. With the strict choice of \(\xi\) this proves §1.

[Controls](timed_focus_check.py) and [receipt](timed_focus_check.txt) test the label selection, activation ledger and rate inequalities. The proof uses the new integer test and the imported private path, rank and editing estimates separately.
