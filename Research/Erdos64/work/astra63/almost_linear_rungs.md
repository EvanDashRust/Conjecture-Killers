# Almost linearly many rungs in a prescribed-end traversal

31 December 2026 UTC. Written finite argument. It uses only the two orders, without any graph-order comparison, price, degree or dyadic exclusion. In particular a rung may be a long private path. The starting problem and an earlier power bound are in [permutation rungs](permutation_rungs.md).

## 1. Statement

Let P and Q be vertex-disjoint paths, with n pairwise vertex-disjoint rungs from one to the other, with their open interiors off both paths and their contacts all distinct. Use \(n\ge2\). There is a simple path between the two ends of P traversing at least
\[
                  n\,2^{-C\sqrt{\log_2(2n)\log_2(2+\log_2(2n))}}
                                                                  \tag{1}
\]
whole rungs, for an absolute, computable C. Thus the exponent can be any fixed number below one, with an appropriate coefficient. We do not prove linearity.

We use a packing of actual circuits, allowing one formal closing edge on P, **never on Q**. Bins on a large circuit can be revisited in one merging operation. The operation need not yield one circuit. It promotes every output circuit to a larger size. The remaining circuits at that size have few changes between circuits along **both** rails, giving disjoint smaller two-rail problems.

Suppress open rung interiors and unused sites on the rails for accounting. A segment spanning several consecutive contacts is always expanded back to the actual segment of the original rail. Let m be the maximum number of whole rungs on a path between the prescribed ends. In particular \(m\ge2\), by one detour. If the graph, with the one formal edge closing P, has a simple circuit through b rungs then \(b\le2m\). Indeed remove the formal edge if present. Otherwise take the two extreme contacts with P, including any intermediate visits made along P. Use the arc of the circuit between these contacts carrying more rungs, and extend by the two outside parts of P. These parts miss the circuit internally. We may work with P trimmed to its first and last rung contacts, extending at the end by the old tails if needed.

## 2. Starting at one large fixed size

Use the large fixed **rung count**
\[
                      h=2^{128}.
\]
There are absolute \(a,b_0>0\) such that either \(m\ge b_0 n\), or a family of vertex-disjoint simple circuits on these rails and rungs, each through at least h rungs, uses \(N\ge a n\) rungs altogether.

Here and below all proximity on a single rail means rank in that order. Put
\[
          p=(10^6 h)^{-2h},\qquad D=100h/p.
\]
These are a retention probability and an integer distance. Call a rung crowded if some other rung is within \(2D\) of it in both linear orders. Take a maximal family of witnessing pairs with mutually disjoint closed hulls on P and likewise on Q. Each pair gives a two-rung detour on P, simultaneously for the whole family. Every crowded rung is within \(4D\) on at least one rail of a chosen representative of some pair, by maximality. Hence their number is at most \((16D+2)m/2\).

For example take \(b_0=1/(1000 h D)\). In the remaining case the crowded count is at most \(n/(100h)\), and \(n>2/b_0\) by the two-rung path. Select each rung independently with probability p, then remove one selection if needed to leave the count even. On each rail pair the selected contacts consecutively starting at the first. The chosen sections plus the rungs form disjoint alternating circuits.

Remove circuits with fewer than h rungs. Those through a crowded rung have expected total small-circuit loss at most \(ph\cdot n/(100h)\). Those with a rail jump of more than D have total small-circuit loss at most \(2hn/D\) even without averaging, because all selected sections on either rail are disjoint.

On a remaining possible short circuit of \(s\ge2\) rungs, choose a starting rung and the first rail. Each of the next \(s-2\) rungs has at most \(2D\) choices since that step uses a specified rail. The last rung is within D of the preceding one on one rail and within D of the initial one on the other. There is at most one **uncrowded** possibility by the definition of crowding. The chance all s distinct required rungs were retained is at most \(p^s\), without requiring independence after the parity correction. The expected further loss is at most
\[
             \sum_{s=2}^{h-1} 2sn(2D)^{s-2}p^s
               \le 2 h^2 (200h)^h p^2 n < pn/8 .
\]
The initial expected count was at least \(pn-1\). The above losses leave at least \(pn/2\) in expectation. This gives the claimed start with \(a=p/2\).

## 3. Free links throughout the calculation

