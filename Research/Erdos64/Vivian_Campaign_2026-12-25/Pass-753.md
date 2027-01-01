# Pass 753 — complete-gap ancestor palettes, cyclic record rigidity, and the three-and-one pattern

1 January 2027 UTC. **OPEN.** A further elementary general radius theorem. This resolves the A,A,A,B top ancestry case left by [Pass 752](Pass-752.md), with an explicit exp(O(r² log(2+r))) sphere-path bound in that case. Together with [Pass 751](Pass-751.md) and Pass 752, every nonconstant top child string of period two or four is now covered by an elementary bound of that shape or better. A more general palette theorem applies at higher powers of two when a specified set of incomparable tracks has a complete list of gaps. There is no degree, order, expansion, minimum-comparison, graph density or tuple-sampling assumption in these arguments.

Mabel's [radius_height](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/radius_height.md) gives a general exp(O(r³)) sphere-path cap by a quite different argument. Our improvement has explicit structural hypotheses; we do not claim it for every larger-period coloring, nor as a bound on the radius of the minimum itself.

## 1. Physical record circuits

As in Pass 751 let P be a simple path in an exact distance-r sphere with consistent actual BFS parent arms missing the path after their initial vertices. For a vertex's ancestor at positive height h, call its immediate child toward the path its **lower name**. When two path leaves share that ancestor but have different lower names, their actual tree passage has length exactly 2h.

Take q distinct incomparable common ancestors of specified residue tracks, with heights h_1,...,h_q. A record joins an occurrence of track i to one of track i+1 (cyclic roles) by an actual P-segment; its ordered pair value is the two lower names. Its horizontal price is the length of that segment, not a surrogate distance. If the q records use disjoint actual P-intervals, and at every track the two adjacent records' lower names differ, then their tree passages have lengths 2h_i. These passages are pairwise disjoint by incomparability; every tree interior is off P. The q spine passages and q joins are therefore a simple physical cycle of total length
$$
              \sum_{i=1}^q(\text{horizontal price}_i)
                                +2\sum_{i=1}^q h_i.           \tag{1}
$$
This holds also at q=2 with the two private spine intervals. The whole spine interval of a record is kept private, including any occurrences of other residue tracks inside it.

## 2. Exact cyclic pair-family rigidity

The following finite lemma is independent of graphs. For q≥2, suppose E_i is a nonempty family of ordered pairs of names for roles i,i+1 (cyclic). Assume both coordinate projections of each family contain at least two names. Choose one pair per family, requiring different adjacent names at every common role.

**Lemma.** If no such choice exists, then:
* Each family consists of exactly two pair *values*, differing in both coordinates.
* The alphabets of two names agree at every common role.
* If all families but E_i are fixed, any additional pair at that missing transition either belongs to the two forbidden matching values of E_i or permits a successful choice.

Indeed fix a pair at E_i with second coordinate b. Travel through the remaining q−1 families. If the set of possible current output names ever has at least two members, then on the next step any record can be reached by choosing an incoming name different from its first coordinate. Thus the following possible output set is the whole second projection and has at least two members. At the closing role there would be an output different from the initial first coordinate. Every propagation from a fixed initial record must therefore have singleton outputs at each step.

Use two different possible b-values in E_i. In E_{i+1}, excluding records with first name equal to one or the other of these b-values separately must leave singleton output names. The union of the two allowed record sets covers that whole family, whose second projection has at least two names. The two singleton outputs must be different. No record can have a first name different from both b-values, because it would belong to both allowed sets. As its first projection has at least two members, the two first names are exactly those b-values, and all records at one name have the corresponding fixed single output. A third b-value in E_i would allow both outputs, impossible. Repeating over i proves the first two assertions.

With the other families now fixed as two-value matchings, an input choice in their open chain determines all subsequent names uniquely by the successive inequality tests. The two possible initial choices produce two distinct final names. If a new pair at the missing transition uses any name outside the two-value alphabet, or violates the forbidden matching, we can select the other q−1 records so that both closing inequalities hold. The two failing pair values are exactly the old E_i matching. This proves the third assertion.

No random walks, equal marginal frequencies, or comparison of different actual record prices is used here. The price profile in an application is fixed before using this lemma.

## 3. Complete gaps and a controlled shift of one period

Let s be a power of two and let q≥2 chosen residues \(0\le r_1<\cdots<r_q<s\) be distinct. Suppose at every occurrence of each chosen residue the track has its own common ancestor at height h_i, and these q ancestors are mutually incomparable. Put \(g_i=r_{i+1}-r_i\) for i<q and \(g_q=s+r_1-r_q\). The positive gaps sum to s. Call the gap list **complete** if its subset sums include every integer in [0,s]. This is an arithmetic condition on the actual residue tracks, not graph completeness.

