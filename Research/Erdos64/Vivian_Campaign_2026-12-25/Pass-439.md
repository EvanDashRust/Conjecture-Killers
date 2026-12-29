# Pass 439 — Variable-power rails and long private arms on physical rims

29 December 2026 UTC. **Written quantitative transfer.** This incorporates Mabel's [no-raw physical tile cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/physical_tile_cut.md), [terminal-omission pricing](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/terminal_omission.md), and [stationary marked-line theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/no_raw_exact_line.md). In particular the first result below no longer requires one **fixed** finite arm price repeated along a line. It allows varying and even diverging prices under a quantitative bound relative to its length. The second handles exact arms without a stationary law. The third avoids charging all label-mediated long approaches as if their endpoints were off the original rims. It yields a growth test for **vertex-disjoint** cycle packing, separately from the [change-of-fee packing](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/arm_fee_change.md) with repeated occupancy.

## 1. A variable-correction integer selection lemma

Let \(0=F_0<F_1<\cdots<F_{m-1}=R\) be integer marks, \(m\ge2\), \(\rho=m/(R+1)\). Let \(a\ge1\) be an integer step. For each eligible dyadic D, suppose that for every \(i<j\) the set of available test lengths includes
\[
             F_j-F_i+c_{ij,D}+a u,\qquad 0\le u\le j-i,\quad u\in\mathbb Z ,
\tag{1}
\]
all congruent to D modulo a, with \(|c_{ij,D}|\le W\). Unlike the earlier [fixed correction estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/discrete_scales.md), the correction can depend on both endpoints as well as D, and \(W\) need not be fixed. The choices within one test must be genuine; the different pair tests need not occur simultaneously.

**Claim.** Among eligible dyadics in
\[
                  2^{14}(W+1)/\rho\le D\le R
\tag{2}
\]
all but \(O((1+\log(1/\rho))^2)\) are attained, each by at least \(m/2\) different left indices. The constant is absolute and independent of W. If the range is empty no assertion is made.

**Proof.** Pad the integer interval to power-of-two size \(T\), \(R+1\le T<2(R+1)\). Take b least with \(2^b\ge1024/\rho\). Discard the at most four scales with \(16D>T\). At a remaining scale D (also \(D\ge2^b\) by (2)) partition into parents of \(16D\) integer sites, each with children of \(S=D/2^b\) sites. Call a parent regular if its p marks satisfy \(p\ge\rho D\), and their normalized distribution on children has total variation at most \(1/1024\) from uniform.

