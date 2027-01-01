# Pass 752 — descent for the two-and-two four-period ancestry pattern

1 January 2027 UTC. **OPEN.** This extends [Pass 751](Pass-751.md) to the genuine four-period top coloring A,A,B,B, with A and B distinct common ancestor nodes. It gives an explicit exp(O(r)) path-order bound for this pattern, regardless of degree or graph order, even as the heights of the two ancestors change parity. It uses neither graph-order enumeration nor the tuple sampling input of the general sphere theorem. The three-and-one four-period coloring is not closed here.

## 1. Setup and crossing tests

Use the physical setup of Pass 751: a simple path of sites in an exact distance-r sphere, consistent actual tree ancestors, positive heights on all open arms. After a translation of the path index, take T complete four-slots, writing the four successive sites of each as \(a_i,a'_i,b_i,b'_i\). The first two tracks share actual ancestor a of height h_A≥1, the last two share incomparable ancestor b of height h_B≥1. Their immediate lower names are \(\mathsf A_i,\mathsf A'_i,\mathsf B_i,\mathsf B'_i\). Put H=h_A+h_B.

For any two prescribed horizontal prices d,e with d+e+2H=D a dyadic, disjoint path intervals connecting A to B of prices d,e must share at least one coordinate of their ordered pair of lower names. Otherwise the exact two tree connections have lengths 2h_A and 2h_B and are disjoint from the line and from each other, giving an actual simple cycle of length D. This is Pass 751 §1. We repeatedly use its elementary pair-family facts: a set with no opposite pairs has some coordinate constant, and a pair of opposite values permits only the two crossed values in the comparison family.

Our descent will be on L complete slots, L≥2, either lowering a common ancestor for **both** of its tracks, or producing **four distinct incomparable common descendants**, constant on their respective tracks. The latter allows the three-track theorem of Pass 751 §4. All intervals used in a crossing comparison are disjoint intervals of the original path, not abstract visits.

## 2. Even H

Choose a dyadic D≥2H+8, write \(m=(D-2H)/4\ge2\). Compare short horizontal price 2 and long price 4m−2. For each j∈{0,1} use the corresponding A and B residue tracks (0,2) and (1,3). Their records, suppressing the j notation in the formula, are
$$
   F_i=(A_i,B_i),\quad G_i=(A_{i+m},B_i),\quad
                      H_i=(A_i,B_{i+m-1}).
$$
These are exactly the half-period records of Pass 751 §2, but now comparisons are between **all** the records of both tracks when their intervals are disjoint.

Take the union of the two short-record families across L initial slots. If one coordinate is constant, both residues of that branch descend together on these slots. Otherwise choose two opposite diagonal pairs there. In a separated middle interval of L G-starts (starting at L), all long records lie in the crossed pair set. If they are constant, both B residues descend there. If both crossed values occur, fix one occurrence each. All short records at slots ≥\(R_0=2L+m+1\) are then diagonal, with binary states \(s_i^j\).

Take a right anchor of L short-record starts. If all the values there agree, both tracks descend together. Otherwise both diagonal values are available for comparison with later disjoint long records of either track. For each j and each \(i=R_0+L,\ldots,R_0+2L-2\), the forward and reverse long records have crossed values, giving
$$
                       s_{i+m-1}^j\ne s_i^j,\qquad
                       s_{i+m}^j\ne s_i^j .
$$
Hence each j has L consecutive equal states on the same shifted interval of slots. If the two j states agree, both A residues (and both B residues) have a common lower ancestor. If they differ, the two A residues have distinct lower children of a and the two B residues have distinct lower children of b. These four nodes are mutually incomparable. This proves the claimed descent or split for T≥4L+2m+2; the larger common budget below suffices.

## 3. Odd H: change the direction of the short record

