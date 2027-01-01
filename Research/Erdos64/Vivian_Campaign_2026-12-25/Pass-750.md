# Pass 750 — mixed leaf pairs pay an additional mark credit

1 January 2027 UTC. **OPEN.** A further exact sharpening of Pass 749's short-radius marked theorem. The improved radius-two coverage constant is now 14 rather than 15 (originally 18). This uses no additional forbidden lengths. It is a genuine improvement in the explicit local bound, not a new radius-six exclusion.

## 1. Setup

Use the same marked graph F as [Pass 749](Pass-749.md) and Mabel's [served_radius_two §§1–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/served_radius_two.md). No squares or octagons and no length-two or length-six simple paths joining distinct marks. Marks may occur internally on a forbidden marked path. Write M for marks, S for served degree≥3 unmarked sites having a marked neighbor, U for all remaining unmarked sites, b for marks of degree below two. Every S site v has a unique mark p(v). The source's S-components are isolated sites, trees of diameter at most four, or triangles with pendant leaves. Put I for S-isolates, t for triangle components. Let L_0 be the leaves in the single-edge S-components, and L_1 all leaves of other S-components, so L=L_0∪L_1.

Every S leaf is assigned to one of its actual U-neighbors, as in the source. It proved that at a U site there are at most two S-neighbors with another S-neighbor, hence at most two assigned leaves. Pass 749 proved at most one L_1 leaf at any U site. Retain the original bounds
$$
 |I|+(|L_0|+|L_1|)/2\le |U|,\quad
 2t\le b+|I|+|L_0|+|L_1|+|U|,
 \quad |S|\le |I|+|L_0|+\tfrac52|L_1|+3t.                   \tag{1}
$$
No new claim about the forest underlying the first inequality is made here.

Call a U site mixed if assigned one leaf x∈L_0 and one v∈L_1. Let P be their count. Since every U site has capacity two, of which at most one is from L_1, the number of L_0 assignments is at most \(2(|U|-|L_1|)+P\). Thus
$$
                            P\ge |L_0|+2|L_1|-2|U|.          \tag{2}
$$
We will strengthen the original bound on the number of marks by subtracting one additional mark credit per mixed site.

## 2. A mixed pair has a charge that cannot reuse the triangle credit

At a mixed site u with assigned leaves x∈L_0 and v∈L_1, write x' for x's sole S-neighbor and v' for v's sole S-neighbor. The S-components of x and v are different (the first has order two and the second at least three). The simple unmarked four-edge path x',x,u,v,v' implies
$$
                        p(x')=p(v')=m.
$$
The labels p(x),p(v) differ by the square rule through u. If neither were m, the path \(p(x),x,x',m,v',v,p(v)\) would have six edges and join distinct marks. Consequently
$$
                         p(x)=m\quad\text{or}\quad p(v)=m.    \tag{3}
$$
Charge this mixed site to the mark m using the specific short-component mate x'. These charged mates are all distinct: x is assigned just once and the mate operation on the edges of two-site S-components is an involution. Let q_m denote the number of charged mates at a mark m, so \(\sum_m q_m=P\).

**Claim. If q_m>0, then m has at least q_m+2 distinct unmarked neighbors.**

If q_m=1, the associated vertices x',v' have mark m, as does at least one of x,v by (3). These are three distinct unmarked sites. This proves the claim in that case.

For q_m≥2, all q_m charged mates are L_0 sites with mark m. There is in addition a non-L_0 S site v' for each mixed pair. If there are at least two distinct non-L_0 S sites of mark m, we are done. Otherwise all of those v' are the same site z, and none of the distinct corresponding L_1 leaves themselves has mark m, for that would give a second such site (the S-neighbor z is not the leaf itself). By (3) each corresponding x has mark m.

Take two of these mixed assignments, say u with x,v and a second U site q with short leaf y,long leaf w. The two long leaves v,w are distinct and share their S-neighbor z. The actual path
$$
                            w,z,v,u,x