Maintain disjoint simple circuits, each using some of the rungs, and retain only those rungs in the active list. At each active contact one of the two rail directions is used. On the closed P, successive gaps in the **active** list are alternately used and free. On Q the first and last end portions are free, and between active sites the complementary pairing of the used sections is free. In particular if two consecutive active contacts on one rail lie on different circuits, the whole intervening gap is free. Indeed at every strictly intermediate site the rail degree in the family is zero or two. There is no use of an inactive rung. This works after arbitrary previous deletions and reassembly, even if the two old contacts of a deleted rung stay on traversed parts of the rails.

Use a free gap between different circuits as a link. Open links avoid the entire family and each other, and any one active physical contact supports at most one link. We may ignore unused terminal portions of Q. Caution is needed on P: keep its formal edge available as part of the circle. It can occur at most once in any disjoint family. Thus we have **all** changes of circuit label in the two linear contact orders as possible links. There may be one additional link across the wrap of P.


## 4. One promotion stage

At stage j, starting with \(j=0\), put
\[
          H=h(3/2)^j,\qquad \epsilon=1/[100(j+1)^2].
\]
All active circuits have at least H rungs. Call one small if it has fewer than \(3H/2\). We first describe an operation, which is available whenever sufficiently many links are incident to small circuits. Write N throughout for the initial retained count, an upper bound on the current count.

### Searching for an operation

On each current circuit of size k, cyclically number its rungs and group them into bins of
\(w=\lfloor\epsilon H\rfloor\) successive rungs, with a possible last shorter bin. Both tips of a rung are assigned to the same bin. Here \(w\ge\epsilon H/2\), and in particular \(\epsilon H\ge2\) throughout by the elementary bound used in §5. There are at most \(3N/(\epsilon H)\) bins. Form the multigraph on bins of the links between different circuits with at least one incident small circuit. If its edge count is more than
\[
                              2000 N/(\epsilon^2 H),          \tag{2}
\]
there is a multigraph cycle on **distinct bins**, allowing a pair of parallel edges, with the following separation. On a given old circuit any two used bins have circular rung-index distance greater than \(2H\) even for their closest indices. In particular no small circuit is used twice.

Indeed declare two different bins on the same circuit conflicting if two of their indices are within \(2H\) circularly. There are at most \(20/\epsilon\) conflicts per bin, by the length of the bin plus the two \(2H\) neighborhoods, counting a possible shorter bin and rounding at both ends. Select bins independently at probability \(\epsilon/100\), retaining a selected bin only if none of its conflicts was selected. Each has retention probability at least \(\epsilon/200\) by the union bound, and retentions on different circuits are independent. The expected remaining edge count exceeds \(2000N/(40000H)\) whereas the expected remaining vertex count is at most \(3N/(100H)\). Thus some outcome has a cycle, proving the claim.

### Installation and cost

For each used bin, the two links of the chosen cycle land at distinct contacts. Delete the subarc between those contacts **within the bin** along the old circuit, paying at most w rungs. Here the bin is read as the section from the first tip of its first rung through the last tip of its last rung in the circuit order. Restore both ends of the deleted arc and join by the two chosen links. The deleted open sections are disjoint, including on every revisited old circuit. The remaining sections and the links give disjoint simple circuits, since the old sections are disjoint paths, each link is private off its ends, and every end receives exactly one link. Only the old circuits touched by the operation are replaced.

Each remaining section of a once-visited circuit has at least \(H-w\) rungs. Each section between consecutive deletions on a multiply visited circuit has at least \(2H-1\) rungs, by the spacing of their bins. Every new circuit has at least **two** such sections, since a single link never joins two contacts of the same old circuit. Its size is at least \(2(H-w)>3H/2\). Thus the operation promotes every participating small circuit and creates no new small ones. The claim does not require all the sections of a multiply visited circuit to land on the same new circuit.

The number of visited bins in this operation is at most twice the number of participating small circuits. Indeed every link has a small end, and the small ends are on bins used with degree two, at most one per small circuit. Across all operations at stage j, there are at most \(N/H\) participating small circuits. The summed loss in removed rungs is therefore at most \(2\epsilon N\). Repeat using the freshly recomputed links until (2) is an upper bound on the number of relevant links. This stops because each operation strictly decreases the small count.

Finally set aside **all** remaining small circuits and remove them from the active family. Denote their total rung count by \(L_j\). Start the next stage with the other circuits, now all of size at least \(3H/2\). We will need the run counts at the moment just **before** setting the small ones aside.

## 5. Rectangles at one stage