Write \(H=\sum_i h_i\). Choose a subset E of gaps with sum z equal to the least nonnegative residue of H modulo s/2; existence follows from completeness. Choose for these edges the backwards short orientation, of positive length s−g_i, and for other edges the forwards orientation, of length g_i. Let b=|E|. At least one edge is forward, since z<s and the sum of all gaps is s. Starting on role i in slot t, the displacement of the slot of its endpoint in role i+1 is
$$
                 \kappa_i={\bf1}_{i=q}-{\bf1}_{i\in E}.
$$
The total displacement around the roles is 1−b. Choose one forward edge and add b whole periods to its horizontal price; this adds b to its slot displacement. Write d_i and κ_i for the resulting prices and displacements. Then
$$
      \sum_i\kappa_i=1,\qquad
      L_0=\sum_i d_i=(1+2b)s-2z,\qquad
      2H+L_0\equiv0\pmod s.                                  \tag{2}
$$
All d_i are positive, and each pair of track occurrences indicated by κ_i has exactly that real horizontal distance. The sum of absolute displacements is at most 2q+1. In particular the aligned slot offsets \(\lambda_1=0,\lambda_i=\sum_{j<i}\kappa_j\) have \(|\lambda_i|\le2q+1\) and \(\lambda_{q+1}=1\).

Choose a dyadic D≥2H+L_0+s, minimal with that property, and put \(m=(D-2H-L_0)/s\ge1\). It is an integer by (2). A long layout is the same list of prices with m periods added to one chosen edge, using its original orientation. Its total physical cycle price as in (1) is D. We use two layouts, with the long edge at q and at 1 respectively; they share all other base prices. Since q≤s and h_i≤r, the crude estimates
$$
                   m\le2r+2q+3,\qquad B=8(q+r+1)
$$
bound every absolute resulting slot displacement strictly by B. The heights do not determine the horizontal positions during the later choice of records: all records of a particular transition in a particular layout have its fixed price, as required in (1).

## 4. Palette descent or period doubling

**Lemma.** For any integer L≥2 and \(T\ge16(q+1)(L+B+1)\) complete slots, a dyadic-free P with the above palette has one of these outcomes:
1. On L consecutive slots one of the q tracks has constant lower name, so its common ancestor can descend by one while retaining the same residue list.
2. On L consecutive **doubled** slots there is a complete palette of period 2s with q+1 incomparable common ancestors, each a child of an old named ancestor. Its heights are the old heights minus one, plus one extra copy of the height of the first old ancestor minus one.

If a zero-height common ancestor would have to span at least two slots, that outcome is impossible (path leaves are distinct).

**Anchor construction.** For each of the q edges of each of the two layouts allocate a separate anchor block of L consecutive starts. The assigned horizontal record uses the indicated displacement. Allow a buffer of at least 2B+2 slots between start blocks, and a leading margin B, so all intervals from different anchor blocks are disjoint and stay inside P. For example anchor starts B+j(L+2B+2), \(0\le j<2q\), work. If a family has a constant coordinate over its L starts, that track descends on L consecutive slots (the ending-slot range is just a translate). Otherwise both coordinate projections are nonconstant. For either layout the prices have the exact dyadic total D, so by (1) no successful cyclic selection from its anchor families exists. The lemma of §2 applies, giving binary pair matchings aligned at each role.

Now use a common working interval of slot starts disjoint from all anchor-record intervals. Every short record of the first layout (except edge q) and the second layout (except edge 1) in this working interval is constrained to its anchor matching: substitute that single actual record into the respective cycle with all other anchor families, and use §2's single-record rigidity. This does not require repeated patterns or identical label frequencies in the working interval.

Here is a concrete margin check. Starting at \(W=2q(L+2B+2)+3B\), take \(2L+6B+10\) consecutive working starts. Their endpoints lie within B slots of their starts, and the last needed slot is strictly below T under the displayed bound. For aligned starts t in this working interval with a margin B at each end (and one more slot for t+1), all short records from slot \(t+\lambda_i\) are available, including the wrap short record from \(t+\lambda_q\) to \(t+1\). This leaves more than \(2L+4B+4\) consecutive aligned starts.

**Normalize the first matchings.** Rename the two lower labels at role 1 by bits 0,1, and propagate those bit names along its short edge matchings 1,2,...,q−1. For every aligned start t in the working interval, the actual lower labels at residues \(r_i\) in respective slots \(t+\lambda_i\) therefore have one common bit \(s_t\). Each role uses actual distinct names for its two bits. This includes both end roles, even for q=2.

