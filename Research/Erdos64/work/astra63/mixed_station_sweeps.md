# Closing a crossing with one short station and one donor

30 December 2026 UTC. This combines [the two sweeps](three_step_wires.md), [the crossing menu correction](station_price_gcd.md) and [the variable donor argument](unbounded_station_donors.md). One end can have a small price and the other a price near a large power. The target can be the **single** large power itself. Prices and label sites at the donor can change with the tested scale.

## 1. Statement

Use the stopping assumptions of [unbounded station donors §1](unbounded_station_donors.md#1-statement), with m, a common width bound \(w\le m^{1-\kappa}\), \(d=2^{(\log_2 m)^a}\) for fixed \(0<a<1\), \(B=2^{(\log_2 d)^{.1}}\), \(F=2^{(\log_2 B)^{.01}}\) and \(U=2^{(\log_2 d)^{.5}}\). Use disjoint primary crossings between distinct rail positions at separation at least d. Allow a set H of at most \(m/U\) actual labels on or off the rail. Work on the same eligible domain with the stated protected steps, cuts and terminal comparisons. A crossing's support is private across records except at H. It misses the rail and H except for the designated visits. Every choice uses an actual physical path.

Each record has a nonempty menu \(M\subseteq[1,F]\cap\mathbb Z\) of proper crossings at its two fixed tips, and one prescribed bare crossing of length \(p\in M\), numbered from tip x at position 0 to tip y at p. Put
\[
                   g=\gcd(2p,\{b-p:b\in M\}) .
\]
In particular one can take just the prescribed crossing, when \(g=2p\). A wire at position \(0<i<p\) of the prescribed crossing ends in H. It touches that crossing just at i and otherwise avoids the rail, H and all other records internally. It may intersect other options on the same record. For a wire of cost c write
\[
                         c+i,\qquad c-i \pmod g                 \tag{1}
\]
for its two signed prices. Both are implemented by nonnegative actual paths, as detailed below.

Suppose each record has one wire at a fixed position and **one fixed actual label** with prices covering all residues modulo g in an interval of width at most \(m^{1-\epsilon}\), for fixed \(\epsilon>0\). This wire is for the pierced-pattern test only. Independently suppose that for every integer scale \(F^{1000}\le s\le m\) either of these tests holds on that record.

* There is a wire of cost \(c\le F\) at i and a wire of cost \(Q-\sigma\) at j, with
  \[
                     \sigma\equiv c\pm i\pm j\pmod g .          \tag{2}
  \]
* There are wires of costs \(Q-\sigma_1,Q-\sigma_2\) at i and j, allowing the same wire twice, with
  \[
                  \sigma_1+\sigma_2\equiv \pm i\pm j\pmod g .    \tag{3}
  \]

Signs in either test are independent. Here Q is dyadic, polynomially bounded in m, and each discount lies in \([s/2,Cs]\) for a fixed \(C\ge1\). Positions, labels, signs, costs and choice of test can all change with s. No compatibility is required between two wires of a record, because the end uses are on different records. For example a repeated donor at j suffices if \(2\sigma\equiv 0,2j\) or \(-2j\bmod g\).

Then there are fewer than \(m/F\) such records for large m. There is no order condition on the odd part of g. The hypotheses still require an actual residue match.

## 2. Light bin pairs

Suppose there are at least \(m/F\) records. Use the B-site physical bins of [the light donor test](unbounded_station_donors.md#2-light-pairs-with-a-price-chosen-at-the-scale-of-the-chain), off H, nonbare steps, breaks and protected ends. Put
\[
 z=2^{(\log_2 B)^{.08}},\quad h=B/z,\quad
 D_0=\lfloor B z^{.002}\rfloor,\quad D_1=\lceil B z^{.005}\rceil,
 \quad K=\lceil z^{.120}\rceil,\quad
 s=\left\lfloor\frac{K D_0}{64(C+1)}\right\rfloor.
\]
This is within the scale range. Thin to common p, g, one test at s, two signs, positions i and j, common Q and the residues modulo g of the two wire costs. Use one color of bins for x and the other for y. Keep one coordinate residue modulo \(2p\) in each bin. There are \(O(\log m)=o(F)\) values of Q and \(O(F)\) possibilities for each of the other scalar data. A loss of \(O(F^{12})\) suffices even with the two bin residues. As in [the three-step proof §2](three_step_wires.md#2-sparse-bin-pairs) discard rare off-rail labels for the piercing test, those used by at most \(10B\) retained piercing wires. The loss \(O(B|H|)\) is negligible. We may use \(m/F^{16}\) as the surviving lower bound. The common target P is Q in (2), \(2Q\) in (3).

If at least half of these records are on pairs of multiplicity at most h, use the parent and progression construction of the cited light donor test with price p on the crossings. Its density requirement holds since \(\log F=o(\log z)\). The active sectors are x-bin turns. At either end the sign plus means a direct station access at an x tip. The sign minus means use one further crossing of price p from an active sector to a fresh y bin and use **another** record's station at its y tip there. Its x bin is reserved. All terminal turns are on their actual sectors. Thus for a wire cost c at i the two end contributions apart from sector turns are
\[
                        c+i,\qquad c+(p-i)+p .                 \tag{4}
\]
The second reduces to \(c-i\bmod g\). This is the [opposite-end finish](station_price_gcd.md#2-bins-and-the-light-case), allowed also at the beginning by reversing that description and fixing the initial choice first. Either one can be chosen before constructing the main chain. Use the first registered wire at the first end and the second at the last end. The earlier thinning makes the target congruence hold even though these are different records.

For the progression modulus W keep as class data at both incidences of a link the two tip coordinates and the **final** arm cost modulo W. Here the arm cost includes its approach on its own crossing but excludes the possible extra crossing. The final sign and choice of terminal are already fixed. There are \(O(W_0^4)\) classes per sector summed over \(2\le W\le W_0=\lceil z^{.014}\rceil\), inside the existing allowance. All turns are zero modulo \(2p\), including the other arc on a parent, since its bin graph is bipartite. The main interior uses an even number of crossings. At representative prices the current total is consequently P modulo g.

Insert \(W'=\gcd(W,2p)\) extra two-link extensions just before the final finish, with all turns zero modulo W by the class choice. Since the final arm price and coordinates are included in the data, the final charge is fixed modulo W, also for a negative finish. On the first link of each of these extra pairs vary its whole crossing menu. Modulo \(W'\) the changes generate the subgroup of multiples of \(\gcd(g,W')\) at each link. Each set of choices contains zero. Their successive sums fill that subgroup because until it is filled each addition enlarges the set by at least one. Otherwise the previous set is invariant by the whole generating subgroup. Thus we can hit P modulo \(W'\). Fewer than W further two-link extensions, at the fixed p, give P modulo W because each adds \(2p\bmod W\). This is [the menu correction](station_price_gcd.md#correcting-the-remaining-modulus) with the two ends separately prescribed.

Subtracting the two wire costs from P leaves a horizontal target between \(s/2-F\) and \(2Cs\) for **every** possible finish. It lies strictly inside \([K D_0/z^{.001}, K D_0/2]\). The partial end rungs, end turns and additional crossings in (4) cost \(O(B)\) together and all the extra extensions cost \(O(W_0B)\). The initial and final slack in the cited window calculation absorbs both. Thus the last congruence choice attains the target physically. The two wires and the selected paths give a dyadic or a proper power opening between H sites. Iterated peeling gives \(\Omega(t z^{-.128})\) openings on t bins as in that proof, disjoint off H. Since \(t\ge m/(B F^{16})\) and \(U\gg B^c\) for every fixed c this contradicts fixed-power projection.

## 3. Dense pairs and the middle choices

Otherwise greedily take \(\Omega(m/(B F^{16}))\) pairs of entire disjoint bins of multiplicity above h. The two forbidden five-rung patterns cost
\[
                        O(1+F(B+w+m^{1-\epsilon}))
\]
pairs. To check this, the ordinary rows have diameter \(O(B)\), and their difference gcd divides \(2p\) by the signed identity. Varying the fourth rung in an option using it gives all differences of its menu. Thus the gcd divides g. On the sacrificial pattern use the [pierced table and gap choice](paid_five_windows.md#3-piercing-a-five-rung-pattern) at the selected internal site of rung four. The table can reach this site by either partial crossing, since it is on the prescribed primary path. Freeze one compatible pairing and all prices except the piercing wire's. At a label off A continue along a fixed mate to its rail, omitting any pattern using either bin of that mate. At most two further disjoint pairs are lost. All variations retain the actual label. They cover every residue modulo g within width \(m^{1-\epsilon}\).

A fixed fraction of complete other patterns survives the omitted gap. Choose ordinary rows successively against their actual exterior. With at most \(2F\) possible gcd values, keep a common gcd on at least \(1/(2F)\) of them. Normalized interpolation gives a progression of that step and width linear in the number kept as soon as that number exceeds a large constant times B. Translating by the pierced prices gives consecutive width at least that width less \(m^{1-\epsilon}+O(1)\). This proves the cost by comparison with w. This is a price comparison even if the protected f at level zero is lost.

Take the remaining ladders, blocks, good groups and markers of [unbounded donors §§3–4](unbounded_station_donors.md#3-large-multiplicities-and-a-common-sweep). In the two values of \(A_0\) use \(F^{24}\) in place of \(F^8\), absorbing the preceding losses. All three asymptotic conditions on \(A_0,V,F\) still hold, with \(P_0=\lceil A_0^{10}\rceil\). Thus one has \(\Omega(m/(V A_0))\) disjoint good blocks of V records. Always call the x rail X and the y rail Y, orienting their coordinates to increase together along the selected monotone ladder. Coordinates on each rail remain constant modulo \(2p\).

In each marker gap take the indicated disjoint triples with coordinate span at most \(P_0^2\). A passage along Y can detour by any two of a triple's rungs via X or go straight. The gain menu has difference gcd exactly g by the signed neighboring-pair identity and variation on a single crossing, as in [station prices §3](station_price_gcd.md#3-heavy-pairs). Normalizing and using \(P_0^3\) such triples supplies a pair differing by exactly g with the lower price congruent to straight Y travel modulo g. The used X intervals lie strictly inside the gap. For the markers with coordinates \(X_i,Y_i\), put \(Z_i=X_i+Y_i\) and let \(\tau_i\) be the cumulative deviation of these lower choices from straight Y travel. The same calculation gives
\[
              \tau_i\equiv0\bmod g,\qquad
              |\tau_j-\tau_i|\le2(Z_j-Z_i)\quad (i<j).
\]
It uses disjoint rail intervals and the rung cap \(F=o(P_0)\).

## 4. Two independent ends

Apply [the angular calculation](unbounded_station_donors.md#5-a-donor-chosen-after-the-local-scale-is-known), fixing \(0<\theta<10^{-7}/(C+1)\). Obtain a dyadic parent of length R in \([V^{1/4},V^{1/2}]\), regular to total variation \(\theta^3\) in children of length \(e\le R/P_0^{20}\). There are \(\gtrsim_\theta R/P_0^5\) markers within \(\theta^2R\) of its center. Use the record offers anew at
\[
                          s=\lfloor R/(100(C+1))\rfloor .
\]
The earlier thinning only determined the records and their orientations. It need not supply this later offer. Keep common test, Q, signs, positions and both wire residues modulo g in the central set. This costs at most \(O(F^6\log m)=o(P_0)\) in multiplicity. The first and last of these, now called markers i and j, have marker-rank gap at least \(R/P_0^7\). Use their assigned wires, first and second respectively. Denote their crossing coordinates from x by \(r_i,r_j\).

Take indices a,b near the one-third and two-third ranks between i and j. On the middle from \(Y_a\) to \(Y_b\) use the two choices at step g in each gap, giving a total of
\[
                      Y_b-Y_a+\tau_b-\tau_a+gk,\qquad
                              0\le k\le b-a .
\]
Here k counts marker gaps at their upper choice. For turns \(l<i<j<t\), the [two possible ends of the sweep](three_step_wires.md#4-independent-choice-of-both-ends-of-the-sweep) give the lengths
\[
\begin{array}{c|cc}
 &+&-\\ \hline
 \text{left}&-Z_l+p+r_i+X_i+Y_a&
                 -Z_l+3p-r_i+Y_i+X_a\\
 \text{right}&Z_t+p+r_j-X_j-Y_b&
                  Z_t+3p-r_j-X_b-Y_j .
\end{array}
\]
Indeed the positive choice exits to X, visits the outer turning rung and uses Y to meet the middle. The negative choice exits to Y, goes to that outer turn, returns on X to a or b, then crosses by p to Y. Its additional rung at the middle boundary is available because all middle detours use strictly interior ranks of their gaps. On each side the first and second routes occupy just their own outer regions of both rails, disjoint from the opposite side. Both partial endpoint rungs use the designated crossing only up to the stated wire, so the combinations and the two wires are genuinely simple.

The resulting horizontal length is \(Z_t-Z_l+A+gk\), where
\[
         |A|\le 8F+5(Z_j-Z_i)\le 12\theta^2 R
\]
for large m. Modulo g it is exactly \(\pm r_i\pm r_j\) with the selected signs. In (2) let \(P=Q\) and in (3) let \(P=2Q\). Subtract the actual two wire prices and A from P to give \(W'\). Thus \(g\mid W'\) and \(100\theta R\le W'\le R/8\), since \(s/2-F\) and \(2Cs\) are the lower and upper bounds before A. Use two occupied children at translation \((\lfloor W'/e\rfloor-1)e\) as in the angular argument, with the first child between \(10\theta R\) and \(20\theta R\) to the left of the center. The two outer markers there satisfy
\[
                    0\le W'-(Z_t-Z_l)\le3e<g(b-a).
\]
Both the target and Z difference are multiples of g, so the middle choices attain P. The openings in different blocks are private off H, and \(\Omega(m/(V A_0))\) exceeds the fixed-power charge \(O(|H|\log m)\). This proves the result.

## 5. Endpoint formulation and a direct short-station test

The argument also works with full **proper** approaches to the labels. Keep the same pierced-pattern hypothesis at a middle site. For the tests (2),(3) only, one can instead take a price a from x or y to H on the private support, internally avoiding the entire rail. Write \(\delta=0\) for x or \(\delta=1\) for y. Its signed price is \(a+\delta p\). An approach using the opposite tip is excluded in this formulation, since that tip could lie on the other flank of the sweep.

Assume that at each s there are two such offers. A short offer costs at most \(2F\). A long one costs \(Q-\sigma\) with \(s/3\le\sigma\le C's\). Take one of each, or two long ones at the same Q, again allowing repetition. Require that the sum of the signed prices be congruent to Q or \(2Q\) respectively modulo g. Then the same count holds. Indeed the light end charges are a and \(a+p\), and the left sweep lengths omitting the approach price itself are
\[
                 -Z_l+p+X_i+Y_a,\qquad -Z_l+2p+Y_i+X_a ,
\]
with the analogous right expressions. These give the same total residue rule. All bin-exclusion checks are unchanged, and the new constants are absorbed by increasing C before choosing s. The middle-site formulation maps into this one by using the appropriate side approach. In particular a given wire of price c at i has signed prices \(c+i\) and \(c+2p-i\).

Here is a useful sufficient condition. Let S be the set of signed short prices on the record modulo g. For a long-wire position j define
\[
 \mathcal B_j=(\mathbb Z/g\mathbb Z)\setminus
  \left((S+j)\cup(S-j)\cup
              \{t:2t\in\{0,2j,-2j\}\bmod g\}\right).
\]
If at each s **some** long offer \(Q-\sigma\) at j has \(\sigma\notin\mathcal B_j\), the result holds. Indeed the first two sets are mixed choices, and the third uses that donor twice on different records by thinning. Thus the test applies to all discounts at a position with \(\mathcal B_j=\varnothing\). More generally at a fixed scale take the union D of the sets \(\{\sigma+j,\sigma-j\}\) from **all** donors at that scale, even with different Q. Whenever \(|D|+|S|>g\) the mixed test succeeds. Only the selected offer enters the Q thinning. In particular \(2r+|S|>2p\) suffices when r different interior positions offer donors with the same discount residue modulo \(2p\), irrespective of their powers, using the short set taken modulo \(2p\). In this last criterion retain the piercing hypothesis at the corresponding modulus.

For example take \(p=4\), a short wire of cost c at one of the three positions, and a donor available at a neighboring position at each scale. If twice the signed prices, allowing any two choices of sign, can give zero modulo eight, the [short station test](station_price_gcd.md) applies already with this one short wire, using the two actual tips. For this example take \(c+4\le F\). Otherwise a short outer wire has \(c\equiv2\bmod4\) and a short central wire has c odd. In the former case its two signed prices shifted by \(\pm2\) cover all odd residues, and a central donor can pay every even discount by (3). In the latter case the short prices shifted by \(\pm1\) or \(\pm3\) cover all even residues, and an outer donor pays every odd discount by (3). Thus both orders of adjacent short and long wires are excluded, subject in the mixed test to the fixed-label piercing condition. This arithmetic is a special case of the test for arbitrary p.

## 6. A nearby dyadic and the remaining four-step residues

In (2) the short cost c can also be replaced by the actual price \(Q+c\) at its own fixed position, with \(|c|\le s/6\). Use c in the congruence as written and the target \(2Q\). The horizontal target after subtracting the two wire prices is between \(s/3\) and \((C+1)s\). This works unchanged at the light finish and the two central markers, since the same Q is retained there. In the proper endpoint formulation the same statement works with tolerance \(s/12\). The sign of c is immaterial. Thus an actual power arm at Q can sometimes replace a small arm, but an unrelated power at the other end does not justify this test.

Here is a more detailed residue consequence at \(p=4\), with just that crossing in the menu. Use all short wires with \(c+4\le F\). Write their signed pairs as \(c\pm i\bmod8\). At a scale s give a donor with \(Q-\sigma\) at j the signed pair \(-\sigma\pm j\bmod8\). Each position is one of the three internal sites. Exclusion by short arms alone has the following exact complement. All available short pairs, if any, must equal one and the same member of
\[
                        \{1,3\},\quad \{5,7\},\quad
                        \{1,5\},\quad \{3,7\}.                 \tag{5}
\]
Indeed if a short pair contains an even residue, either one element is 0 or 4 or the pair is \(\{2,6\}\). In all cases a sum of two available residues is zero. For odd pairs the two different elements must avoid being opposite, giving (5). Two different members of (5) always have an opposite pair in their union. Hence any failure of this complement gives the [two short positions test](station_price_gcd.md#4-the-full-record-test-in-signed-coordinates).

The same argument with (2),(3) implies the following. Among records already having **one** short wire and the piercing hypothesis, except for \(O(m/F)\) records there is a scale s at which **all** available donor pairs, irrespective of Q, equal that same member of (5). This includes the possibility of no donor. Indeed any donor outside (5) qualifies with itself, and any different member qualifies with the short wire. If no scale obstructs the test, select one witness at every scale for §1. Without any short offer the same conclusion instead holds separately within each Q at one common obstructing scale. Here one first fixes the allowed range of discounts and the polynomial bound on Q.

At that scale, if a donor is present and an actual Q itself is available at a middle position, the pair from Q at that position must be compatible with the donor in the sense of **avoiding** opposite residues, or else the preceding near-dyadic extension applies. For instance at j equal to 1 or 3 a donor outside the self-compatible case always pairs successfully with an exact Q at the same position. Its odd pair in (5) has elements separated by two, meeting \(\{j,-j\}\), which is invariant under negation. No proximity of different dyadics is used.

## 7. Independent small variations of a discounted wire

This gives a family with no need for either a separate short wire or a separate piercing hypothesis. Retain the rail, privacy and crossing assumptions of §1. At each scale s in its range suppose a record has a wire of price \(Q-\sigma\) with \(s\le\sigma\le Cs\). It has at least \(g-1\) independent substitutions on disjoint segments of that wire, all at the same actual final label. Each substitution menu contains the original segment price and has differences generating all residues modulo g. The sum of diameters for the \(g-1\) chosen menus is at most \(s/2\). Use only genuine substitutions preserving a permissible simple wire in every combination. Then again there are fewer than \(m/F\) records under these hypotheses.

Indeed the menus together cover all residues modulo g by the same sumset-growth argument as in §2. Changing any subset shifts the total by at most \(s/2\). Some resulting discount is zero modulo g and lies between \(s/2\) and \((C+1)s\), giving (3) with the two opposite signs. For the piercing condition use the variations just at \(s=\lceil F^{1000}\rceil\), so the diameter is \(m^{o(1)}\). A sufficient physical source is \(g-1\) nonbare ordinary slots along the chosen wire with total maximum at most \(s/2\). Fix the other portions. Each indicated slot offers a unit pair, even if the original price is neither member of the pair.

With piercing supplied separately fewer changes can suffice. For a given wire position j and dyadic Q, collect the actual discounts in \([s/2,(C+1)s]\) and put
\[
               D_j=\{\sigma+j,\sigma-j:
                        \sigma\text{ a collected discount}\}\bmod g .
\]
If (3) fails, \(D_j\) misses its own negative and so has size at most \((g-\gcd(g,2))/2\). If (2) fails it also misses the short set S. In particular a run of \(\lceil g/2\rceil\) consecutive discounts already suffices without a short price. A run with that many terms follows from one fewer independent unit pairs with the same diameter allowance.

At \(p=4,\ g=8\), **one** such unit pair is enough for the discount test. Indeed two wire prices of opposite parity ensure the self-compatible case at j by (5), and two prices differing by two also suffice. At an outer position, at most one of them can be two modulo four. At the central position two odd prices differing by two give opposite residues between the two signed pairs. Thus on a bank with a piercing wire, except for \(O(m/F)\) records there must be a scale s where every wire with any discount in \([s,Cs]\) avoids every nonbare unit-pair slot of maximum at most \(s/2\) along it. This assertion only concerns slots whose whole choice is free at the same actual tips, and allows the obstructing scale to have no such discounted wires at all.

The [finite controls](check_mixed_station_sweeps.py) and [receipt](check_mixed_station_sweeps.txt) check the signed sweep lengths and disjointness, modular alternatives and the separate [count with short powers](short_placement_margin.md). They do not verify the asymptotic hypotheses.
