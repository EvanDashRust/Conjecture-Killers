# Three-step crossings with unbounded exit prices

30 December 2026 UTC. This uses both sides of a single middle incidence to correct the residue modulo six. It combines [station projection](station_projection.md), [unbounded station donors](unbounded_station_donors.md) and [the piercing argument](paid_five_windows.md). A high priced wire is allowed even when its label already occurs on the tested rail. The actual arm used for a donor test need not be the one used for piercing.

## 1. Wire test

Use the stopping setup and the scales \(d,B,F,U\) of [unbounded donors §1](unbounded_station_donors.md#1-statement). Write w for the consecutive terminal width. Use a bank of vertex-disjoint proper bare returns \(x_i u_i v_i y_i\) with tips on A at logical separation at least d. Keep their materials and additional wires off a set H of at most \(m/U\) labels, except for genuine terminal label visits. Labels can be on or off A. A wire starts at one of \(u_i,v_i\), touches that return only at its start, misses the entire A and all other record materials internally, and ends at an actual H label. One record's options may overlap. They are private between records off their labels and use the permitted terminal domain.

Suppose each record offers both of the following.

* At any integer scale \(F^{1000}\le s\le m\) some wire has physical price \(Q-\sigma\), \(s/2\le\sigma\le C s\), for Q dyadic with polynomial bound in m and a fixed C. The particular middle site and the actual label may depend on s.
* At one fixed middle site and to **one fixed actual label**, wires have prices covering all residues modulo six in an interval of width at most \(m^{1-\epsilon}\), for a fixed \(\epsilon>0\). Its location is immaterial.

Then there are fewer than \(m/F\) records for large m. Independently the same conclusion holds on a bank offering just one fixed short wire per record of price at most \(F-2\).

In the short case, from one of the two tips the arm price a is not divisible by three. Indeed the two choices have costs \(c+1,c+2\) for wire cost c. Thus \(2a\bmod6\) is two or four. The [same-side station test](station_price_gcd.md#1-statement) applies with a repeated price at this tip and crossing price three.

## 2. Sparse bin pairs

Suppose at least \(m/F\) records offer the two long-wire tests of §1. Use the initial scaling and charge of [the light donor proof](unbounded_station_donors.md#2-light-pairs-with-a-price-chosen-at-the-scale-of-the-chain).
\[
 z=2^{(\log_2 B)^{.08}},\quad h=B/z,\quad
 D_0=\lfloor B z^{.002}\rfloor,\quad D_1=\lceil B z^{.005}\rceil,
                       \quad K=\lceil z^{.120}\rceil ,
 \qquad s=\lfloor K D_0/(64(C+1))\rfloor .
\]
Use B-site bins missing H, protected steps, and nonbare steps. This s is in the prescribed range. Name x at each record so that the chosen donor wire begins at the site next to x. Thin to common Q and common wire price residue modulo six, putting the x bins in class I, the y bins in J, and retaining one coordinate residue modulo six per bin. This costs only a constant times \(\log m\) in multiplicity, besides the negligible losses at breaks. For the later piercing test take one fixed choice of its adjacent tip role if necessary, independently of the donor at s. For any piercing label off A used at at most \(10B\) surviving records, discard those records as in [the paid test](paid_five_windows.md#2-primary-positions-and-dense-bin-pairs). This costs \(O(B|H|)\), negligible even after the thinnings. For a remaining off-rail piercing label there is a second wire ending there whose record has both tips outside the two bins in question.

If at least half the surviving records are on bin pairs of multiplicity at most h, apply the same parent construction. For either end of its horizontal chain one can use an x access of cost \(c+1\) on its active I sector, or a y access of cost \(c+2\) on a fresh passive bin joined by one more crossing of price three. Here c is that record's chosen wire price. The latter is the [opposite finish](station_price_gcd.md#2-bins-and-the-light-case), which can also be applied at the initial end. The extra bin and arm's unused opposite bin are reserved and fresh. At the initial end one can simply select that stationary link and the extra crossing first if using the y access. The terminal turn in the new J bin joins distinct contacts, and one can depart on the first active sector by another link. The choices consume a bounded number of labels. The charge at the beginning is fixed throughout the subsequent construction for that chain.

Modulo six, all sector turns and internal parent arcs cost zero, and the interior links occur in pairs. The difference for each y access compared with an x access is \(2+3-1=4\bmod 6\), since the wire residues agree. Thus we may choose the number of y accesses to be 0, 1 or 2 so that the total cost is \(2Q\bmod6\). This decision is made **before** starting the chain. The three residues are exactly the even residues.

For the adaptive progression modulus W keep the wire price residue and **both tip coordinate residues** of each link modulo W as its class data on both sides. This uses \(O(W_0^4)\) classes per sector summed over moduli, \(W_0=\lceil z^{.014}\rceil\), within the peeling allowance. Each ordinary two-link extension changes the final residue by six modulo W, with both turns at its new contacts zero modulo W. This continues to work with the y finish by matching the vector on the last extra link and at its J endpoint. Thus fewer than W extensions make the residue \(2Q\bmod W\) since the initial residue already agrees modulo six.

The needed price beyond the two wire costs is \(\sigma_i+\sigma_j\in[s,2Cs]\), well inside the uniform progression window \([K D_0/z^{.001},K D_0/2]\) from the light proof. The bounded extra steps and at most two extra turns of cost \(O(B)\) are absorbed by the strict slack there. The number of independent openings obtained by repeating is unchanged in order and exceeds \(O(|H|\log m)\). This contradicts fixed-price projection. The wire choices were merely registered for the other links. We use just two physical wires in a chain.

## 3. Removing disorder with a different wire

Otherwise take disjoint bin pairs as in [the large-multiplicity proof](unbounded_station_donors.md#3-large-multiplicities-and-a-common-sweep). We claim that only
\[
                              O(w+B+m^{1-\epsilon})
\]
such pairs can carry a five-rung pattern of either type. Each of its ordinary rows has a price menu of diameter \(O(B)\) and difference gcd dividing six by the signed identity at price three.

Use the very same **pierced table and choice of exterior gap** as in [paid five §3](paid_five_windows.md#3-piercing-a-five-rung-pattern), with piercing at the indicated internal site of the fourth rung. There is room to keep a fixed fraction of the other patterns. If a mate is used, omit every selected pair containing either tip of its record. This loses at most two pairs, even if those tips lie in different selected pairs. The table is topological, with one arm of the fourth rung used only up to the piercing site. Its proof of a two-modulo-four change is unnecessary here. Choose a row that keeps the whole route connected and fix the partial crossing to the stated vertex. Either middle site is on the prescribed rung. The independent wire of §1 now gives all residues modulo six on this one passage. At an off-A label continue via a mate with all choices there fixed. The actual H label in the variation does not change. It is used only once. The slot f need not survive.

Insert each of the intact patterns in a compatible row as usual. At least a quarter of the rows have a common difference gcd \(g\mid6\). Once their number k exceeds a sufficiently large constant times B, normalized interpolation gives a progression of step g and width \(\Omega(k)\). All its translations by the six pierced prices overlap in the central range, giving consecutive width at least \(\Omega(k)-m^{1-\epsilon}-O(1)\). This proves the claim. In particular there are still \(\Omega(m/(B F^6))\) disjoint bin pairs above the multiplicity threshold and missing both patterns with their symmetries.

## 4. Independent choice of both ends of the sweep

Take the disjoint monotone ladders and good blocks of [unbounded donors §§3–4](unbounded_station_donors.md#3-large-multiplicities-and-a-common-sweep) at the unchanged parameters \(V,A_0,P_0\). Give each ladder two rail coordinates X,Y increasing with rank. Their values are separately constant modulo six. Define \(Z_i=X_i+Y_i\) at the candidate markers there. The gain gcd of the detours of each triple at price three is exactly six, by the consecutive-pair identity. Thus the gap construction now gives two actual choices on Y differing by six and agreeing with straight travel modulo six. There is a separate choice for X. The estimate on the cumulative baseline deviations \(\tau_i\) for a Y sweep is unchanged,
\[
              \tau_i\equiv0\bmod6,\qquad
              |\tau_j-\tau_i|\le2(Z_j-Z_i) \quad(i<j).
\]
Choose the dyadic interval of length R, endpoints' donor scale \(s=\lfloor R/(100(C+1))\rfloor\) and central candidates as in [the angular calculation](unbounded_station_donors.md#5-a-donor-chosen-after-the-local-scale-is-known). Keep candidates with the same Q, the same parity of their wire costs, and the same primary rail next to the selected internal site. Name this rail X. As there, two such candidates i,j have marker rank separation at least \(R/P_0^7\). No choice was made using both wires of a record.

Take any two central indices a,b between i and j at about the one-third and two-third ranks. Use the correcting Y passage only from a to b. For arbitrary outer turns \(l<i<j<r\) the following starts from the wire site next to \(X_i\) both reach \(Y_a\).

* Take one step to \(X_i\), go back to \(X_l\), cross by three to \(Y_l\), advance to \(Y_a\).
* Take two steps to \(Y_i\), go back to \(Y_l\), cross by three to \(X_l\), advance to \(X_a\), cross by three to \(Y_a\).

The respective lengths are
\[
            -Z_l+4+X_i+Y_a,\qquad
            -Z_l+8+Y_i+X_a.
\]
From \(Y_b\) to the right wire site use either of the following.

* Advance to \(Y_r\), cross to \(X_r\), return to \(X_j\) and use the one-step end.
* Cross to \(X_b\), advance to \(X_r\), cross to \(Y_r\), return to \(Y_j\) and take two steps.

These lengths are \(Z_r+4-X_j-Y_b\) and \(Z_r+8-X_b-Y_j\). Each difference is four modulo six. The middle X material used in the corrections is strictly between a and b. In the alternatives using the extra rung at a or b, these very contacts are free because the deployed middle triples are strictly inside. Thus all four combinations are genuine simple traversals missing both H ends internally. The three possible total residues before adding the wires are the three even classes. Select the required class, independently of the outer turns.

After omitting the fixed wire costs \(Q-\sigma_i,Q-\sigma_j\), the total is
\[
                    Z_r-Z_l+C'+6k,\qquad 0\le k\le b-a .
\]
Here the indices in \(b-a\) count marker gaps. The first alternatives give \(C'=8+X_i-X_j+\tau_b-\tau_a\). Either second alternative adds a correction of magnitude at most \(4+Z_j-Z_i\). Thus \(|C'|\le 16+5(Z_j-Z_i)\), which is at most \(12\theta^2R\) under the angular selection for large m. The required residual \(W'=\sigma_i+\sigma_j-C'\) is divisible by six and lies between \(100\theta R\) and \(R/8\) for the sufficiently small fixed \(\theta\) of the cited argument. Two occupied child intervals translated by \((\lfloor W'/e\rfloor-1)e\) give outer turns l,r attaining this within \(3e\) from below, where \(e\le R/P_0^{20}\). The remaining difference is divisible by six and at most \(6(b-a)\). This realizes \(2Q\). The block count and privacy are exactly those of the angular test, contradicting the bound \(O(|H|\log m)\) on power openings. This proves the long-wire case.

## 5. A source of both wires

Take the actual inactive first prefix from x of [far prefixes](far_prefixes.md), with a successful individual H fold. Let the forward boundary be either v or y in the notation \(x,u,v,y\). Assume the **largest** true through price from x to that boundary inside the prefix region, avoiding H, is at most \(F/100\). Assume these regions have the joint privacy there. At a nonzero stop drop any of the regions using an incidence to the old exterior, at bounded cost. Take H containing the protected sites and true exceptional slots' ends as usual, and use the same stopping thresholds. The two tests of this note apply apart from the small loss below.

Take the bare x-to-boundary through core, omitting H. Its inlet x and forward boundary have all their incident edges into the region in this core. Any other component is attached at just one joint. Since there is at least one H incidence, take a direct slot to H at an internal core site r or a whole hanging component at such an r seeing H. Reach r from u inside the region, with cost at most \(2F/100\) in the core. Indeed take a through passage via r. An approach from u up to first hit of its open part costs at most \(F/100\), since it may be preceded by xu and extended to the far boundary, and the remaining portion on the passage costs at most that much. If v is internal and is visited, start instead from the last of u and v on this approach to r. Thus the wire prefix avoids every other site of the three-step return.

If the end chosen at r permits an actual price at most \(F/2\) to H, the short wire suffices. Otherwise its folded graph between r and the merged terminal is a full physical arm. The [ordinary donor test](folded_t3_count.md#2-a-finite-end-test) applies to that arm with the chosen short prefix added back. This yields the first condition of §1. The real label may depend on s.

For the second condition consider first a direct slot. Exclude any use of the boundedly many slots in Z. The true maximum is now at most \(O(m^{1-\epsilon'})\) for a fixed positive \(\epsilon'\) by the stopping bounds. Pruning a terminal leaf if needed and restoring its unit step, the [ordinary terminal runs](terminal_runs.md) give three prices of each parity in steps of two, possibly widely separated between parities. They cover all residues modulo six, and differences are bounded by the maximum just given.

In the hanging case at least two distinct real H contacts are necessary by three-connectivity. The successful fold gives at most two physical incidences at either end by the one-defect comparison after possible leaf pruning. Thus there are exactly two H labels with one physical incidence each. Across these records the open sides are private, their bases r have two other neighbors on the through core, and they have all true slots. Hence [the three-contact stopping count](three_contact_descent.md#5-application-to-sparse-label-restorations) charges \(O(1+|H|)\) exceptions above the next threshold. This threshold is at most \(O(m^{1-\epsilon'})\) for some fixed positive \(\epsilon'\). The other side prices in particular have that upper bound.

Keep one specified real label and delete the other and its single last edge, retaining the body of its slot. This costs at most one additional bivalent. The remaining graph is connected with full degrees except the terminals r and the chosen label and that one possible bivalent. The through maximum at this fixed receiver is above \(F/2\) by the short-wire exclusion. Prune terminal leaves to get terminal degrees at least two. A continuation of pruning on one side can consume the one extra bivalent, so at most three edges are lost. The two prunings cannot meet at such a large terminal distance. [The runs with a spare](spare_progressions.md) give the same three step-two terms of each parity after restoring the fixed leads. Indeed the order of the union of through paths grows by the growing maximum. The choice of label has not changed with the parity. All choices in both cases lie off the approach to r apart from r. Adding it back shifts the residues uniformly. This proves the second condition with a power saving in the width, without claiming a consecutive interval in one slot.

Consequently in a matching with these private, small-through-maximum first regions the count is \(O(m/F+1+|H|)\), even for unbounded prices on H incidences. This transfer cannot bound a very long initial **through** maximum by its specific one- or two-edge contribution on the old crossing. That case needs a separate argument. The [finite checks](check_three_step_wires.py) and [receipt](check_three_step_wires.txt) test endpoint phases and the four actual sweeps, not the asymptotic input results.