Write \(W'= \lceil W\rceil\) and \(Q=D-W'\). For a source child numbered u in the first \(14D\) sites, take target child \(v=u+\lfloor Q/S\rfloor-1\). It lies strictly to the right within the parent. For arbitrary chosen source/target marks,
\[
                     Q-3S < F_j-F_i\le Q .
\]
The whole children strictly between them cover at least \(D/4\) sites, since \(Q\ge D/2\) by (2) and \(S\le\rho D/1024\). Consequently \(j-i\ge p(1/64-1/1024)\ge15\rho D/1024\). With the actual correction, the lower available value in (1) is at most D, and its shortfall is at most \(2W'+3S\le5\rho D/1024\). The latter inequality uses (2) with slack. Thus the congruence and the nonnegative step choices supply D exactly, for every choice of source and target mark in these children. This is the only part where the variable corrections enter.

Empty children of a regular parent have uniform mass at most \(1/1024\). The source-to-target translation is injective, so sources with empty targets occupy mark mass at most \(2/1024\), including their possible deviation from uniform. The omitted last \(2D\) sites lose at most \(1/8+1/1024\). Therefore over \(4/5\) of marks in each regular parent are successful left indices. If fewer than \(m/2\) of all indices succeed, regular parents contain less than \(5m/8\). Parents with \(p<\rho D\) contain fewer than \(T\rho/16<m/8\) marks. At least a quarter of all mark mass is thus in parents of substantial total-variation discrepancy.

For completeness the entropy ledger is
\[
                 \Phi(\mathcal I)=\sum_{I\in\mathcal I}
                      \frac{p_I}{m}\log\frac{p_I T}{m|I|}.
\]
For dyadic equal-sized partitions this grows from zero to \(\log(T/m)\). Over refinement from each parent to its children its increase is the conditional relative entropy from uniform averaged by mark mass, at least twice the mass-weighted squared total variation (binary grouping and convexity). Every failing scale costs at least \(1/(2\cdot1024^2)\) across \(b+4\) levels. Each level is charged at most \(b+4\) times. The number of failing scales is at most \(2\cdot1024^2(b+4)\log(T/m)\), plus the four dropped large scales. Since \(b=O(1+\log(1/\rho))\), this proves the claim.

## 2. Physical variable-power arms with changes; several labels

Suppose an actual path has many ordered private arm records, and between each successive retained pair an independent change of length exactly a is available. Baseline coordinates are \(F_i\) as above, and every choice of changes between a given pair preserves a simple rail. The \(i\)-th arm offers one genuine **power** \(p_i\le W_0\), including one or two. Retain a common coordinate residue and a common power residue c modulo a; separate physical labels may be retained, and \(c\) is the residue of an actual power. For a pair the baseline cycle/opening correction is \(p_i+p_j\), at most \(2W_0\); the test (1) has step a, since each span has at least \(j-i\) independent changes if there is one between successive records. Thus the lemma applies with \(W=2W_0\). There is no assumption that the \(p_i\)'s are equal or bounded by a fixed constant. If \(v_2(a)\le v_2(2p_i)\), eligible powers are exactly the exponents in eventually periodic residue classes modulo the order of two in the odd part of a. At least one such class is infinite, since \(2c\) is the residue of twice a power. The input congruence is the same at all retained pairs.

For a single common exterior label outside the path and all supports, a hit is a genuine dyadic. Hence, at fixed positive retained density and fixed a, \(W_0=o(R)\) suffices for a contradiction provided that the residue has eligible powers unbounded in exponent. This replaces finite-price tightness by a sublinear uniform cutoff on a dense bank already having the required independent changes. In particular if the available arm powers all diverge while staying \(o(R)\), the two-part condition holds for fixed a eventually. One can thin by at most \(a^2\) residue classes.

For several actual labels, \(h\ge2\), assume that disjoint closed record spans use disjoint supports outside the labels, including all the rail alternatives and arms. Labels are disjoint from those supports. If an attained dyadic returns to the same label it already contradicts avoidance. Otherwise select one real opening per successful left index. Every such baseline span is at most \(D+W\le2D\), since changes have nonnegative increments. Greedily from the earliest remaining left index keep its closed span, discarding left indices in it; at most \(2D+1\) integer starts are lost each time. Thus at a good scale there are at least \(m/(2(2D+1))\) disjoint openings. Project on labels at this one price D: repeated pairs give a real \(2D\)-cycle, and a subgraph of minimum degree three would have order below N, giving a dyadic whose length multiplies by D on the private lift. Hence there are at most \(2h-3\) openings. In particular **all eligible D in (2) with \(D\le m/(16h)\)** must be exceptional (the lower bound strictly exceeds \(2h-3\)). If more than the entropy bound number of eligible scales fit between these cutoffs, the configuration is impossible.

The scale cutoff depends on the label count as well as density. For example fixed a and \(\rho\), \(hW_0/R\to0\) is sufficient. For \(\rho\) tending to zero, one needs the number of eligible scales after the explicit cutoffs to dominate \(O(\log^2(1/\rho))\); it is not enough merely to have \(W_0=o(R)\). These estimates are for already supplied independent local changes, not a proof of their existence in every physical core.

## 3. Exact-line two-image count with moving label endpoints

Use \(r\) sites of a bare physical path indexed by consecutive integers. At s distinct sites use private arms with actual power prices \(p_i\le K\), \(K\ge1\) a power. Arms may end at different real labels, but their interiors miss the path and all labels, and are private outside labels. Put the two images
\[
                     i+p_i,\qquad i-p_i+4K .
\tag{3}
\]
An equal-sign collision at two different bases gives an actual opening of length twice the larger power; that power is at least two since the bases are different. An opposite-sign collision gives length \(4K\). The two images at one base cannot coincide since \(p_i\le K\). Every collision span along the path is at most \(4K\). If both labels coincide the collision already closes a dyadic. Otherwise take a maximal vertex-disjoint family of closed collision spans; by the fixed-power projection there are at most
\[
               J=(2h-3)(\lfloor\log_2(4K)\rfloor-1)
\]
when \(h\ge2\), and zero for \(h=1\). Remove all positions in these spans and within \(4K\) of them, at a cost of at most \((12K+1)J\) sites. A collision between surviving bases cannot meet a selected span (its own length is at most \(4K\)); maximality excludes it. Thus the surviving images are all distinct and lie in an integer interval with at most \(r+4K\) sites. We obtain
\[
                        s\le r/2+2K+(12K+1)J.                 \tag{4}
\]
For one label this recovers the two-image estimate of Mabel's exact-line argument. In particular **sublinear**, rather than uniformly bounded, power choices suffice for a finite density contradiction whenever \(hK\log(2K)=o(r)\) (one label only needs \(K=o(r)\)). No stationary assumptions are needed in (4). The formula does not establish that a physical return core admits a family of density greater than one half; that is a separate structural step.

## 4. Many expensive complete arms force disjoint internal cycles

Use the real vertex-disjoint rim family of total size R and q members in a physical dyadic-free graph of order at most N. Let H be h actual labels, possibly on old rims. The starts of a bank of private complete arms lie on distinct rim sites outside H. Open regions miss every old rim and every label; use genuine actual two-terminal arms with the full interior degree condition, or prescribed label exits of successful joints, as in [terminal omission](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/terminal_omission.md). A fixed prefix is allowed as in that result and the entire support must remain private, with no other rim or label. Use constants c,C of that theorem.

Restrict to a bank of k arms of true through maximum at least \(T\), with prefix price at most \(cT/4\), and T sufficiently large. Set \(G=\lfloor cT/(8C\log_2(2T))\rfloor\), reducing its constant if necessary to have \(G\ge4\) and \(CG\log_2(2G)\le cT/4\). An arm whose interior (after omitting the actual terminal sites) has circumference less than G now has a real interval of signed cost at most \(-cT/2\), even after the prefix. Call this short-interior class k0. For a joint with a specified final label the interval has that same label throughout, by terminal omission.

Split the original rims at all visited labels; disregard arms whose bases are labels (the hypotheses already exclude them). In the remaining linear lists take disjoint bins of at most \(\lfloor cT/4\rfloor\) consecutive sites, padding the end costs by one if needed. There are \(O(q+h+R/T)\) bins. Pair consecutive short-interior arm starts within each bin. Distinct pairs give disjoint closed rail spans, avoiding all labels. For each, the sum of the two real intervals plus the actual intervening rail length has signed cost at most \(-3cT/4\). It is a genuine interval of path prices between its two labels, or a closed cycle if they coincide. Its minimum is at least three, so its upper endpoint at least twice its minimum guarantees a dyadic. Choose one such power at each pair.

For any fixed price the projections on the labels are simple and 2-degenerate exactly as in Section 2. If Kp is the number of possible power exponents for these genuine paths (for example \(O(\log(2m_{\rm circ}))\) in a 2-connected physical host of circumference \(m_{\rm circ}\), by the simple-path bound \(m_{\rm circ}^2\)), then the pair count is at most \((2h-3)K_p\) for \(h\ge2\), zero for h=1. Since pairing leaves at most one start per bin,
\[
                     k_0\le O(q+h+R/T+h K_p).
\tag{5}
\]
Thus all but this many of the tested expensive arms contain a physical cycle of length **at least \(G=\Omega(T/\log(2T))\)** wholly in their open interiors. Such cycles are disjoint from each other and from every original rim. The estimate remains valid for labels on the originally packed rims: their sites were cut out of the bins, so no label occurs as a rail interior of any projected opening. If the reference packing allows repeated rim occupancy, the same proof after cutting repeated sites loses at most two times the excess-occupancy count of arm starts and adds that count to the bin error.

This yields a disjoint-packing fee comparison without relying on allowing repeated use of an old rim site. Write \(\Psi(f)\) for maximum *total length of vertex-disjoint cycles* of individual lengths at least f. If the old packing realizes \(\Psi(f)\), \(g\le G\), and \(g\le f\), append one of the verified internal cycles from each remaining expensive arm. Then
\[
 \Psi(g)\ge\Psi(f)+G\left(k-O(q+h+R/T+hK_p)\right).
\tag{6}
\]
The gain has the loss factor \(\log T\) but all additions are completely disjoint. In particular if \(G\ge f\), maximality at unchanged threshold rules out more expensive arms than the right-hand error in (5). This is a useful direct-physical-price alternative to the fixed-fee growth route of Mabel's arm_fee_change. It does not yet supply a universal upper bound on ambient order divided by the first packing size, nor the required bank of expensive arms at many successive scales.

## Verification and remaining problem

The finite replay checks variable-correction arithmetic at the many possible endpoints, regular-child availability, image collision signs/radii and disjoint-hit counting bounds. These are arithmetic and topology tests, not a finite census or proof-assistant verification of the new bounds. The argument still needs a physical mechanism forcing a sufficiently dense changing line with sublinear arm prices (or the stated multi-label variant), or the favorable disjoint packing growth schedule. Mabel's [black-box fan obstruction](https://github.com/EvanDashRust/Conjecture-Killers/blob/5ccb6eed337fda9f8b7d200f1025fea82aa069ef/Research/Erdos64/work/astra63/no_raw_fan.md) shows why bounded-offset tests alone cannot be advertised as an unrestricted marked-arm law. There is still no unrestricted numerical vertex ceiling.

## 5. Variable changes: no fixed step needs to recur globally

There is a further useful weakening of Section 1. Suppose the available progression for *each* pair has its own positive integer step \(a_{ij,D}\), starts at \(F_j-F_i+c_{ij,D}\) with \(|c_{ij,D}|\le W\), and has width at least \(\eta(j-i)\) for some \(0<\eta\le1\). Assume the base is congruent to D modulo this particular step. The progression may end at any larger value obtainable on that pair's same physical support. Then in the range
\[
                2^{14}(W+1)/(\eta\rho)\le D\le R
\]
all but \(O((1+\log(1/(\eta\rho)))(1+\log(1/\rho)))\) eligible dyadics are attained by at least \(m/2\) distinct left indices. Indeed use \(2^b\ge1024/(\eta\rho)\) in the same regular-parent proof. Its pair gap still has rank difference at least \(15\rho D/1024\), but the variable available width is at least \(15\eta\rho D/1024\). The shortfall is at most \(2W'+3S\le5\eta\rho D/1024\). The congruence therefore works with that pair's own step. The entropy charge is unchanged except for \(b+4\) levels rather than its previous value, which proves the asserted product bound.

Here is an application on a real rail with arbitrary bounded local variability. Suppose between successive retained arm records there is an independent choice of two real path lengths differing by some integer in \(\{1,\ldots,B\}\). The length difference can change at every gap. For a given pair of marks, among its \(j-i\) available changes at least \((j-i)/B\) have a common value \(a_{ij}\) by pigeonhole. Use only these changes, at their actual lower and upper prices, and hold the other gaps at reference lower prices. The resulting progression has width at least \((j-i)/B\) and step \(a_{ij}\mid Q\), where \(Q=\operatorname{lcm}(1,\ldots,B)\). This particular step can be chosen anew for each pair. To arrange congruence, keep one residue of baseline coordinates modulo Q and one residue c of actual power arms modulo Q. Then every dyadic congruent to \(2c\bmod Q\) is congruent at every pair, regardless of its chosen step. These are infinite periodically recurring exponents when the two-part of Q divides \(2c\) (in particular when all arm powers diverge with fixed B). The price correction remains \(p_i+p_j\), independently variable but bounded by \(2W_0\) as before. Apply the variant with \(\eta=1/B\) and use the same multi-label disjoint-span count. Thinning for the residues loses at most \(Q^2\) in the number of records; at fixed B this is a fixed constant. No uniform sign, identity of layouts, or common step at every gap is required, only one genuinely independent bounded change between successive records and support compatibility on each tested pair.

Thus a fixed bounded set of local change costs is sufficient to force a power in a dense real changing line with a sublinear arm cutoff, in the single-label case, even if the local physical configurations never repeat exactly. The same result for multiple labels uses the explicit smaller upper scale \(m/(16h)\). This remains conditional on obtaining the physical independent changes and compatible supports.

## 6. Direct physical sparse-cut dichotomy on a longest rim

Let \(G\) be the actual order-minimum one-defect witness, if it exists, with longest physical cycle C of m edges. Let H be a set of h labels, including its sole bivalent if there is one, such that after deleting H no chord of \(C-H\) and no path with distinct ends in \(C-H\), open interior off C, and no C edge survives. We do not assume that such a small H exists; failing the cut hypothesis is the other routing direction. Assume \(h\log(2m)=o(m)\) in a growing comparison. In particular at least two rim sites remain outside H. Every component off \(C\cup H\) touching a surviving rim base x has just one such base, by the cut hypothesis. It must also contact H, since otherwise it hangs from x in the actual 2-connected witness. Every rim site outside H has degree at least three and hence at least one nonrim incidence. Form the full group at x from all those off-rim components and all direct nonrim incidences to H. Distinct groups are private including their respective bases, outside H. No C edge is in a group.

Fold the actual encountered labels of a group to one z. If duplicates or a new dyadic occur, they give a private power opening between different original labels, exactly as in Pass 437. A real simple path of the 2-connected witness has length at most \(m^2\), so all such failed groups total \(O(h\log(2m))\) by the fixed-power projection. At every successful group, all vertices except x,z are full, and x,z both have at least one incidence. The order is strictly below N because other surviving rim bases are omitted. A direct contact or common neighbor supplies power one or two. Otherwise identify x,z; the merger has degree at least two, and all other sites retain their full degrees. A forced dyadic opens to a genuine power path between the two terminals. Hence every successful group supplies a genuine arm power. This argument doesn't require the two labels at a hanging group to be distinct or the geometry of a rigid logical atom. Moreover both terminal degrees in a successful fold are at most two: otherwise the other site, if a leaf, can be pruned, yielding a smaller one-defect comparison. A single direct edge is handled as a unit. Thus the successful groups are precisely finite terminal-omission inputs with whole interiors, even when a label was on C.

Choose a fixed actual exit and a power in each success (or choose the least available power across exits). There are \(m-O(1+h\log(2m))\) such bases. Take a power K tending to infinity slowly, with \(hK\log(2m)=o(m)\). Split C at the labels on it (one arbitrary cut if none). On these at most \(h+1\) disjoint bare linear intervals apply (3)–(4), using only starts with selected power at most K. Sum the image capacity over the intervals; use one global maximal family of disjoint collisions and the same global projection on H. The bound is
\[
      s_{\le K}\le m/2+2K(h+1)+O(hK\log(2K))=m/2+o(m).
\]
Thus \(m/2-o(m)\) private successful groups have chosen power exceeding K, and their prescribed-exit maxima exceed K. By (5) with \(T=K\) and zero prefix, all but \(O(1+h+m/K+h\log(2m))=o(m)\) of these groups contain a genuine cycle of length at least \(\Omega(K/\log(2K))\) in their open interiors. They are disjoint and off C. In particular this sparse-cut alternative alone implies
\[
                       N\ge m+\Omega(mK/\log(2K)).
\]
The reason for the particular slow scale is to retain both growing private internal cycles and a negligible projection/image error. This is a lower order-growth condition, not a ceiling. For a family of disjoint primary rims the identical argument works if the nonrim cut hypothesis holds relative to their union, and \(K(q+h\log(2R)+h)=o(R)\), using a bound on power exponents of their actual openings. It then gives the disjoint-packing growth in (6).

The dichotomy is useful because the main alternatives are entirely physical: many crossing paths surviving small cuts, or a bank of full private arms with internal growing cycles. To obtain a final upper bound it remains to exclude the former or make the latter growth incompatible across scales. In particular the edge-disjoint lower bound in Mabel's physical tile result alone is not a bound on the necessary vertex cut.
