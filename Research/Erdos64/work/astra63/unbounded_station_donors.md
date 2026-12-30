# Short crossings with unbounded donor prices at their ends

30 December 2026 UTC. Extension of [station projection](station_projection.md), [its menu refinement](station_price_gcd.md) and [the sweep with two free turns](ordered_donor_turns.md) to offers with no bound on the price of the endpoint passage in terms of the crossing scale. The price at a station and its actual label can vary with the donor test. The estimates concern one simultaneous family of private record supports.

## 1. Statement

Use the stopping path A with parameter m, common width bound \(w\le m^{1-\kappa}\) for fixed \(\kappa>0\), permitted domain and reserved exterior unit of [the stopping placement](far_bare_returns.md). Break into intact bare pieces at the protected and nonbare steps, allowing \(O(m^{1-\kappa})\) breaks, decreasing \(\kappa\) if needed. Use
\[
 d=2^{(\log_2 m)^a},\qquad B=2^{(\log_2 d)^{.1}},\qquad
 F=2^{(\log_2 B)^{.01}},\qquad U=2^{(\log_2 d)^{.5}}
\]
for fixed \(0<a<1\). Round as necessary. Let H be at most \(m/U\) actual sites on or off A. Take records on pairs x,y of distinct rail sites at least d apart, missing H. All the tips are different. Each record has two kinds of choices.

