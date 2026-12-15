# A strict density loss for ordinary equal-power spokes to a small hub set

Let \(v_1,\ldots,v_n\) be consecutive distinct vertices of a physical simple path in a dyadic-free graph. Let \(X\) be a disjoint set of \(h\) hubs. At each of \(r\) served indices \(i\), a private physical arm connects \(v_i\) to a specified hub. Apart from that tip and hub its entire support is disjoint from the path, all hubs, and all other arm supports. The chosen hub may repeat across arms. Different prices in one arm must be achieved to the **same** hub. Lengths count edges.

Assume every arm has a transit of the same power price \(p\), including two. Then \(r\le n/2+O(p(h+1))\). More is true when the actual order comparisons yield another bounded price. Suppose \(p\ge2\), and all except \(f\) served indices have some additional positive price \(b_i=q_i-1\) or \(q_i+1\) of size at most \(K\), where \(q_i\ge2\) is a power of two. Signs and powers may vary with the site. For fixed \(p,K\) there are \(\epsilon>0\) and a constant \(C\) such that

\[
                    r\le(1/2-\epsilon)n+f/2+C(h+1).
\]

Thus a sequence at half density with \(h=o(n)\) requires a positive fraction of exceptional *actual* arms. No bound on the hub degrees and no assumption on monotone order of hub labels is made.

## Counting the physical conflicts

