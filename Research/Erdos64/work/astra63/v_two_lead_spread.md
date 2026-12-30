# Spread with a two-lead price interval of signed cost one

30 December 2026 UTC. This sharpens [two-lead spread](two_lead_spread.md) from the raw test \([l,2l+3]\) to the raw interval \([l,2l+1]\). It is a diameter statement. The short-strand gcd test for the stronger interval is **not** used for the new arm type.

## 1. Claim

Keep the hypotheses and parameters of [two-lead spread](two_lead_spread.md). Count an otherwise charged arm only if its **whole** menu lacks every interval \([a,2a-1]\). Denote by t the maximum number of these charged sites that can be visited on one actual bare terminal path. Then, as before,
\[
                      b=O\bigl(1+(vJ)^3(12h+k+t)\bigr).
\]
Each charged arm still has both exterior leads and only unit joins. If each of its r ordinary blocks supplied an interval of excess at least one, their sum with \(r+1\) actual leads and joins would have excess at least minus one. Thus each charge certifies a physical raw block with **no** interval \([l,2l+1]\). The selected charges give disjoint such blocks.

In the rest of this note E means a two-lead arm which **has** a chosen \([a,2a-1]\) in its complete menu. Its lower end satisfies \(a\ge4\). Indeed any such price is at least three, and an interval starting at three would give both one and three between the two inner poles, hence a square. Keep D for a direct and W for a pole with zero or one lead. The one-lead redistribution and order comparisons are those of [the preceding argument](two_lead_spread.md). Arms used simultaneously have private interiors, with z the only common site. In the finite local comparisons we may take the bare graph to have at least ten sites since the statement allows an absolute additive error. This pays all bounded connectors, with at most three disjoint poles each used once.

## 2. The local reductions

For a path of length j between different marks the cycle test combines two arm prices and j. The following conditions are **necessary**, taking j to be an actual simple path length. For \(j=1,2\) they give
\[
\begin{array}{c|cc}
   &j=1&j=2\\ \hline
  E,D & a+1\text{ is a power}& a+2\text{ is a power}\\
  E,E & a+a'\text{ is a power}& a+a'+1\text{ is a power}.
\end{array}
\]
In fact the resulting interval starting at n ends at \(2n-3\) or \(2n-4\) respectively. Avoidance requires \(n-1\) to be a power. These powers are at least eight.