* It offers a nonempty menu \(M\subseteq[1,F]\cap\mathbb Z\) of actual proper crossings with both tips fixed and missing H. For \(p\in M\) require \(g=\gcd(2p,\{a-p:a\in M\})\) either one or two. This includes \(\gcd M=1\) and also some menus of gcd two. All such choices must be permitted in the terminal comparison, including in the simultaneous sense of [the five-rung test](five_rung_windows.md#1-a-four-port-calculation).
* For each scale used below, one of the two tips has an H approach of either price at most F or price \(Q-\sigma\) with \(s/2\le\sigma\le C s\), for fixed C and dyadic Q. More precisely we require these alternatives at every integer s with \(F^{1000}\le s\le m\). The tip can depend on s. The actual arm misses A and H in its interior and its price is polynomially bounded in m. No upper bound such as F is imposed on the dyadic Q.

All choices on a single record, including the two kinds above, may overlap. Between different records they are private except for their actual H endpoints. The result is
\[
                       \#\{\text{records}\}<m/F                 \tag{1}
\]
for all sufficiently large m. This particular claim concerns the short crossing menu and the existence of a suitable endpoint at every scale, not a bound on one fixed endpoint's set of powers.

A relevant source of the second condition is the successful [fold with one extra pole](extra_pole_prices.md). In a private open region at x, with other pole v and merged label z of degree at least two, we can take such an arm whenever the ordinary one-extra-bivalent comparison is licensed. Here is a direct check. A two-step or shorter path to z suffices. Otherwise prune v if a leaf and leave it alone if not, giving at most one extra bivalent apart from x,z. If x is a leaf, prune it and use its neighbor as the new donor terminal. Its degree remains at least two unless it was also the neighbor of a pruned v and had degree three. In that event the x,v passage was the two-edge path through that single neighbor u, which has just one additional incident edge toward the rest. The open side beyond u to z has full internal degrees and at most one lead to be pruned at either end. Use [the single-joint donor test](folded_t3_count.md#2-a-finite-end-test) on that side with the extra x step. This also covers a bare final edge. In the other cases the [one-spare donor](ordered_donor_turns.md#3-an-individual-end-arm-allowing-one-extra-bivalent) supplies the asserted prices, including a bounded shift for the pruned x lead. Order is available along the growing denial where \(N=\infty\).

If v is an original rail site, the only additional visit of this arm can be to that opposite tip. When the initial through price from x to v on this choice is at most F, truncate it at v in that event and use v as the endpoint. The new discount increases by at most F and the short route stays short. This explains why allowing a scale-dependent choice of side is helpful. In particular the condition follows for a private whole component with the original x,y tips as its only surviving contacts and with all its through prices at most \(F/2\) in the successful fold. A single incidence at z, if needed, can be handled by [the low-cost core approach](narrow_return_cut.md#5-real-options-to-a-sparse-set-of-labels) in this last case, taking the prefix to a joint along an x,y passage at cost at most \(F/2\).

## 2. Light pairs with a price chosen at the scale of the chain

Suppose there are at least \(m/F\) records. Take disjoint B-site bins in the intact pieces. Omit incomplete bins and any bin meeting H, at cost \(O(B(1+m^{1-\kappa}+m/U))\) positions. These bins at the two tips of a record are different. Put
\[
 z=2^{(\log_2 B)^{.08}},\qquad h=B/z,\qquad
 D_0=\lfloor B z^{.002}\rfloor,\quad D_1=\lceil B z^{.005}\rceil,\quad
 K=\lceil z^{.120}\rceil .
\]
Use the station offer at
\[
                           s=\lfloor KD_0/(64(C+1))\rfloor .
\]
Increase C once for bounded shifts in the application. Name the offering end x. Thin to one common representative p and g, one price type (short or a specified Q) and one parity of the actual offered cost. There are \(O(\log m)\) possible Q by the size assumptions. Use the two bin colors I,J with x in I. Thin to one coordinate residue modulo \(2p\) per bin by random choices. This leaves \(\gtrsim m/F^6\) records since \(\log m=o(F)\). No thinning to the exact large station costs has been made. If the choices later change with scale we will no longer need the common type from this step.

If half or more lie on pairs of multiplicity at most h, apply [the light construction with stations](station_projection.md#3-pairs-of-multiplicity-at-most-h), with just these records. Its density threshold holds since \(\log F=o(\log z)\), and \(\log(2Bt)=z^{o(1)}\) where t is the number of bins. Build all parents on the fixed representative prices p. Every parent length is zero modulo \(2p\). Use its active I turns and the ordinary passive J visits.

The variable-step construction uses the same sector thresholds. For each modulus \(2\le W\le W_0=\lceil z^{.014}\rceil\), record **also the chosen x-arm cost modulo W** at both incidences of the link. Thus at a J bin this refers to that record's x-arm, not an arm based at J. There are \(O(W_0^3)\) classes per sector including coordinates, so the same class threshold \(\tau/(10W_0^5)\) fits the potential with \(\tau=\lfloor h z^{.990}\rfloor\). The exclusion charge \(O(hz^{.004}(K+W_0))=o(\tau/W_0^5)\) allows all the required extensions below.

Choose a station on the first active parent, then build the chain with K active labels and a step W progression as in the cited argument. Use the prescribed station in the appropriate class of a fresh link for the provisional finish, with a terminal turn zero modulo W. Every fixed chain choice at representative prices has **even** total, since the end prices have the same parity and the horizontal part is divisible by \(2p\). In a two-link extension use at each intervening or outgoing contact the same W class as the arriving record. The replacement final arm has the same residue modulo W whatever its actual cost. Thus the extension increases the total by \(2p\) modulo W. The beginning arm stays fixed.

In the short case choose a target power P in
\([KD_0/16,KD_0/8]\). In the long case take \(P=2Q\). The horizontal costs available at each fixed chain variant contain their entire progression of step W in
\[
                         [KD_0/z^{.001},KD_0/2] .                \tag{2}
\]
This excludes both station prices, but includes the two sector turns. The same proof as for the short station calculation uses \(O(z^{.100}D_1+KB)=o(KD_0/z^{.001})\) initial cost and at least \(K-2-z^{.100}-W_0\) later switches with whole parent length at least \(D_0\) and short turns at most B. Adding \(2W_0\) pairs at cost \(O(B)\) each is harmless. In the short case subtracting the two endpoint prices from P still gives a number strictly in (2). In the long case the required horizontal cost is the sum of the two discounts, between s and \(2Cs\), also strictly inside (2). This is true **for every finish** and every permitted change to the prices of new links.

Use the [menu correction](station_price_gcd.md#correcting-the-remaining-modulus) with \(W'=\gcd(W,2p)\). Take \(W'\) two-link extensions and let A denote the provisional total residue modulo W, including station prices. The differences from p on the first link of each such pair generate the subgroup of multiples of \(\gcd(W',g)\) modulo \(W'\). Each menu contains its representative, so these \(W'\) independent choices attain all of that subgroup. In detail the sumset grows at each step before filling it, since otherwise it would be invariant under the generating changes. The desired change \(P-A\) belongs to the subgroup by parity and \(g\le2\). Then fewer than W ordinary two-link extensions at p correct the remaining residue modulo W. The chosen finish now reaches P physically by (2).

As in the earlier proof this uses a single actual arm at each of two different endpoint records. Every counted record is private off H. Same-label equality gives a dyadic. Otherwise deleting the used labels and peeling costs \(O(KD_1)\) per chain, leaving \(\Omega(t z^{-.128})\) private power openings. Since \(t\gtrsim m/(BF^6)\), this is far above \(O((m/U)\log m)\), impossible by the fixed-price projection on H. This proves the light case. Proper station arms as in §1 suffice; this part alone also permits the opposite visit by reserving its unused J bin.

## 3. Large multiplicities and a common sweep

At least \(\Omega(m/(BF^6))\) disjoint bin pairs of multiplicity above h can be selected greedily in the other case. Indeed a bin contains at most B contacts. Exclude the two patterns 13452 and 15234, their reflections and exchanges, on a pair. To justify this exclusion, apply the [four-port calculation](five_rung_windows.md#1-a-four-port-calculation) at actual prices p, allowing all individual menu substitutions in its listed configurations. In either admissible row the difference gcd divides \(2p\) by the signed identity and divides every allowed difference at its middle rung since one option uses that rung. Thus it divides g, so is one or two. The diameter of each row menu is \(O(B)\). One row at each disjoint pair works simultaneously with the exterior by the same four-port argument. The chosen row then admits all its listed options independently. Apply [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) after retaining one common gcd and normalizing. If there were more than a sufficiently large constant times \(B+w\) such pairs, the summed cardinalities minus the number of sets would be larger than the interpolation threshold and the terminal width, even allowing the common step two and using the reserved exterior unit. This is impossible. Here \(B+w=o(m/(BF^6))\).

Use [the pattern-avoidance lemma](five_rung_windows.md#2-from-an-arbitrary-order-to-many-monotone-intervals) on each remaining pair at \(T_0=2^{(\log_2 B)^{.25}}\). Keep the same one of its alternatives on at least half of the pairs. There are disjoint monotone ladders on genuine intact intervals, numbering their contacts in common order in the independently chosen directions. We can take blocks of V consecutive contacts, losing at most a factor two in the count by omitting incomplete ends. The following parameters give at least \(m/A_0\) contacts altogether for large m:
\[
\begin{array}{c|c|c}
  & V & A_0\\ \hline
 \text{one long subsequence} & \lfloor\sqrt B\rfloor & F^8 z T_0\\
 \text{many disjoint ladders} & \lfloor T_0\rfloor & F^8 z
\end{array}
\]
In the first case each subsequence length is \(\gtrsim B/(zT_0)\gg V\). The two bounds use \(h=B/z\) before extraction. In both cases
\[
       \log^2 A_0=o(\log V),\qquad
       \log m=o(A_0),\qquad
       F^{1000}=V^{o(1)} .
\]
All rail intervals in these blocks are disjoint, including the intervening unused sites between the extreme chosen contacts in each. Thus there are \(\Omega(m/(V A_0))\) blocks with combined rail length at most \(V A_0^2\). In fact longer blocks lose \(O(m/A_0^2)\) positions.

## 4. An actual two-step choice in each gap

Work in such a block. Put \(P_0=\lceil A_0^{10}\rceil\). Write \(X_i,Y_i\) for increasing physical coordinates of the two contacts of record i and \(Z_i=X_i+Y_i\). Both coordinate sequences remain constant modulo \(2p\) individually, after possible reflection. Divide the ranks into groups of \(P_0^4\) consecutive records. Call a group good if its Z span is at most \(P_0^5\). All but \(o(V)\) records lie in full good groups, since the sum of all spans is at most \(V A_0^2\).

Use the first record of every other good group as a marker. There are \(\gtrsim V/P_0^4\) markers. In each marker gap take the skipped good group. It has at least \(P_0^4/5\) disjoint successive triples of Z span at most \(P_0^2\), by the group-span bound. For either choice of the sweeping rail, a triple permits staying on it or making one detour onto the other rail and back by two of its rungs. Use all three possible pairs and all their price choices. At representative prices the neighboring two gains less the extreme gain give \(2p\). Every gain is divisible by g, since the rail gaps are multiples of \(2p\); changing a single rung witnesses its whole menu of differences. The difference gcd is exactly g. The diameter is \(O(P_0^2)\), since \(F=o(P_0)\).

Use \(P_0^3\) of the indicated triples in this gap. Their normalized menus have total excess cardinality at least \(P_0^3\), so uneven interpolation gives two choices differing by exactly two after undoing the normalization. They are simultaneous options inside the gap, since the corresponding opposite intervals of their detours are disjoint and ranks are monotone. The other rail has to be free between the markers; this will hold in the use below. Compute and store this pair of choices for **both** sweeping directions separately.

For the moment suppose the sweep runs along Y. Let \(\tau_i\) be the cumulative excess over the intervening Y distances of the lower designated choices, up to marker i. For any two markers \(i<j\), now numbered in marker order, one has
\[
                           |\tau_j-\tau_i|\le2(Z_j-Z_i).       \tag{3}
\]
Indeed all straight spans on either rail counted by the intervening detours are disjoint and within the measured Z range. The rung charges are at most \(2F P_0^3(j-i)\), and \(Z_j-Z_i\ge P_0^4(j-i)\). The same bound holds for the other sweep with its separate cumulative values.

## 5. A donor chosen after the local scale is known

Use the [two-turn entropy test](ordered_donor_turns.md#6-choosing-the-turns-without-a-price-regularity-assumption) on the coordinates of the markers. In detail, they fit a translated dyadic interval of length at most \(4 V A_0^2\), so their density is at least \(P_0^{-5}\). Fix \(0<\theta<10^{-6}/(C+1)\). There is a dyadic subinterval of length R with
\[
                            V^{1/4}\le R\le V^{1/2}
\]
having at least \(R/(4P_0^5)\) markers and total variation distance at most \(\theta^3\) from uniform in its \(2^{\lceil20\log_2 P_0\rceil}\) equal children. Indeed take the successive levels of this subdivision with lengths in the indicated range. The increase in relative entropy of the marker distribution over the uniform distribution at a level is the mass-weighted sum of the local increases. The cumulative increase is at most \(5\log P_0\) by the initial density and the distinct integer coordinates. At each level the cells below the stated density take at most one quarter of the mass. If no other cell has the indicated regularity, the increase at that level is bounded below by a positive constant depending on \(\theta\), by the elementary binary entropy estimate. The number of levels is \(\gtrsim\log V/\log P_0\gg\log P_0\), impossible.

Let o be its center and e the child length. There are \(\gtrsim_\theta R/P_0^5\) markers within \(\theta^2 R\) of o. At each such marker choose its actual available end and price \(c_i\) at
\[
                            s=\lfloor R/(100(C+1))\rfloor .
\]
This lies in the required scale range. Select a common physical side of the ladder as the chosen end, now called X. Thus we use the stored options for a Y sweep. Use a common type (short or one actual Q) and one parity of \(c_i+X_i-\tau_i\). The outermost two such markers i,j satisfy \(j-i\ge R/P_0^7\) by the logarithmic price count. This selection does not require an endpoint to have been fixed before knowing R. It does not require two different scales at the same record simultaneously.

For external markers \(l<i<j<r\), start at the label of the arm at i, reach \(X_i\), go back to \(X_l\) and cross at its price p. Sweep forwards on Y to \(Y_r\), cross at price p and go back along X to \(X_j\), then out along its arm. Use the two-step choices only between i and j in the Y sweep. The X intervals they use are strictly between the two X starts, disjoint from the outer flanks. This is why the arms used here must have no other rail visit. Only at their ends can the two actual labels coincide. Every one of the following prices is realized:
\[
      c_i+c_j+Z_r-Z_l+A+2u,\quad
      A=2p+X_i-X_j+\tau_j-\tau_i,\qquad 0\le u\le j-i .
\]
By (3), \(|A|\le7\theta^2 R\) for large m. Put
\[
   W=\begin{cases}
       R/16-c_i-c_j-A & \text{for two short arms},\\
       \sigma_i+\sigma_j-A &\text{for the same Q}.
     \end{cases}
\]
It is even by the parity selection, and \(100\theta R\le W\le R/8\).

Take child cells contained in \([o-20\theta R,o-10\theta R]\) and translate them by \((\lfloor W/e\rfloor-1)e\). The targets lie beyond the two central markers and inside the parent. At most a fraction \(\theta^3\) of the children is empty, so one source and its translate are both occupied. Take arbitrary markers l,r in them. We have \(W-3e\le Z_r-Z_l\le W\). This difference is even by the original coordinate thinning. Since \(3e<2(j-i)\), the available increments cover the discrepancy exactly. This realizes \(R/16\) or \(2Q\) as a true power. Neither the selected discount nor the final physical label was prescribed.

Each such block therefore gives a dyadic or one opening between actual labels in H. All working bins were free of H. The disjoint blocks and private records ensure that all openings are disjoint off H, even if the label positions were on A before trimming. But their number \(\gtrsim m/(V A_0)\) exceeds \(O((m/U)\log m)\) since \(V\le B\), \(A_0=B^{o(1)}\), \(\log m=B^{o(1)}\) and \(U\) exceeds every fixed power of B. This contradicts the fixed-power projection and proves (1).

In particular the odd-part calculation at bounded station price has been avoided here whenever \(\gcd M=1\). Unbounded endpoint prices and labels on A are allowed. This argument does not yet address an arbitrary large odd divisor common to all through prices.

The [finite controls](check_unbounded_station_donors.py) and [receipt](check_unbounded_station_donors.txt) exercise the changing-menu correction and the signed sweep and parity identities. The projection and growing-scale estimates remain written mathematical arguments.