Use price \(p\) at two served indices differing by \(2p\). The rail section together with their two arms makes a simple cycle of length \(4p\) if their hubs coincide, already impossible. Otherwise it is a physical \(X\)-to-\(X\) passage of that power price. A maximal collection with disjoint interiors has \(O(h)\) members by the [equal-price link count](external_vertices.md#recovering-the-real-endpoints), even allowing repeated hub endpoints. Every other such passage overlaps one of the selected rail intervals. Indeed the arm supports are private, so an intersection off the rail also implies a shared arm index. There are \(O(p(h+1))\) offending indices, since each selected interval and its \(2p\)-neighborhood have \(O(p)\) sites. The served set and its translate by \(2p\) therefore have only \(O(p(h+1))\) overlaps, counting endpoints near the end of the interval as exceptions. This gives the first inequality.

For the stronger assertion choose one additional price as in the hypothesis at each good index. Fix a power \(D\), divisible by \(4p\), greater than \(K+p+2\). For each good \(i\) neither index \(i\pm(D-p-b_i)\) can be served when in range, apart from \(O(D(h+1))\) offending indices in total. The same proof applies using its chosen additional price at \(i\) and \(p\) at the other index. Every resulting passage has length exactly \(D\). A maximal disjoint collection touches only \(O(Dh)\) rail sites including their distance-\(D\) neighborhoods, and every offending index is in one of those neighborhoods. This counts indices even when their chosen additional prices vary.

There is also a short-price test. If \(b_i<p\), a served index at \(i\pm(p-b_i)\) makes an \(X\)-to-\(X\) passage or a cycle of length \(p+b_i+|p-b_i|=2p\). This is a dyadic since \(p\ge2\). By the same bounded-price charging, only \(O(p(h+1))\) indices violate this additional restriction.

Let \(s_i\) indicate service. The number of in-range sites where \(s_{i+2p}\ne1-s_i\) is at most \(n-2r+O(D(h+1))\). Indeed the number of pairs of ones at this displacement is bounded above, and the corresponding number of pairs of zeros is \(n-2r\) plus the number of pairs of ones and an end error of \(O(p)\).

## The finite cyclic obstruction

In any window containing no translation error, \(s\) repeats with period \(4p\) and satisfies \(s_{i+2p}=1-s_i\) at every offset with room to test this relation. In the middle of a sufficiently long error-free window (length \(M=8(D+4p+K+1)\) suffices), read one such period. If it contains only good served indices and the additional-price test has no exceptions in the window, each served \(i\) has

\[
                 s_{i-(b_i-p)}=s_{i+(b_i-p)}=1
                 \qquad\text{in } \mathbb Z/(4p).
\]

In fact the earlier two forbidden translated positions have these residues shifted by \(2p\), and all needed period translations take place within the full window. If \(b_i<p\), these served sites contradict the short-price test. Thus \(b_i\ge p\) throughout the clean period. A smaller power \(q_i<p\) would satisfy \(q_i\le p/2\), with \(q_i+1<p\) for \(p\ge4\), while \(q_i\ge2\) already when \(p=2\). Consequently \(q_i\ge p\).

For \(q_i=p\) this requires both nearest neighbors of \(i\) occupied. For \(q_i=2p\) or \(q_i\ge4p\), the symmetric displacement is, up to reversal and the half-period \(2p\), always \(p-1\): one uses \(p+1\equiv-(p-1)+2p\pmod{4p}\). Thus the two sites at \(i\pm(p-1)\) are either both occupied or both unoccupied. These are all possibilities. In the latter two cases this equality of bits means

\[
                      s_{i-p-1}\ne s_{i-p+1}.
\]

Define \(c_i\) to indicate \(s_{i-1}\ne s_{i+1}\), and \(d_i\) to indicate that the triple \(s_{i-1},s_i,s_{i+1}\) is nonconstant. Whenever \(d_i=1\) and \(s_i=1\), the nearest-neighbor option \(q_i=p\) is excluded, so \(c_{i-p}=1\). If \(s_i=0\), apply the same argument at the complementary occupied site \(i+2p\); \(c\) has period \(2p\). Therefore \(d_i\le c_{i-p}\), whereas \(c_i\le d_i\) by definition. Summing over the period yields pointwise equalities and \(c_i=c_{i-p}\).

In particular \(s\) has no singleton runs: their middle sites would have \(d_i=1,c_i=0\). The sites marked by \(c\) consequently form disjoint dominoes, one domino consisting of the two sites adjacent to each bit transition of \(s\). If \(c\) has a zero, these dominoes are uniquely recoverable from its finite runs of ones, by starting after a zero and pairing consecutive sites. As \(c\) has period \(p\), the set of transition edges of \(s\) has period \(p\). The sign change between \(s_i\) and \(s_{i+p}\) is then independent of \(i\), so \(s_{i+2p}=s_i\), a contradiction. If \(c\) has no zero, \(s_{i+2}=1-s_i\) everywhere, of period four, giving the same contradiction since \(p\) is even.

Partition the physical rail into disjoint windows of length \(M\). Every complete window must contain a failed complement relation, one of the bounded-price conflict indices, or a served site among the \(f\) exceptions. The preceding counts give \(\lfloor n/M\rfloor\le n-2r+f+O_{p,K}(h+1)\). This proves the asserted strict bound, for example with \(\epsilon=1/(2M)\).

## Which ordinary arms pass this comparison

Suppose each arm is a connected dyadic-free physical two-pole of bounded order below the [one-defect minimum](terminal_comparison.md), has distinct terminals with at least one incidence apiece, all nonterminals have internal degree at least three, and its spectrum includes \(p\ge2\). If its ends are adjacent the actual price one gives \(q-1\) with \(q=2\). Otherwise, when at most one end is a leaf, adding the missing terminal edge preserves simplicity and produces a smaller graph with at most one bivalent. Its dyadic must use that edge and opens to an actual price \(q-1\).

When both terminals are leaves, their inward neighbors are distinct. If both reached a single site, ordinary degree there would force another site in the arm; each remaining component attached only at that common site would give a smaller one-defect graph after stripping a leaf attachment if needed. Strip both leaf ends. Their inward neighbors now have degree at least two and the other sites keep all degrees. If the inward roots are adjacent, their edge yields full-arm price three, of the form \(2+1\). Otherwise add the missing edge between them. Its forced dyadic gives an inward price \(q-1\), hence an actual price \(q+1\) after restoring the two original edges. Thus bounded ordinary two-poles always supply the required bounded price, regardless of the ratio between their shortest transit and \(p\). This covers all endpoint degrees and establishes the strict density inequality for private physical arms of this class.

More generally, in a sequence attaining density \(1/2-o(1)\) with \(h=o(n)\), only \(o(n)\) arms can have a price below \(p\) or a second uniformly bounded power price different from \(p\). At a regular finite window the large-\(D\) test for such a price \(b\) would require \(i\pm|b-p|\) served, while their exact total price would be \(p+b+|b-p|=2\max(p,b)\), a dyadic in both cases. Fixed-order bounds allow the finitely many dyadic target prices to be charged separately. In a near-saturation sequence the union of fixed-radius neighborhoods of the failed tests and complement relations has size \(o(n)\). This last observation uses only the stated price menus.

## Parity by itself and a physical negative control

The same localization gives a simpler strict bound for \(p=1,2,4\) whenever every nonexceptional arm has *any* bounded opposite-parity price \(b_i\). At equality the half-periodic word would require \(s_{i\pm (b_i-p)}=1\) at every served \(i\), so every served site needs a symmetric odd displacement. The exact enumeration of the \(2^{2p}\) possible half-sets finds no such word for these three small powers.

At \(p=8\) even the additional presence of consecutive prices fails to rule out exact density one half if the interior degree comparison is dropped. On an open unit spine, serve the positions in

\[
 \{5,6,16,17,18,19,20,23,24,25,26,27,28,29,30,31\}\pmod{32}.
\]

Call this half-set \(S\); its translate by 16 is the complement. At each served residue \(i\) choose \(160\le c_i\le191\) such that \(i\pm c_i,i\pm(c_i+1)\) all belong to \(S\). The accompanying checker exhibits existence at every residue. Connect \(i\) to a single common hub by a private arm with prices \(8,8+c_i,9+c_i\). A physical realization uses an edge \(i w\), a length-seven path \(w\) to the hub, an edge \(ww'\), and two private paths \(w'\) to the hub of lengths \(6+c_i,7+c_i\). All interiors are fresh. Internal arm cycles have lengths \(14+c_i,15+c_i,13+2c_i\), none dyadic. Every other simple cycle uses precisely two arm passages and the intervening spine interval. Its minimum price is 17, so a dyadic would be zero modulo 32. For indices \(i<j\), the cycle cost has residue \(16+(j+c')-(i-c)\), where each displacement can also be zero and both effective sites belong to \(S\). Their difference cannot be 16. This excludes every dyadic. The internal degree-two sites in the physical arms are essential to the scope of this negative example.

## Why an arm-dependent power is a substantive change

A second periodic construction serves half the sites of an open rail with two-leaf arms to a common hub. Every arm offers a power, a price one more than a power, and a consecutive pair. Here the base powers vary between four and eight. Interiors contain bivalent sites.

Use period 32. The explicit table in the companion script gives sixteen triples \((i,a_i,b_i)\), with \(a_i\in\{4,8\}\) and \(b_i-1\) a power, and a residue set

\[
              R=\{0,1,4,5,7,8,9,10,11,12,13,14,23,26,27,30\}.
\]

At each served \(i\) choose the least \(384\le c_i<416\) such that \(i+c_i,i+c_i+1\in R\) and \(i-c_i,i-c_i-1\notin R\), modulo 32. The table has \(i+k\in R,\ i-k\notin R\) for *each* \(k\in\{a_i,b_i,c_i,c_i+1\}\). Thus a between-spokes cycle with these actual costs cannot be zero modulo 32. All smaller powers are checked directly: for any two residue columns \(i,j\) the least positive gap congruent to \(j-i\), plus two corresponding prices, misses every power below 32. Larger gaps of the same residue only add multiples of 32.

For a physical realization take edges from the rail tip to a private \(u\) and from a private \(v\) to the hub. Inside make a private \(u\)–\(v\) path of length \(a_i-2\) and put in edges \(ux,yv\) to two new sites. Between \(x,y\) put a path of length \(b_i-4\), and independently edges \(xr,sy\) to two new sites. Join \(r,s\) by two private paths of lengths \(c_i-6,c_i-5\). The four prices from the tip to the hub are exactly those displayed, and both ends have degree one in the private arm. Its physical cycle lengths are \(a_i+b_i-4,\ a_i+c_i-4,\ a_i+c_i-3,\ b_i+c_i-8,\ b_i+c_i-7,\ 2c_i-11\). These come from the first pair of branches on which the two transits differ. Direct arithmetic excludes every dyadic at each residue. Different arms have disjoint interiors, so every cycle is either one of those internal cycles or uses the two-spoke formula above. The finite certificate was located by a satisfiability search; checking it uses standard Python and no solver.

This example defeats the arithmetic extension with variable bounded powers and the single \(q+1\) condition. It does not supply the full degrees in the true two-leaf case. For example in an ordinary arm those same inward poles must also have a power transit: if they share a neighbor use price two, and otherwise identify them without a duplicate edge (drop their mutual edge if present) to force a dyadic. Restoring the two outer leaves gives an additional actual price \(q'+2\). The displayed construction does not require that comparison.

Run `python equal_power_hub_density.py` for the small-pattern enumeration and both half-density controls. The all-powers strict inequality is proved above without a finite cutoff or enumeration. No Lean verification is claimed.