**Runs of bivalents.** In a consecutive triple of restored bivalents of types D,W,E, the middle must be W and the ends must be D,E in some order or both E. To verify this, with no E the [original rules](unbounded_group_strands.md#three-elementary-rules) already suffice. With only D and E, a triple of E is impossible by parity since adjacent sums are even but the end sum must be odd. Two E separated by D are also impossible, as both a values would be odd. In D,E,E order the E values must have opposite parity despite adjacency. A lone E cannot be both one and two steps from D, and two D cannot be two steps apart.

Two adjacent W are excluded. If the middle of the triple is D and the ends are E and W, use the star from the middle to z. Its three arms consist of the single edge and poles with connectors totaling three and at most two respectively. Split connector totals one, two and three as \((1,0),(1,1),(1,2)\), identifying at zero, as in [the star test](two_lead_spread.md#why-a-two-lead-arm-with-an-interval-needs-no-charge). There is at most one bivalent in the fresh comparison. If the middle is E and at least one end is W, the same comparison works. The E at the middle costs two connectors, the W at most two, and the other end uses either a direct length-two path or a pole with at most three connectors, giving at most one bivalent again. In each case the centers are full and any forced dyadic uses two branches realized together in the old star.

In each remaining order the middle W has lead one. If its lead were zero, the W pole and an adjacent E pole with three connectors in a ring would force a dyadic using those two branches. Here the three connectors are split into paths of lengths one and two so there is just one bivalent. The only possible triples are D,W,E in either order and E,W,E. In particular **four consecutive** such bivalents are impossible.

**Exact pieces.** In an exact nonbridge terminal piece the deepest parallel argument of [two-lead spread](two_lead_spread.md#why-a-two-lead-arm-with-an-interval-needs-no-charge) gives two equal paths with only bivalent interiors, now of length at most four. Lengths one, two and four are excluded by simplicity or the forbidden square and octagon. In the resulting six-cycle, E cannot have D or E at cyclic distance one or two. Indeed in each of the four cases in the table let P be the specified power. The opposite arc of length five or four gives a cycle interval containing \(2P\), by substituting the listed value. If one site is E, its mate on the strand and the near site of the other strand at their common end must therefore be W. This gives [the E-centered theta](weak_two_lead_strands.md#2-the-extra-local-test), which uses only the number of leads and no price interval. With no E, use the D/W rule. This excludes a fully restored exact nonpath.

**Three incident sites.** If three restored bivalents meet a common neighbor, there is an E among them with \(a\ge6\). Without E this is the D/W prohibition. An E and two W are excluded by the star test with one cost-three branch. If a D and an E occur the two-step condition already gives \(a\ge6\). With two E, \(a+a'+1\) is a power at least sixteen, proving the claim as well. We will charge this third situation at the level of a whole band, not exclude it locally.

## 3. Packets with an arbitrary middle lead

Use the decomposition and fair choice of [folded spread](folded_spread.md) with the changes of [two-lead spread](two_lead_spread.md#changes-to-the-proof). All calls to the exact-piece test are permitted by §2. In the bridge costs replace three by four, and in each pure step allow
\[
                1\le u_i,v_i\le4,\qquad b_{i+1}=b_i-u_i-v_i .
\]
All other stopping, fork and weight estimates are unchanged. A pure lead still contains no charged site internally.

On a chain at a fixed dyadic scale \(B\le b_i<2B\), with \(B\ge16\), any triple of consecutive pure steps, without the unit condition, gives increments
\[
                         0,\quad 2w_i,\quad 2(w_i-j_i),
          \qquad w_i=b_i-u_i,\quad j_i=u_{i+1}.
\]
This is the same double turn. For disjoint triples the \(w_i\) are distinct integers in \([B-4,2B)\). As before the packets need not all be in one uninterrupted run. With \(j_i=1\) the exact arithmetic of [folded spread §§4–5](folded_spread.md#4-packets-on-a-chain-at-one-scale) still applies. The corrected lower bound \((k_*-2r)(B-4)\ge k_*B/2\) holds with room. Thus disjoint triples with middle lead one number \(O(vJ B^{2/3})\).

We also need a progression without this unit assumption. Keep
\[
            A_*=4096v,\qquad k_*=\lceil 256 A_*B^{2/3}\rceil,
                               \qquad r=\lfloor k_*/A_*\rfloor .
\]
Given \(40k_*\) disjoint triples, keep at least \(4k_*\) with common j and common residue of w modulo j, since \(1+2+3+4=10\). Sort their w values and group j at a time. On each group take all zeros, all the higher increments or all the higher ones with exactly one lowered. Dividing by \(2j\) these choices give
\[
                       0,\quad w',\quad w'-1
\]
for \(w'\) the mean of its j values. The means are distinct integers in \([B-4,2B)\). Use \(k_*\) such groups, the unit reserve of r groups, and r more groups paired in numerical bins exactly as in the original proof. This gives a progression of step \(2j\le8\) in real increments, with lower endpoint at most \(6jBr\) and upper endpoint at least \(jk_*B\).

## 4. Counting the previously uncontrolled adjacent bad steps

Here a bad step is a pure step with initial lead longer than one. At a node reached from a bad step in the same band, suppose both outgoing choices are bad. By §2 one of the incoming and two outgoing bivalent neighbors has type E with \(a\ge6\). This tested vertex is the middle pole of two consecutive steps on the selected descent. Count the event as an interior triple if the next step after them is also pure in that band. Other such events cost at most one per run.

Take a family of these interior triples with step sets disjoint, retaining at least a third of their count by greedy selection. For each one choose the indicated E. In the fixed straight left coordinates of the chain it is either on the left path one site before or after the middle pole, or is the first site of the unused initial lead at that pole. In the latter case record the middle pole as its position and the cost-one approach to E. In the former record its actual position and zero approach cost. Write \(x_i\) for these positions in order, \(e_i\) for the approach lengths, and \(a_i\) for the interval lower ends. The \(x_i\) are strictly increasing, because each chosen pole has bad leads of at least two on both sides in the chain and the triples have no common step. Their total span is at most \(B+2\). The simple connection between the two E sites following the straight left path has price
\[
                            d_{ij}=x_j-x_i+e_i+e_j .
\]
The two approaches avoid all intervening packets, since they were taken only at the selected end triples. The intermediate packets alter this passage in the same way as in §3. One does not use the two double turns at an end triple to realize its approach.

Suppose first \(a_i,a_j\le100B\). If there are \(40k_*\) interior triples strictly between them, apply §3 to those triples, allowing their unused E choices to be discarded. The two arms together give an interval of width at least ten, since each lower end is at least six. This fills the step of the progression. The resulting cycle interval has lower endpoint at most
\[
                            202B+6jBr
\]
and upper endpoint at least \(jk_*B\), more than twice that lower endpoint. This is forbidden. In particular at most \(40k_*+2\) such small E occurrences can be present.

For \(a_i>100B\), take the same four-position argument as [signed arm access](signed_arm_access.md#four-positions-in-a-window), including the possible unit approach at each endpoint. For any such two positions the lower price \(l_{ij}=a_i+a_j+d_{ij}\) and upper price \(2a_i+2a_j-2+d_{ij}\) avoid all dyadics between. Hence for the preceding power \(P_{ij}\) and \(r_{ij}=l_{ij}-P_{ij}\),
\[
                 P_{ij}> 90B,\qquad
                  1\le r_{ij}< 1+d_{ij}/2 .
\]
Partition the positions into bins of \(\lceil\sqrt B\rceil\) successive coordinates. If two bins at index distance at least eight both contain two large E positions, take four of these in order, two per bin. Write their successive gaps as \(a,g,b\). Then
\[
              P_{13}+P_{24}-P_{12}-P_{34}
                          = 2g-r_{13}-r_{24}+r_{12}+r_{34}.
\]
The approach terms cancel. Here \(r_{13}+r_{24}<4+g+(a+b)/2\), and \(g\ge7\lceil\sqrt B\rceil\), so the difference is positive. It is at most \(2(B+2)+4+(a+b)/2<90B\), impossible since the smallest power divides it. There are \(O(\sqrt B)\) large E occurrences, counting one per bin and all positions of the at most eight bins having multiplicity above one.

Consequently along **each** realized scale chain, apart from the end of each run, there are \(O(v B^{2/3})\) occasions where a bad predecessor has two bad continuations.

## 5. Summation

Above \(B_0\), use the notation of [the fair estimate](folded_spread.md#6-paying-the-whole-decomposition). Write N′ for the total number of pure steps, Z for those with unit initial lead and R for the number of pure runs broken also at band boundaries. Put F′ equal to the count of occasions of §4, including those at run ends. A bad predecessor has probability at most one half of another bad step unless both continuations are bad. Hence
\[
                    \mathbf E N'\le
                    3\mathbf E Z+2\mathbf E R+2\mathbf E F' .
\]
To see this, for the bad count \(N'-Z\), count at most R first steps of runs, at most Z steps following good ones, and at most half the expected bad count plus the exceptional count when following bad ones. This comparison never conditions on staying pure for a further step.

The same count of incomparable tops gives at most \(b/B\) chains at each B. Thus §§3–4 and the allowance of at most two ends per run give
\[
              Z+F'\le O(R+vJ b/B_0^{1/3}) .
\]
As before \(\mathbf E R=O(12h+k+t+b/B_0)\). Each pure step costs at most eight. Insert these estimates into the [two-lead accounting](two_lead_spread.md#changes-to-the-proof), with eight replacing six. Taking \(B_0\) a sufficiently large absolute multiple of \((vJ)^3\) rounded up to a power of two proves the result.

The packet argument here repairs the **width** proof despite a possible short exceptional pattern. It does not replace the congruence argument of [weak two-lead strands](weak_two_lead_strands.md). For example the D,W,E order on three consecutive sites was not excluded. The mere interval and local-star tests above permit the D,E prices at distances two and three to miss by taking \(a=D'-2\) with \(D'\ge8\) a power. A four-edge strand of this type parallel to a single edge would have through difference three. No realization of a physical obstruction is claimed.

[Finite controls](check_v_two_lead.py) and [receipt](check_v_two_lead.txt) test the elementary parity restrictions, opposite arcs, four-step double turns, residue batches, four-position inequalities and fair-choice count. They do not certify the structural comparison or global bound.