Now choose a dyadic D≥2H+6, put \(k=(D-2H-2)/4\ge1\), an integer since H is odd. Short price one and long price \(4k+1\) are paired; short price three and long price \(4k-1\) are the second comparison family with the same total. In actual residue coordinates 0,1,2,3 the first two short record types are
$$
          F_i=(\mathsf A'_i,\mathsf B_i),\qquad
          G_i=(\mathsf A_{i+1},\mathsf B'_i).
$$
The corresponding long records are
$$
         L_i=(\mathsf A'_i,\mathsf B_{i+k}),\qquad
         M_i=(\mathsf A_{i+k+1},\mathsf B'_i).
$$
Indeed F and L are forward (from residue one to two, in the same or a later slot); G and M are reverse (from residue three to zero in a later slot). The indicated prices are actual path distances.

Take both short types over J=L+1 starting slots on the left. If one coordinate is constant, the two A-index ranges overlap in L slots and the two B-index ranges coincide, giving whole-branch descent. Otherwise fix opposite diagonal records. Compare them to both long types over W=L+k+2 middle starts, beginning at J+1; all are disjoint from the initial anchors. If their crossed values are constant, the two A-index ranges (shift k+1) overlap in at least L slots, as do the two B-index ranges (shift k), so again descend. Otherwise fix both crossed values.

At slots ≥\(R_0=J+W+k+2\), the short records F_i and G_i must both take diagonal values. Write their binary states f_i,g_i. Use the first J starts as new anchors of both types. If constant, whole-branch descent follows as above. Otherwise the two values appear, so in a later interval of long L_i,M_i starts the crossing restriction implies
$$
                              f_{i+k}\ne f_i,\quad
                              g_{i+k}\ne g_i.                 \tag{1}
$$

Now use the other two short record types (horizontal length three)
$$
         R_i=(\mathsf A_i,\mathsf B'_i),\qquad
         S_i=(\mathsf A'_{i+1},\mathsf B_i).
$$
They combine state indices \((g_{i-1},g_i)\) and \((f_{i+1},f_i)\), respectively. Use J starts of both types beginning at \(R_1=R_0+J+1\). If their pairs contain no opposite pair, one coordinate is constant throughout this family; the A-coordinate ranges differ by one and B-coordinate ranges agree, yielding descent on L slots.

If both crossed values occur in this new anchor family, a later length-three-complement long record (price \(4k-1\)) is forced diagonal. The actual two complementary types are
$$
        R'_i=(\mathsf A_i,\mathsf B'_{i+k-1}),\qquad
        S'_i=(\mathsf A'_{i+k},\mathsf B_i).
$$
But their state indices \((g_{i-1},g_{i+k-1})\) and \((f_{i+k},f_i)\) differ by (1), so they are crossed. This is impossible.

The remaining way the short length-three family has opposite pairs is that it contains both diagonal values. If it contains also a crossed value, every disjoint later R'_i or S'_i is forced crossed by the two diagonal anchors, and one of the two crossed possibilities is eliminated by the extra crossed anchor. Thus both long types have one constant pair value. Over W consecutive working starts, the respective coordinate ranges overlap in at least L slots, giving descent.

If instead the short length-three family consists only of diagonals, then \(g_{i-1}=g_i\) and \(f_{i+1}=f_i\) throughout its J starts. The consecutive f and g strings are each constant on their anchor ranges. On an interval of at least L slots, if these two states agree there is a whole-branch descent; if they differ, each branch's two residues have distinct lower children constant on the respective tracks, giving the four incomparable nodes.

All working long records can start at \(P_0=R_1+J+1\) or later for W consecutive starts, with the one shifted index i−1 still beyond the first short anchor. Their last needed slot is at most \(P_0+W+k\). In particular T≥8L+8k+32 suffices for every separation and overlap above. No cyclic record compares incompatible passages of one support; every crossing test was between disjoint path intervals.

## 4. Consequence for the exponential sphere-path bound

Choose D minimally above the displayed lower threshold in either case. For h_A,h_B≤r, the associated m or k is at most 2r+4. Thus in both cases it is sufficient to have \(T\ge8L+16r+64\) complete slots. Either descend a whole branch on L slots (decreasing the height sum H), or split into four distinct common descendants constant on their residue tracks. In the latter case Pass 751's three-track theorem applies.

Write \(Q=(r+5)5^{3r}+8\) and define integer thresholds by
$$
              T_0=\lceil Q\rceil,\qquad
                       T_j=8 T_{j-1}+16r+64.
$$
At a height sum H use L=T_{H-1}; a split has at least Q slots and gives a contradiction by the three-track theorem, while a descent contradicts the induction at H−1 (or reaches height zero on more than one distinct leaf). Thus the number of paired slots is <T_H. In particular
$$
            T_H\le8^H\bigl(\lceil Q\rceil+(16r+64)/7\bigr),
                   \qquad H\le2r.
$$
This gives an explicit exp(O(r)) outer path cap for the nonalternating A,A,B,B four-period top coloring, after allowing up to six discarded end sites when rotating to the displayed order. Together with Pass 751 this handles two-period strings, four-period strings with at least three distinct names, and four-period two-and-two strings, including all rotations of those strings. The remaining genuinely four-period pattern with one color in three residues and one in only one residue is **not** established by this proof; arbitrary periods greater than four also remain.

## 5. Controls and scope

The [checker](check_pass_752.js) and [receipt](check_pass_752.txt) exercise 1,800 synthetic four-track instances (887 even height sums and 913 odd), actual-position disjoint crossing restrictions with both price choices, 360 whole-branch descents and 1,440 forbidden crossings. No synthetic instance needed the four-node split outcome, which is proved in the case analysis rather than asserted from sampling. These finite controls are not a graph-order census. All lemmas are elementary deductions on a given physical path plus its tree arms; no weighted expander or minimum-degree input is needed.

This is progress toward bounding radial-layer path lengths across all ancestry patterns, not yet a uniform exponential volume-growth theorem. The ordinary minimum radius remains at least six, with the five-position radius-six residual and shorter rows still open.