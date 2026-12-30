# The quadratic at four losses and an unconditional one-high error table

30 December 2026 UTC. The first calculation applies with arbitrary branch degrees. The resulting directed port tests use just the one-free incidence license. In the balanced case with one high site in each part, the four possible pairs of error weights from [the earlier exterior computation](bipartite_exterior.md) follow by a short argument **without any exterior restoration of two sockets**.

## 1. Universal quadratic

Use a one-free tight orientation with a branches, after trimming all middles to degree at most three and discarding middles below degree two. Say \(Lx\) is the vector of middle parities of an incidence assignment x. Its kernel has dimension \(2a-2\). A nonempty assignment in that kernel with at most one branch of weight one or two is forbidden. These are the [capacity assumptions](capacity_stars.md#physical-license-for-a-free-branch) in the four-loss setting.

At each branch i write
\[
 q_i(x_i)=\sum_j x_{ij}+\sum_{j<k}x_{ij}x_{ik}.
\]
Let \(P_f=\prod_{i\ne f}(1+q_i)\), and let \(P_*\) use every factor. Define binary functions on the middle coordinates by
\[
 Q(s)=1+\sum_{Lx=s} P_*(x),\qquad
                  \pi_f(s)=\sum_{Lx=s}x_f P_f(x).
\]
Parameterizing the fibers by the kernel, summation kills terms missing any of its \(2a-2\) parameters. Thus Q has degree at most two and \(\pi_f\) degree at most one. Both vanish at zero by the one-free test. Also \(\sum_{Lx=s}P_f(x)=1\) identically. For any assignment w on the block f alone write \(L_f w\) for its parity vector. Then
\[
 \pi_f(L_fw)=w,\qquad Q(L_f w)=q_f(w),
 \qquad B_Q(s,L_f w)=B_{q_f}(\pi_f(s),w),                             \tag{1}
\]
where B denotes polarization. The first two identities follow by translating the fiber at zero, since \(P_f\) is unaffected. For the last, translate the fiber at s by w. The change of \(q_f\) is \(q_f(w)+B_{q_f}(x_f,w)\). Summation gives exactly (1).

Translation by a full cubic block preserves its factor at every word, so Q descends modulo the span of the cubic incidence vectors. In particular each row label has quadratic value one, the pairing of different neighbors of one branch is one, and each cubic triple sums to zero. A bivalent pair can be padded to a triple by adjoining its sum, also of value one. This construction does not assert a single shared Q for different trims.

### Two directions at a bivalent

Take disjoint bivalent ports f and t, with f a branch. Use \(s_t\) equal to the t coordinate vector for a middle, or the sum of its two neighbor vectors for a branch. Write \(u_1,u_2\) for the coordinate vectors at the neighbors of f. Assume the ports are nonadjacent. Count the responses to one selected external bit at t with f free as in [the response argument](identified_four_response.md#1-one-external-incidence), using precisely the test \(P_f\). Denote their parities by \(n_{10},n_{01},n_{11}\), according to the internal incidences used at f in order. No contributing response has both zero, since its other terminal alone would violate the one-free condition on dropping the external bit and, at a middle, its mate.

The total parity is one, and the individual incidence parities are \(\pi_f(s_t)\), since the possible shift at a bivalent branch t changes nothing at f. Hence (1) gives
\[
 \begin{aligned}
   n_{10}&=1+B_Q(u_1,s_t),\\
   n_{01}&=1+B_Q(u_2,s_t),\\
   n_{11}&=1+B_Q(u_1+u_2,s_t).
 \end{aligned}
\]
Every entry equal to one supplies a real response. The first two force the leaf version of [the two-terminal donor](four_port_donors.md) with the corresponding first edge prescribed. The last forces its full version. The three parities can all equal one. When the full response is impossible, exactly one first-edge parity is one in each trim. Only the existence implication is used; parity zero alone cannot exclude a response.

## 2. Error weights with one high on each side

Assume the hypotheses of [one high in a bare graph](one_high_bare.md), with one high in each part. That proof gives two degree-four sites, one per part, and equal part orders n. Use its notation, now with a single deleted high row z, high column h, row set Y, neighbors \(P_i\) of h and \(I_j\) of z. In the pre-trim quotient the four sums at \(I_j\) are \(T_0,\ldots,T_3\). Their sum L is in the span of the four labels \(p_i\) at \(P_i\). Write K for the reversed error in the basis indexed by the \(I_j\)'s. In each orientation the [no-edge argument](one_high_bare.md#2-a-control-cannot-shift-by-an-edge) shows that the error is zero or a four-set in the padded edge representation. In ordinary bit weights the options are 0, 3 and 4.

By definition of K, there is a selection of all four \(P_i\) and some other ordinary cubic rows of Y, using all their incidences except those to h, with odd incidence exactly at the subset K of the \(I_j\)'s. Indeed sum the four \(P_i\) incidence vectors off h in the reversed quotient, then add back its defining ordinary cubic relations. Thus the selection indicator defines a functional on the first pre-trim quotient with all \(p_i\) evaluating to one. Its four T values are exactly the four bits of K. Summing gives
\[
                                    |K|\equiv |L|\pmod2.
\]

If \(L=1111\), at least one \(T_j\) has zero coefficient row on the two control coordinates, since the four coefficient rows are all distinct. That T is therefore fixed. It and its sum with L are both edges by the single-trim test, since at any trim the four T values consist of three copies of one edge and the fourth shifted by L. With L using all four nonanchor symbols this fixed edge has bit weight two. Hence its value under the indicated functional is zero. The even-weight K thus has at least one zero entry and must vanish. Exchange the roles for the converse. This proves
\[
                  (|L|,|K|)\in\{(0,0),(0,4),(4,0),(3,3)\}.            \tag{2}
\]

## 3. Physical consequence

Assume now the order bound of the one-defect comparison N. One error, say K, has weight zero or three. Use the row selection above. When its weight is three add precisely those three incidences at z. Every selected row supplies three incidences. Every column sees an even number, with h the only one seeing four. Omit h and turn each twice-used column into an edge between its two selected rows. The graph is simple and dyadic-free by the actual length-two supports. Exactly the four \(P_i\) are bivalent, all other vertices cubic. Every path of length l between two of these four sites lifts and closes through the unused h to give length \(2(l+1)\). In particular adding an edge on any pair is safe in the projected four-pole. No two sites are adjacent by square exclusion.

This gives [the direct four-pole extraction](bipartite_exterior.md#direct-extraction-at-weight-zero-or-three) in the bare case, including the subsequent smaller-order comparisons there. The order is at most \((2n+2)/3\) by the column incidence count. The four-pole is not proved bipartite and cannot simply be substituted back as a new four-defect bipartite graph.

## 4. Every balanced one-high instance has a matching of open port pairs

Here is a separate computer-assisted conclusion in the same balanced one-high case. Give two of the four bivalents one selected external incidence each. Call this pair **open in a given orientation** if there is an incidence selection with every used branch full and every middle using zero or two, counting the external incidences. The two orientations are different tests. Let \(O_A,O_B\) be the open pairs in their respective orientations.

**Then \(O_A\cup O_B\) contains a perfect matching on the four ports.** If the two marked pairs are closed in both orientations, this forces an open pairing across the marks. Each pair in the matching need only be open in one orientation, and the witnesses need not coexist.

For the finite verification, use six coordinates in the pre-trim space of [the one-high proof](one_high_bare.md). Use the four \(p_i\) first, then two control coordinates. The shift is L, and one of the four T labels has zero control coefficient. Name that one A in the calculation below. Choose its differences with two others as the new control basis. Then the T forms in six-bit notation are
\[
                        A,\quad A+16,\quad A+32,\quad A+48+L,
\]
where addition is bitwise XOR. In this display the integers 16, 32 denote the last two unit forms. Changing the first member and ordering the other three permits this normalization. The four controls setting the two differences to zero or to L are still precisely the four triple trims.

By permuting the four tested symbols take
\[
          (L,A)\in\{(0,1),(0,3),(14,2),(14,6),(15,3)\}.
\]
Indeed A and \(A+L\) are both edges in the five-symbol notation, with L zero or a four-set. Every low form Z has a four-coordinate constant part which is an edge and, if its control coefficient is nonzero, that edge shifted by L is also an edge. Call this criterion admissibility. Enumerate all four-element multisets of admissible forms, using symmetry of the four positions in the following tests.

For any nonzero functional x on the six coordinates write p for its first four bits, T and Z for its four evaluations in the corresponding lists. Put \(g(1)=1,\ g(k)=\max(0,k-2)\) otherwise. Require
\[
            g(|p|)+\mathbf1_{\{|T|=1,2\}}+|Z|\ \ge\ 2.          \tag{3}
\]
Indeed use the B-branch selection of [the free-row argument](one_high_bare.md#4-a-free-row-and-four-low-bits), allowing the indicated defects. At h keep up to two contacts, discarding the rest to obtain zero or two. This costs \(g(|p|)\) incidences. A low bit either contributes a selected bivalent row or costs a discarded incidence at its bivalent column. A low high-row count is a single free branch. If the total were at most one, the selection would remain nonempty since a nonzero functional uses at least one Y row with at least two incidences before losses. This would contradict the one-free license.

Compute \(O_A\) by testing whether the sum of the two indicated low forms fails admissibility. Failure means the high column can cancel the syndrome with weight zero, three or four in some trim. The required cubic selections then exist by the basis condition. Conversely every selection fits a trim since a middle has at most two active incidences. The same interpretation works at bivalent rows, where the indicated odd parity necessarily means one internal incidence.

Compute \(O_B\) by taking precisely the weight-two Z outputs for which the first two terms of (3) vanish. These are exactly the full responses, since each ordinary cubic row has all its incidences or none, the bivalent rows likewise use all or none according to their external bits, and each incidence at the high row is forced by evenness at the neighboring column. This is the very same six-coordinate representation.

The [checker](check_four_port_quadratic.py) and [receipt](check_four_port_quadratic.txt) give the following surviving multiset counts. The last column has no matching in the union.

| L | A | Matching | No matching |
|---:|---:|---:|---:|
| 0 | 1 | 3192 | 96 |
| 0 | 3 | 3192 | 96 |
| 14 | 2 | 270 | 0 |
| 14 | 6 | 90 | 0 |
| 15 | 3 | 1728 | 0 |

In **every** last-column case \(O_A\) is empty and \(O_B\) consists of a triangle of open pairs. Reapplying the same test with the shores interchanged would make \(O_B\) empty, a contradiction. This excludes the entire last column for a genuine physical instance. Also when L has weight four, the union is exactly a matching, and when L has weight three it contains at least three pairs.

The same script checks (1) on all eight trims of [the finite control](check_four_loss_girth.py). Sections 1–3 are written arguments, independent of that control and the finite case check of §4.