We also know from the second layout the fixed two-value matching for the short edge q. Its two alphabets for roles q and 1 must be precisely the alphabets of the first layout on the working interval unless one of those tracks already has a constant lower name over L consecutive slots. To verify this, take L consecutive aligned t with all positions above and t+1 valid. If either track is constant on its resulting L-slot range there is the desired descent. Otherwise each uses at least two names, confined to the two-value alphabets of both layouts; those alphabets then agree. Consequently the edge-q matching of the second layout, when expressed in the first layout's bit names, forces on the whole aligned working interval (excluding its final t if needed)
$$
                       s_{t+1}=s_t
                    \quad\hbox{or}\quad
                       s_{t+1}=1-s_t                         \tag{3}
$$
with one fixed choice of the relation. This conclusion uses actual residue slots and the net shift one in (2), not simple even parity of a hypothetical weighted walk.

If equality holds in (3), every track has the same lower name throughout its shifted consecutive range; one can descend any track on L ordinary slots. If alternation holds, each original track's lower name alternates over ordinary slots. The ranges for the individual tracks are shifted by at most B; their common intersection still has more than 2L+2 slots. Choose 2L consecutive common slots and view them as L doubled slots. Keep all q residue tracks in the first half and **just the copy of the first old track** in the second half. The first-half track ancestors are now the lower names on that parity, and the retained extra track has the other distinct child of the first ancestor. These q+1 actual ancestors are mutually incomparable (old ancestors were incomparable and the two children of the first are distinct).

The doubled period residue list is \(r_1,\ldots,r_q,s+r_1\). Its gaps are exactly the old gap list followed by the new gap s. Their subset sums contain [0,s] and also s+[0,s], hence fill [0,2s]. The palette stays complete. The discarded second-half tracks are not needed in later records; their physical path sites still exist. This proves the lemma.

## 5. Effective iteration on a complete-gap palette

Starting with q_0 tracks, there can be at most r successful period doublings: each reduces the maximum ancestor height by at least one. At a doubling q increases by just one, not by a factor of two, because only one extra track is retained. The maximum number of tracks is \(Q=q_0+r\). The potential sum of their heights starts at most q_0 r. A single-track descent reduces it by one, and a doubling can increase it by at most r (the added child height is at most r, and all retained heights decrease). Thus there can be at most \((q_0+r)r\) single-track descents as well. No assumption about monotonicity of total height at a doubling is needed.

With \(B_*=8(Q+r+1)\), set \(L_0=2\) and
$$
                       L_{j+1}=16(Q+1)(L_j+B_*+1),
       \qquad J_*=(q_0+r)r+r+1 .
$$
If the initial palette has at least \(L_{J_*}\) slots, successive applications of the lemma retain enough slots for the remaining steps, until an impossible height-zero common ancestor occurs. The allowed number of operations has already been bounded. This gives an effective slot cap
$$
         L_{J_*}=\exp\!\left(O\big((q_0+r)r\log(2+q_0+r)\big)\right). \tag{4}
$$
When the initial q_0 is bounded by O(r), this is exp(O(r² log(2+r))). Every actual long-edge price used above is valid on the original consecutive spine regardless of how many periods are later discarded or how sparse the retained palette has become. This is why no large growing tuple list or density theorem is needed here.

## 6. Scope and next transfer

The palette theorem applies whenever chosen incomparable common-ancestor residues have complete gap subset sums. In particular all distinct residues of a period form a complete palette, and a four-name residue pattern at period eight with selected residues 0,2,3,7 has gap list 2,1,4,1, which is complete. The latter is exactly the promising split configuration of the unresolved three-and-one four-period case. A separate descent to that configuration must still be established. Arbitrary patterns lacking gap completeness are not claimed covered by this lemma.

The [checker](check_pass_753.js) and [receipt](check_pass_753.txt) exercise 139,389 admissible synthetic cyclic pair-family instances (including exhaustive binary families up to six roles), 64 blocked families, 2,916 single-record rigidity cases, 7,200 complete palette steps, 4,760 doublings, and 14,400 exact orientation-price layouts. These are finite controls of the deductions, not an enumeration of admissible graph orders or a new claim of counterexample existence.

The resulting elementary exp(O(r² log r)) capped palette is meaningful general sphere-path progress. It is not a universal sphere theorem because of the palette condition, and does not itself close the five-position radius-six residual or raise the global radius floor from six. No proof or counterexample for unrestricted #64 is claimed.