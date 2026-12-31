# Simultaneous arithmetic progressions wider than the exterior edit bound

31 December 2026 UTC. Combine [large summed savings](rank_displacements.md), [the original-step extraction](original_step.md) and [Vivian 678](https://github.com/EvanDashRust/Conjecture-Killers/blob/9560471d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-678.md). We localize the choices, fix the real outside pairing and **repeat**. There are polynomially many disjoint regions. In *each* region a genuine progression has total span greater than the exterior edit bound. This does not replace its step by one.

## 1. Statement

Use the [physical hypotheses](polynomial_switches.md#1-result) on G, F, n, N, z and t, with low-site and damage counts \(O(n^{1-\epsilon})\). As there take \(\lambda>0\) for the [original block diameter](many_prescriptions.md#2-two-distance-observations) exponent and fix
\[
 \beta=\min(\epsilon,\lambda,1/4)/10,\quad
 \xi=\beta/5000,\quad
 g=\lceil n^{1-\beta}\rceil,\qquad
 U=\lceil n^{1-\beta/30}\rceil.
\]
Let C be **any** simple cycle in F of length \(m\ge n^{1-\xi}\). For all sufficiently large n we can find another cycle \(C'\) in F sharing all but \(O(n^{1-\beta/50})\) edges with C, and
\[
                    q=\lfloor n^{\beta/100}\rfloor
\]
vertex-disjoint regions meeting \(C'\) in at most four disjoint closed arcs apiece, each containing its arcs and having order at most \(4U\). A region need not be connected. In each region i there are choices of **disjoint paths in the exact pairing of its arcs**, with total prices containing
\[
      a_i+j d_i\quad(0\le j\le K_i),\qquad
      K_i\ge n^{\beta/8},\quad
      1\le d_i\le4g,\quad K_i d_i\ge n^{1-3\beta}.              \tag{1}
\]
The choices in all regions can be varied independently, always on one simple physical cycle. The progression can be taken with its first price used by \(C'\). In particular reorientation of the rest of an original cycle during construction does not affect the named endpoint pairs used at the end.

Write \(m'=|C'|\sim m\). The whole family lies inside the [reservation budget](reserved_arcs.md#1-holding-private-regions) at \(m'\), with its exterior edit bound
\[
             g_*\ll n^{1-\lambda/2+8\xi}=o(n^{1-3\beta}).      \tag{2}
\]
Indeed the original block is the same since an edge is retained. The total order of the regions is \(O(qU)=o(n(m'/n)^{18})\), the number of arcs is at most \(4q=o(m'/g_*)\), and the original z and t losses meet that test. The total menu within the regions therefore misses at least one integer in **every** interval of \(g_*\) consecutive integers. In particular every \(d_i\ge2\).

## 2. Iteration parameters

Contract previously reserved arcs **only as bookkeeping**. Delete all their region vertices except the named endpoints, and any remaining edges of the regions. Protect those endpoints, keeping one formal link per arc in the physical pairing already obtained. The term contract here means replacement by a link, with no identification of the ends. All such links are forced and the earlier interiors stay unavailable. No price or cycle comparison is made in a graph containing formal links.

One new region will use at most \(4U\) sites and require a change of at most \(O(U)\) edges of the current cycle in total. Consequently throughout the q stages the total additional damage is \(O(qU)=O(n^{1-\beta/50})\), the number of protected ends is \(O(q)\), and the remaining real length is at least \(m-o(m)\). The G-distances on all real portions are \(O(n^{1-10\beta})\). Each current ring lifts, by using the earlier regions, to a simple cycle of the same block since the total change is \(o(m)\). Within an individual stage we can also make
\[
                   l=\lfloor n^{\beta/2}\rfloor
\]
successive changes as in [the large-edit test](rank_displacements.md#2-large-edit-alternative-at-one-step), freezing old and new open parts and formalizing the new connections. Their total additional price in damage sites and changed edges is \(O(l g)=o(U)\).

Here is the precise adjustment of that test to the larger damage. Keep its g and \(r=\lceil n^{1-3\beta}\rceil\), the same \(O(n^\beta)\) bin count, and set
\[
      Q=\lceil n^{\beta/300}\rceil,\qquad p_*=n^{1-\beta/600}.
\]
Total cut cover over the disjoint balls remains \(O(n^{1-\beta})\). With t enlarged to \(O(n^{1-\beta/50})\), the summed distances across the two-rail regions with crossings are \(O(n^{1-\beta/150})\). Thus the total loss for long rungs and the charge in [the displacement bound](rank_displacements.md#1-two-ordered-rails-and-a-metric-charge) is
\(O(n/Q+Qn^{1-\beta/150}+n^{2\beta})=o(p_*)\).
Dropping one unpaired switch per interval pair still costs \(O(n^{1-\beta})\).
 When the summed crossing count is below \(p_*\), the aggregate separator test gives a distance sum \(O(n^{1-\beta/1800})=o(m)\). These are all the metric and size uses. We therefore have the same two alternatives at each step, now using this \(p_*\) in the second alternative. The real length stays above \(m/2\) even during a stage.

## 3. A stage with l large edits

First suppose the large edit is obtained every time. As in [the private iteration](protected_switches.md#3-iterating-with-the-correct-wiring), on the ring at the **beginning of the stage** we have a list of disjoint single returns and two-pairing switches, all giving a single ring when jointly changed. The changes miss all earlier regions. Each individual return or switch saves between r and g. The total support order is \(O(lg)=o(U)\) using only the actual old intervals and new passages. Their old intervals all lie on real portions at the start of the stage.

First trim **all earlier protected endpoints** from these starting real portions. No old interval is touched, and this creates only \(O(1+q)\) remaining runs. Break those runs into blocks of consecutive sites, each of order at most \(\lfloor U/2\rfloor\), without cutting any old interval. Indeed use each old interval as one item and remaining sites as singletons, packing greedily within each real portion. There are at most \(O(n/U+q)=O(n^{\beta/30})\) blocks since each item has size \(O(g)=o(U)\). Cut a closed cycle between items if needed. Omit any block with no old interval from selection. In particular, every selected block has at least two sites. An outside strand may be cut at an interior point of a single abstract edge.

If at least \(l/2\) changes are single returns, some one block contains \(\Omega(l/n^{\beta/30})\) of them. Take this block and those choices. The boundary consists of its two ends and all subsets work. Otherwise the binary switches have rank at least \(l/2\), since the single returns never affect the pairing and the joint state is connected.

In the switch case use the [rectangular localization](uniform_switch_rank.md#4-localizing-the-rank). Sort switches by their pair of blocks. Some rectangular block of the binary matrix has rank \(\Omega(n^{\beta/2-4\beta/30})\). Keep the two classes indexing its rows and columns. The principal rank on their union is at least this large. They use at most four blocks and no other changes need be made. In the reference tour outside the retained blocks there are at most four strands. Each strand includes its actual connecting edges or earlier formal links and carries no selected switch visit.

Apply [Vivian 678 (1)](https://github.com/EvanDashRust/Conjecture-Killers/blob/9560471d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-678.md#1-statement-and-boundary-test) here, counting the outside strands of the chosen blocks. This gives independently changeable groups of at most four switches with **one common pairing at the block ends**, after leaving some other switches fixed in their changed states. There are at least
\[
                c\, n^{11\beta/60}/\sqrt{\log n}
\]
groups. The same lower bound holds in the single-return case. Use the blocks and selected supports as our new region. Its order is at most \(2U+o(U)\). On cutting away the outside strands from any of the selected one-circuit states, there are only disjoint paths in the common pairing, with no additional circuit. The region meets the rest only at its ends on these configurations. We take **this** pairing for the next stage, whether or not it was the one at the start of the current stage.

All these independent groups save at least r and at most \(4g\). Their total is at most n since changing all is possible with true positive lengths. The [original-step lemma](original_step.md#1-finite-lemma) yields a progression with at least \(n^{\beta/8}\) steps of one original size. Its span is at least r. Recenter within the region to use the first price. This changes at most \(O(U)\) edges of the overall cycle, including edges omitted from its old blocks. We have proved (1) in this case.

## 4. A stage with many smaller changes

Now suppose at some step we obtain the bank in the second alternative. Use the real circuit obtained upon lifting the large steps already made **in their changed states**, with the earlier reserved links still held. The new changes are private from those large steps. They have total saving \(\Omega(p_*)\), individual savings at most \(2r\), and arise in \(O(n^{2\beta})\) pairs of intervals X,Y. There is one pair with savings of sum
\[
                         \Omega(n^{1-(2+1/600)\beta}).
\]

Use the **whole pair** of intervals (or the one nonempty interval) as the old arcs of the new region. Their order together is at most \(2\lfloor g/100\rfloor\). All the new passages together have length less than the number of dropped edges for the joint change, hence at most the total old length of the pair. Thus the entire region made of these intervals and alternatives has order \(O(g)=o(U)\), even if the ambient channel neighborhood was large. All subsets give disjoint paths in the same pairing on these intervals, by [the displacement argument](rank_displacements.md#2-large-edit-alternative-at-one-step). The earlier formal links are disjoint from this region.

In a dyadic class \([a,2a)\) of individual savings with the greatest total, the count M satisfies
\[
                 M a\gg n^{1-(2+1/600)\beta}/\log n,\qquad
                            a\le2r.
\]
The [original-step lemma](original_step.md) gives at least \(M/O(\log^2 n)\) independent choices with one of these original steps. Their count exceeds \(n^{\beta/8}\) and their span exceeds \(n^{1-3\beta}\) for large n. The upper step bound also holds. This completes the construction and verifies the induction costs of §2. At no point is an earlier reserve dependent on retaining a particular unprotected segment of the later outside route.

## 5. Exact modular obstruction

Choose a largest step d among these regions, with count K. Let A be the set of increments using at most \(s=\lfloor n^{\beta/12}\rfloor\) steps in each of the other regions, all choices independent. Then
\[
                        A\bmod d\ne\mathbb Z/d\mathbb Z .       \tag{3}
\]
Indeed \(0\le A\le q s d=o(Kd)\), where the inequalities mean they hold at every member of A. If every residue were attained, adding \(0,d,\ldots,Kd\) would fill every integer between \(\max A\) and \(Kd\), contradicting (2). Also one can instead allow **any** additional disjoint independently compatible reserve in the same aggregate region budget with span \(o(Kd)\) and fixed external pairing. Its increments, together with A, must still miss a residue. This latter assertion requires the enlarged family to remain admissible for [reserved arcs](reserved_arcs.md#1-holding-private-regions).

An independent review checked the scale choices and the step extraction and identified the need to trim protected endpoints from the selecting blocks in §3. That trim is included above. The earlier controls for [step extraction](check_original_step.txt), [channel displacements](check_rank_displacements.txt) and [Vivian 678](https://github.com/EvanDashRust/Conjecture-Killers/blob/9560471d/Research/Erdos64/Vivian_Campaign_2026-12-25/check_pass_678.txt) are separate from the [parameter and residue checks](check_reserved_progressions.txt) here. These are written proofs and finite checks. The residue obstruction need not mean an exact common divisor greater than one. The length assumption also remains substantive.