The process ends after finitely many stages, since no circuit has more than \(2m\) rungs. The total promotion losses are at most \(2N\sum_{j\ge0}\epsilon_j<N/20\). Thus some stage has
\[
                        L_j\ge N/[4(j+1)^2].
\]
At this stage consider the two linear orders on the current active rungs. For each small circuit count its number of maximal runs in the P order plus its number of maximal runs in the Q order. Runs of other circuits can separate its runs. The sum of these counts over small circuits is at most
\[
               2N/H+2\cdot2000 N/(\epsilon^2 H)
                         \le 10^8 (j+1)^4 N/H.                \tag{3}
\]
Indeed each change of label involving a small circuit is a link of §3 and costs at most two run boundaries. Allow two extra starts per circuit. Discard small circuits with summed run count greater than \(10^{10}(j+1)^6\). By (3) and the size bound \(3H/2\), the discarded mass is at most \(0.015 N/(j+1)^2\), so at least \(N/[8(j+1)^2]\) remains.

In each remaining small circuit of size k, choose one P run and one Q run with at least
\[
                            k/[10^{20}(j+1)^{12}]
\]
of its rungs between them. This follows by partitioning its k rungs by the two runs to which they belong. The displayed bound is at least two at every stage. For example
\[
            (j+1)^{12}(2/3)^j\le
               12!\sum_{i\ge0}\binom{i+12}{12}(2/3)^i
                   =12!\,3^{13}<2^{51}.
\]
In particular the earlier bin size condition also holds.

The chosen rectangles consist of **disjoint P intervals and disjoint Q intervals**. In fact use the true hull of each chosen run along its linear rail. Distinct runs in that order give disjoint hulls, even if many contacts of earlier discarded rungs fall inside them. We may now forget the packing and use just these subproblems with their actual rungs. Write \(b_i\) for their rung counts. They satisfy
\[
       2\le b_i\le 2m,\qquad
       \sum_i b_i\ge\frac{N}{8\cdot10^{20}(j+1)^{14}}
                      \ge \frac{c n}{(\log_2(2n))^{14}},      \tag{4}
\]
with an absolute computable \(c>0\), since \(N\ge a n\) and \(h(3/2)^j\le n\). A path between the two P ends of each interval can be installed in place of that interval on P. Their Q portions are private from one another, and the remaining pieces of P are untouched. In particular the separate maxima in these subproblems add as a lower bound on m.

## 6. The recurrence

Put \(s=\log_2(2n)\), \(g=\log_2(n/m)\) in a given instance. In the immediate case of §2 we have \(g\le\log_2(1/b_0)\). Otherwise write \(m_i\) for the prescribed-end maximum on the i-th rectangle. By (4) and \(\sum_i m_i\le m\), some rectangle has
\[
             g\le \log_2(b_i/m_i)+C_1\log_2(2+s),\qquad
             \log_2(2b_i)\le s-g+1                           \tag{5}
\]
for an absolute computable \(C_1\).

Use induction on n with \(\Psi(s)=C\sqrt{s\log_2(2+s)}\), taking C large enough to cover the immediate bound and at least 2, with \(C^2/4>C_1\). If \(g>\Psi(s)\) then the rectangle in (5) is strictly smaller. By induction its first term is at most \(\Psi(s-g+1)\). But
\[
 \Psi(s)-\Psi(s-g+1)
 \ \ge\ \frac{C(g-1)\sqrt{\log_2(2+s)}}{2\sqrt{s}}
 \ >\ C_1\log_2(2+s).
\]
This contradicts (5). The two-rung case is immediate. Hence (1) follows.

The loss in (1) is still unbounded. The selection pays a polylogarithmic fraction in one simultaneous set of rectangles, then recurses on their true orders. It does not assume that a circuit of the packing can always be entered in multiple prescribed disjoint ways.


[The finite implementation checks](check_almost_linear_rungs.py) and [receipt](check_almost_linear_rungs.txt) include 500 genuine graph reassemblies with two through five separate visits to a larger circuit in one operation. The examples include outputs with more than one component. The checker recomputes actual circuit sizes, unused links and contact positions and tests the bin and rectangle arithmetic. It does not verify the asymptotic bound by enumeration.

[The cut-profile extension](rung_cut_profile.md) allows arbitrary private connectors in place of the free gaps. It gives a linear bound under a lower bound on cuts by a power of the logarithm of their smaller side.