$$
is a simple four-edge unmarked path. Its ends are S sites, so p(w)=p(x)=m. This contradicts the assumption that no such L_1 leaf has mark m. All sites in the path are distinct: v,w are two assigned leaves, z their common neighbor distinct from either, u is in U and x in a different two-site S-component. Thus there must be at least two non-L_0 S sites of mark m. The claim follows.

Now use the original triangle mark charge correctly. The proof of [served_radius_two §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/served_radius_two.md#3-paying-for-leaves-and-triangles) found at least \(2t-b\) distinct marks of degree at least two with at least two unmarked neighbors. All other degree≥2 marks have at least one unmarked neighbor (every site has at most one marked neighbor). The claim shows every mark carrying q_m≥1 charges has **at least q_m+2**, not merely q_m+1, unmarked neighbors, and hence belongs to the degree≥2 marks. It can pay both its q_m charges and one extra incidence if it was already among the triangle-credited marks. Thus the total surplus above one unmarked neighbor per degree≥2 mark is at least \(P+2t-b\), even if some of these mark sets overlap. All unmarked sites see at most one mark, so
$$
                        \boxed{|M|\le |S|+|U|-2t+2b-P.}      \tag{4}
$$
This avoids spending the old triangle incidence credit twice.

## 3. Improved marked order constant

Combining (4) and (1) gives
$$
 \begin{split}
 |F|&\le 2|S|+2|U|-2t+2b-P\\
    &\le 4|I|+4|L_0|+7|L_1|+4|U|+4b-P\\
    &\le 4|I|+3|L_0|+5|L_1|+6|U|+4b\\
    &\le 6\bigl(|I|+(|L_0|+|L_1|)/2\bigr)+2|L_1|+6|U|+4b\\
    &\le \boxed{14|U|+4b}.
 \end{split}
$$
The third line uses (2), even when its right side is negative; the last line uses the source forest-charge inequality and Pass 749's |L_1|≤|U|. This improves the original coefficient 18 by four.

## 4. Refined explicit radius-two bill

Use the actual radius-two multi-center transfer of Pass 749 §§4–5 (same projection rounds as served_radius_two, plus the actual repeated-neighborhood count). For any boundary label set Y in a dyadic-free graph of order n, let d be the original count of sites of degree below three and f the count farther than two from Y. Let A be the common hereditary edge/order bound valid for actual subgraphs and all power projections; the usual A=2 is available at the true edge minima. The new C=14 is still ≥4, so the same degree-loss accounting gives, for any integer R>14,
$$
 \boxed{\begin{aligned}
 n\ \le\ &\frac{14R}{R-14}(d+f)\\
   &+\frac{14(A^2+2A-1)+R(1+4A)}{R-14}
                   (1+11A)^R\,|Y|.
 \end{aligned}}                                                \tag{5}
$$
In particular A=2,R=15 yields
$$
                            n\le210(d+f)+233\cdot23^{15}|Y|.
$$
The older radius-two bound had label coefficient 126·23^36, and Pass 749 gave 249·23^16 in its minimal-round specialization. This is a further improvement in that label coefficient (with the stated low/far tradeoff). Formula (5) allows more rounds when low/far sites cost more than labels. For instance R=28 gives coefficient 28 on d+f, and 25·23^28 on |Y|.

## 5. Verification and scope

The deterministic [checker](check_pass_750.js) and [receipt](check_pass_750.txt) reuse the short-radius controls, check the strengthened total marked bound on 15,401 admissible synthetic markings, and directly enumerate 52 mixed-label motifs (two surviving, both satisfying the credit), plus 29 potentially deficient two-charge shared-center patterns (none survive the local tests). The randomly sampled full markings had zero mixed assignments; the separate local motifs are reported, not silently treated as those full cases. These are local controls, not a substitute for the explicit mark accounting argument or a graph-order search for an unrestricted witness.

The radius-two coverage bounds still have enormous absolute constants and do not raise the ordinary radius floor from six. A productive next target is to use the stronger leaf and shared-mark constraints in higher-radius structural tests. The four unfinished representatives of the radius-six five-position row and the shorter rows remain open. There is no unrestricted proof, global ceiling, or verified counterexample.