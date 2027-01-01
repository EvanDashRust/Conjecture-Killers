# Pass 754 — close the three-and-one four-period pattern by a direct ancestor shift

1 January 2027 UTC. **OPEN.** We now cover the last top child pattern of period four, A,A,A,B, by a single-exponential elementary sphere-path bound. The key extra observation, independently supplied in a parallel research handoff and verified below, is that the apparent alternating period-eight escape is itself incompatible with the original ancestor shifts. We therefore do not need the complete-gap palette machinery of Pass 753 for this particular case.

The result combines with [Passes 751](Pass-751.md) and [752](Pass-752.md): every nonconstant top child coloring of period at most four arising from the periodic ancestor theorem now has a bound exp(O(r)), with explicit elementary recurrences and no graph-order or degree hypothesis. Larger periods remain open to this improved bound; the unrestricted radius floor remains six.

## 1. Physical setup and records

Use the actual path and consistent inward tree arms of Pass 751. Suppose the top coloring repeats A,A,A,B and the two actual common ancestors a,b are incomparable, of positive heights h_A,h_B≤r. Ignore the residue-one A-track in this proof. Write the actual sites of interest at indices 4i,4i+2,4i+3, and their lower ancestor names as \(A_i,C_i,B_i\) respectively. A and C refer to the same common ancestor a. Put \(H=h_A+h_B\).

Choose a dyadic D strictly large enough for the following positive shifts; for definiteness choose the first D≥2H+12. In a two-record crossing, if both corresponding lower names differ and the disjoint horizontal segments have prices d,e with d+e+2H=D, the actual tree joins have lengths 2h_A,2h_B and produce a forbidden D-cycle. Thus any such disjoint short/long records must agree in one coordinate, exactly as in Pass 751 §1.

The price-one short records (ordered A-name,B-name) are
$$
                  F_i=(C_i,B_i),\qquad G_i=(A_{i+1},B_i).
$$
They share their B coordinate at each slot. The other short family, of price three, is
$$
                  R_i=(A_i,B_i),\qquad S_i=(C_{i+1},B_i).
$$
The complementary long records depend on H's parity:
$$
\begin{array}{c|c|c}
 &\text{price }D-2H-1 &\text{price }D-2H-3\\ \hline
 H\text{ odd},\ D-2H=4k+2 &
 (C_i,B_{i+k}),\ (A_{i+k+1},B_i)&
 (A_i,B_{i+k-1}),\ (C_{i+k},B_i)\\
 H\text{ even},\ D-2H=4m &
 (A_i,B_{i+m-1}),\ (C_{i+m},B_i)&
 (C_i,B_{i+m-1}),\ (A_{i+m},B_i).
\end{array}
$$
Every displayed price is the actual difference of the two physical spine indices, in either direction. The positive integer shift k or m is at most \(2r+8\).

## 2. First anchors force one binary state per slot

Fix L≥2, the target number of full slots after descent. Work in an interval of T sufficiently many slots, specifically \(T\ge 16(L+k+r+16)\) in the odd case, and the same with m in the even case. We show either a forbidden dyadic or L consecutive full slots where one whole branch (both A-even tracks together, or the B-track) has a fixed lower ancestor.

Use the elementary pair-family facts of Pass 751: absent two opposite pairs, one coordinate is constant; given opposite pairs, every compatible disjoint comparison pair lies in their two crossed possibilities. 
Take a first block of \(J=2L+4\) consecutive starts for both F_i,G_i. If no opposite pair occurs, one coordinate is constant; the A-index ranges are offset by one, so they overlap in at least L slots, and the B ranges coincide. This gives whole-branch descent (we always mean the two selected even A residues, not unused residue one).

Otherwise fix two opposite values, call them diagonal. Use both complementary long record types in a disjoint middle block of \(W=2L+8r+M+16\) consecutive starts, where M=k or m. Their pair values must be crossed. If just one value occurs, the relevant index ranges overlap in at least W−M−1≥L slots; descend a branch. Otherwise fix both crossed values, and move to a right interval beyond all middle record ends. Every short F_i,G_i there must be diagonal. Since at each slot their B coordinate is the very same physical name, they have the same binary state s_i. In particular throughout that right interval
$$
             C_i=A_{i+1}=a_{s_i},\qquad B_i=b_{s_i},
$$
where the two lower names in each coordinate are distinct actual children. 

Take the first J right starts of F_i,G_i as anchors. Constant value gives full descent. If both diagonal values occur, every later long complement of price-one is crossed. Hence in a later sufficiently long work interval we have anti-shift
$$
                s_{i+k}\ne s_i\ (H\text{ odd}),\qquad
                s_{i+m}\ne s_i\ (H\text{ even}),              \tag{1}
$$
including all indices required after shifting the start one slot left.

## 3. Second anchors: descent or an alternating period-eight split

Take a separated J-start anchor of both price-three short types R_i,S_i. Their pair values in the binary coordinates are \((s_{i-1},s_i)\) and \((s_{i+1},s_i)\); all indices are inside the right interval. If this family has no opposite pairs, whole-branch descent again follows by constant coordinates and the one-slot overlap. If it has both diagonals and at least one crossed value, the complementary long-price-three records later are first forced into the crossed set by the diagonals, then the additional crossed anchor rules out one of those crossed values. They are constant across both types, yielding whole-branch descent on overlapping slot ranges of length at least L. If the anchor family consists of the diagonals only, each displayed state equality itself forces a constant consecutive state string and hence descent.

The last case is that both crossed values occur (if a diagonal is also present that only strengthens the condition). Every later disjoint price-three complement must be diagonal. For H odd, its values have state indices \((s_{i-1},s_{i+k-1})\) and \((s_{i+k},s_i)\), which are both crossed by (1), an immediate contradiction. For H even, both types have state pair \((s_i,s_{i+m-1})\), up to order. Their being diagonal forces \(s_{i+m-1}=s_i\). Combining with (1) yields
$$
                           s_{i+m-1}\ne s_{i+m}               \tag{2}
$$
on a long interval of consecutive slots. This is the alternating state escape.

For clarity about room: take the left starts 0 through J−1; middle W starts begin at J+1, and the right starts begin at \(R_0=J+W+M+2\). The two right anchors of J starts are separated by one extra slot, and the work interval of W starts begins another extra slot after the second. The longest complement displaces endpoints by at most M+1 slots. A bound \(16(L+M+r+16)\) exceeds the total slots used, including all those margins and allowing the comparisons at i−1 and i+m. Thus the work relations and the alternating interval overlap on far more than 2L+M+2 slots, as well as exceeding 4r+8. Every comparison between an anchor and a later block uses genuinely disjoint spine intervals.

## 4. The alternating escape contradicts the original ancestor shift

Here is the direct closure of (2), which improves on using the more general period-doubling machinery of [Pass 753](Pass-753.md).

Choose an origin slot in the alternating region away from its ends and rename the state at that slot zero. On eight consecutive physical residues, the actual lower A-names have the pattern
$$
                     \begin{array}{c|cccc}
                       \text{residue}&0&2&4&6\\ \hline
                       \text{lower name}&a_1&a_0&a_0&a_1
                     \end{array}
$$
because A_i has state s_{i-1} and C_i has state s_i. The B lower names in residues 3 and 7 are distinct b_0,b_1. These patterns repeat on the whole alternating interval. This is a statement about exact lower ancestor identities in the original tree.

Choose a dyadic D_A≥8 strictly greater than 2h_A, as small as possible. Its shift \(D_A-2h_A\) is positive, even and O(r). Both endpoints of any such shift between A sites have the actual shared ancestor a. The ancestor-shift test of Pass 692 says they must have the same immediate lower ancestor, otherwise the two arms and the spine interval create a true cycle of length D_A. But in the displayed eight-period A pattern every nonzero even shift modulo eight changes at least one lower A name. Since the alternating interval is longer than this shift plus a whole period, it follows that \(2h_A\equiv0\pmod 8\), i.e. \(4\mid h_A\).

In this case H is even, so h_B is even. Similarly take a dyadic D_B≥8 strictly greater than 2h_B. The shift \(D_B-2h_B\) is divisible by four. If h_B≡2 mod4, it is 4 mod8 and changes the B lower name (between residue 3 and residue 7). The same actual ancestor test forbids this. Therefore \(4\mid h_B\) as well.

Now H≡0 mod4, and \(m=(D-2H)/4\) is even (D≥8). On the alternating-state interval choose an index i such that both i,i+m lie within it and the original work anti-shift (1) applies. Such choices exist by the explicit margins in §3 (for example the first shifted index i of the alternating work interval, which is still within the work range, followed m steps). Alternation over an even shift gives \(s_{i+m}=s_i\), contradicting (1).

This eliminates even the proposed period-eight split. All of this section is a direct simple-cycle test; the higher-period palette theorem is not required for the three-and-one case. The key arithmetic closure was supplied in a parallel research handoff and checked against the actual ancestor and overlap conditions here.

## 5. Exponential cap for every four-period top coloring

Since the only outcomes are whole-branch descent or a dyadic contradiction, iterate the lemma from §§1–4. The two incomparable overall ancestors remain so after descent, and the sum H decreases by at least one. If either common node ever reaches height zero, more than one track site cannot share it. The unused residue-one A-site is always still on the physical spine; it is simply never a tree join endpoint.

For a uniform recurrence, choose \(F_0=2\) and \(F_H=16(F_{H-1}+3r+24)\). This dominates the explicit slot budget, since k or m≤2r+8. If there were F_H slots the descent with L=F_{H-1} would contradict induction. H≤2r. In particular the initial three-and-one four-period string has path order bounded by \(4F_{2r}+8=\exp(O(r))\), with the displayed computable recurrence. Combined with Passes 751–752, this covers **all** period-four strings (nonconstant strings with ≥3 colors, alternating two-color, two-and-two adjacent, three-and-one) and all nonconstant period-two strings.

By the ancestor-shift theorem of Pass 692, every sphere path whose lowest common ancestor height h satisfies \(v_2(h)\le1\) has one of these initial periodic patterns when its length exceeds the linear shift threshold. Therefore it enjoys the elementary exp(O(r)) bound without any degree or order assumption. The remaining larger-period top cases are not claimed closed.

[Controls](check_pass_754.js) and [receipt](check_pass_754.txt): 500 synthetic track cases (219 even,281 odd),281 immediate crossings,200 descents,19 constructed split cases all rejected by ancestor shifts. These test finite track arithmetic, not the full unrestricted graph problem.

The global conjecture, radius-six residual and absolute ceiling remain open; no new numerical radius floor is claimed. The general sphere path estimate for larger-period top colorings is still Mabel's exp(O(r³)) unless the complete-gap palette condition of Pass 753 applies.