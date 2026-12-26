# Pass 233 — Two-vertex odd transversals and sharper exceptional-row bounds

**Status: OPEN.** This pass extends the two-sided reinsertion deductions of [Pass 232](Pass-232.md). At an actual least two-defect witness, a two-vertex odd-cycle transversal must consist of nonadjacent sites; if one is cubic, the other must have degree at least eight and at least four neighbors of each exterior color. There are stronger restrictions on high/high transversals, and actual robust odd-cycle pairs in the cubic/high case. We also sharpen the parameters of the arbitrary-slack bound in [Pass 231 addendum](Pass-231-Addendum.md). These are finite restrictions, not proof that a two-vertex transversal exists in a minimum. The principal's [fixed-base candidate theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/9e3234b8e82af4e813183e8ab376afc56ab802d1/Research/Erdos64/work/astra63/fixed_base.md) concerns the growing embedded assumptions E, is pending its own audit, and explicitly retains a missing bridge from a single finite minimum. We do not use that candidate as a finite comparison here.

## 1. A two-vertex odd transversal is independent

Use the actual least order M ordinary two-defect witness or the least-rank R_2 witness of [Pass 226](Pass-226.md). It is 2-connected, has exactly two nonadjacent bivalents s,t, high sites independent, and both parts of a bipartite exterior obtained by deleting at most four sites have size at least five as shown in Pass 232. Throughout use its two-free capacity inequalities

    d_A >= 2(a-b)+4,   d_B >= 2(b-a)+4.

At equality for one direction, every constrained column on the opposite side has degree at least two in each trim. We can avoid any specified column when freeing two columns if that column-side order is at least six (the four-column shadow bound). Recall from Pass 232 that a single transversal is impossible and neither vertex of a two-vertex transversal can be an original terminal.

Suppose Z={u,v} is an odd-cycle transversal. Put B=J-Z bipartite, with parts A,B' of sizes a,b, delta=b-a, and let alpha,beta count the original bivalents of J in those two parts. Thus alpha+beta=2. Both u and v have some opposite-color contacts within at least one B component: otherwise that component's coloring could always be flipped to make all contacts at the vertex the same color, independently of the other components. Adding that vertex would make J minus the other bipartite, contradicting the one-vertex exclusion. In particular both have at least one contact to each color.

Restoring both u,v in A, or both in B', gives a physical bipartite graph in which all original vertices of the other color have their entire original stars. By the two-sided inequalities,

    alpha >= -2delta,   beta >= 2delta.                           (1)

Assume u,v adjacent. At least one is cubic by independence of high sites; take u cubic. Its two surviving neighbors in B must be in opposite colors by the preceding one-vertex exclusion. Put both u,v in A. The edge uv is omitted and u has crossing degree one. The deficit of the entire old B' color is beta and the bound is beta>=2delta. Equality is impossible: it would force every constrained column on the (A+u+v)-side to have at least two retained incidences, while u already has degree one. Free a different pair, with room to do so by the shadow bound. Thus beta>2delta. The same argument putting both vertices in B' gives alpha>-2delta. With alpha+beta=2, integrality forces alpha=beta=1 and delta=0.

Now put u in A and v in B', keeping uv. The extended parts have equal order. The old A vertices lose just one potential incidence from u, and none from v. The added u has degree two, so its own deficit is one. Thus the total deficit on this A color is at most alpha+1+1=3, violating its required four. Contradiction. **Every two-vertex odd transversal of the minimum consists of nonadjacent, nonterminal vertices.**

## 2. Majority placements and a sharper cubic/high lower bound

Every high vertex of J has only cubic neighbors. Indeed it cannot neighbor a high vertex by edge minimality (or rank minimality). It also cannot neighbor a bivalent terminal: deleting that terminal leaves the high neighbor of degree at least three, and at most the other neighbor becomes bivalent in addition to the remaining terminal. The remaining nonempty connected graph is a smaller-order/lower-rank witness. This uses 2-connectivity and the nonadjacency of the original terminals. Thus the claim follows.

For an independent transversal Z avoiding the terminals (in particular Z={u,v}), let a site x in Z have p_A,p_B contacts to the two exterior colors. Put m_x=min(p_A,p_B) and M_x=max(p_A,p_B). Extend the bipartite coloring by placing each deleted site opposite its majority color. Relative to the original graph all noncrossing edges are then from an x to its m_x minority contacts (same-color after the placement). Those contacts can contribute at most m_x deficit units in B, while the new site x has degree M_x and positive deficit max(3-M_x,0). Define

    W_x = m_x + max(3-M_x,0).

Total crossing deficit is at most 2+sum W_x and the two-free bound requires at least eight. Hence

    sum W_x >= 6.                                                 (2)

If a majority placement gives equality in (2), all missing exterior incidences are charged and both capacity inequalities are tight. In particular, if an x has a tied majority, changing its own color preserves the total deficit. On each side the required capacity deficit changes by four; the actual deficit transferred by the change is W_x (its m_x charged exterior incidences and its own positive deficit). **Thus every tied site in a tight majority placement must have W_x=4.** This follows solely by comparing the two literal crossing graphs. If the two colors have different sizes, the change in their size difference is still exactly two.

### A cubic and a high vertex

If u of a two-vertex transversal is cubic, the other v must be high by the two-cubic exclusion of Pass 232. They are nonadjacent by section 1. Their contacts are straddling, so u has contact counts 1,2, and W_u=2. Thus (2) forces W_v>=4. A high vertex of degree four has W_v<=3; any higher vertex has majority degree at least three, so W_v=m_v. We have proved

    deg(v)>=8,   and v has at least four actual contacts to each color.     (3)

This excludes the degree-seven possibility that remains when one only compares the total deficit after reinserting one of the vertices.

There is also an imbalance restriction at **all** degrees of v. Label A as the minority-contact color of u, i.e. u has one contact to A and two to B'. In the mixed placement u in A (its majority placement), v in B', the old A sites lose just one incidence at u, and u itself becomes bivalent. Thus that A color's deficit is at most alpha+2. The part imbalance remains delta, so alpha+2>=4-2delta. Inequality (1) and alpha+beta=2 force alpha+2delta=2, beta=2delta. If instead both u,v are placed in B', the opposite color A has unchanged deficit alpha, and u has crossing degree one. If alpha=-2delta the capacity equality on A would forbid that degree-one u, as in section 1. Therefore alpha>-2delta. These equations imply

    (delta,alpha,beta) = (0,2,0) or (1,0,2).                    (4)

The two original terminals lie in the same exterior color. Reversing the original naming of the colors reverses the corresponding statements.

In the mixed majority placement above, the capacity inequality on A is exact and its one lost edge was charged; in particular its minority contact cannot have original degree above three. In the reversed mixed placement (u in B', v in A), the deficit upper bound on B' is beta+4: two omitted incidences at u and its own degree-one deficit two. That exactly equals 4+2delta by (4). Thus the two u contacts on its majority side were also charged. **Every exterior neighbor of u has original degree at most three.**

When deg(v)=8, (3) forces 4+4 contacts. Each of the two majority placements of v then gives a tight cut of total deficit eight by (2) and the capacity lower bound. In either one, all dropped incidences to exterior sites must be charged and no degree-one site survives, by the two tight all-trim tests. Consequently u's minority contact is cubic (not bivalent), and distinct from every v contact: if it were shared, choose the majority placement of v omitting that contact too, leaving a degree-one or worse site in the exterior. These are necessary endpoint conditions in addition to (4).

### Both transversal sites high

High sites are independent and all their exterior neighbors are cubic. Both sites have straddling contacts. For degree four, the weight W is 3 if the split is 2+2, and 1 for 1+3. For degrees at least five it is min(p_A,p_B). Thus (2) and the equality prohibition for tied W=3 show:

* If one site has degree four, the other has degree at least eight. Indeed if the first is balanced its weight 3 requires other weight at least 3; equality 6 is impossible at the balanced degree-four site, so at least 4 is required of the other. If it is unbalanced its weight 1 requires the other weight at least 5. In the latter case the other degree is at least ten.
* If both degrees are at least five, their sum is at least thirteen. Sum at most eleven gives floor(d_1/2)+floor(d_2/2)<=5; at sum twelve only 6+6 could attain six, and that requires both to be tied with W=3, impossible. The 5+7 case has maximal weight five.
* In the minimal 4+8 profile, the degree-four site must split 2+2 and the degree-eight site 4+4. A 3+5 split of the latter would be the prohibited tight weight-six case. The total deficit of each majority cut is then exactly nine: all lost incidences in B cost one (originally cubic), the degree-four vertex itself contributes one, and the original bivalents contribute two.

For both sites tied 4+8, compare the two same-color placements. Put both in A: the deficit on B' is beta and the A deficit is alpha+7; the inequalities give beta>=2delta and alpha+2delta>=1. Put both in B' to obtain alpha>=-2delta and beta-2delta>=1. Since alpha+beta=2, the strengthened inequalities are equalities: alpha+2delta=beta-2delta=1. Thus delta=0, alpha=beta=1. **The minimal 4+8 pair must have equal exterior parts and the original terminals of opposite colors.**

These statements are purely finite majority-color and capacity comparisons. They do not assume a low total maximum-cut loss for J when the degrees at the transversal vertices are unbounded.

## 3. Actual odd-pair supply in the cubic/high case

Continue the nonadjacent cubic u / high v transversal. Split v into two independent clones on opposite bipartite colors in B, each using all its neighbors in the opposite color. By (3) both clones have degree at least four, and all old sites recover their actual degrees in J-u. The graph S is bipartite, simple, and has total deficit at most five (the two original bivalents plus the at most three incidences lost at u).

Both part sizes are strictly below M: S has the same total number of sites as J and both parts are nonempty, indeed at least six. Thus S must contain a dyadic by the physical comparison in its general form (projection below M requires deficit >=8). For the rank comparison, J-u is connected by 2-connectivity and its rank is R-2 (delete one cubic site and three edges); the independent splitting of v increases order by one without changing edge count and gives at most two components. Its total rank is thus at most R-2, strictly below R. Any dyadic-free S would contradict the lower-rank incidence comparison equally well.

A dyadic in S necessarily uses both clones, since otherwise it lifts injectively to J-u. Its two clone-to-clone segments have odd lengths because the clones are opposite colors. Identifying their endpoints at the actual v yields **two simple odd cycles through v, disjoint elsewhere, avoiding u, with lengths summing to a power of two**. Both odd cycles use one v neighbor of each exterior color.

This remains true after deleting up to two of the original terminal sites of S (each has degree at most two and removing it increases deficit by at most one), or after deleting any single edge (increase at most two). Both operations leave deficit below eight, and both parts below M or rank below R. The sizes of the parts remain at least five here: the original bipartite exterior has at least 22 sites, and the simple incidence C4 argument of Pass 232 strengthens the lower bound on each part for a two-site deletion (if a<=6 then b<=binom(a,2)+3, so order <=26; in particular for a=5, order<=20, impossible). Thus a,b>=6; adding a clone to each part and deleting at most two sites leaves at least five per part.

This is actual robust cycle-pair supply at the finite minimum, similar to Pass 225 but with only one cubic odd-cycle hitter removed, and it does not assume large simultaneous packings. Converting it to a simple dyadic or rank descent is still required. We do not claim the two odd cycles themselves form a simple dyadic when merged.

## 4. A sharper arbitrary-slack exceptional-row threshold

The bounded-exceptional-count theorem of [Pass 231 addendum](Pass-231-Addendum.md) admits substantially smaller Ramsey parameters, with exactly the same graph comparisons, waste accounting and quotient-coset pigeonhole. We write the simplification separately, as it changes neither the prerequisites nor the conditional/non-effective nature of the final order ceiling.

Use that addendum's k=1 or 2, high-column count t>=k+1, directional slack sigma, common kernel dimension at most D=2t-2 and quotient dimension at most 2q+4+sigma after deleting q very high rows. A physical nonempty collection of restored pairs at distinct deleted rows always has at least k+1 true edge blocks in every representative. Consequently in the Ramsey step we only need **unshifted** actual-edge bits: color a pair of labels in one quotient class by its t bits of whether each block of Q_i+Q_j is an actual edge. The color count is just

    Q = 2^t.

A sufficiently large homogeneous set has at least k+1 blocks in which every pair difference is an edge, by the physical pair test. At a fixed base the individual differences are distinct pairwise intersecting edges, hence a star if at least four of them occur. No equality bits, activity bits at translated kernel directions, or classifications of inactive blocks are required for this variant.

In each qualifying row designate just a (k+1)-subset V of such star blocks. Put l=t-k-1 and set

    m=max(2,2(l-k)+2),
    q=1+(m-1)*binom(t,k+1),
    L0=t((2m+2)*2^(2t-2)+2m+4)+50.

Among q deleted rows, m share the same designated V. Keep the original greedy free support selection only in these V blocks: choose one pair per row with pair-edge supports mutually disjoint within V, avoiding the supports of all C images of weight at most 2m+2. The above L0 suffices. For any nonempty even subset of the m rows, every representative of the summed shift has weight at least four in every V block: at least two pairs contribute disjoint free symbols, and a kernel image of weight above 2m+2 still cannot reduce the result to weight two. The physical multi-row projection test forces at least k+1 actual edge blocks in L. If l<=k this is an immediate contradiction from two rows.

Otherwise choose any fixed l-k of the L blocks. The product of their quadratic nonedge factors vanishes at every nonzero even row-selection direction, because at most k L blocks were omitted and at least k+1 must be edges. At the zero selection and c=0 this product is one. Its degree in the selection bits is at most 2(l-k)<m-1, the dimension of the even-selection subspace. Summing on that subspace is therefore zero, contradiction. This is exactly the earlier parity argument with fewer requirements. Although the all-representatives weight check was used to establish the physical test, its final polynomial sum can be evaluated at c=0 alone.

An available exceptional-row threshold is consequently

    B_new = sigma+3q+1 + 2^(2q+4+sigma) * Q^(L0*Q+2),

using the quotient and waste estimates from Pass 231 addendum. Fewer than q rows can have degree at least B_new. The small-t direct quotient argument still handles t<=k. For example in the two-defect comparison:

| High columns t | Previous q | New q |
|---:|---:|---:|
| 3 | 64 | 2 |
| 4 | 160 | 5 |
| 5 | 384 | 11 |
| 6 | 896 | 61 |
| 7 | 2048 | 176 |
| 8 | 4608 | 393 |

We independently checked the parameter and parity arithmetic. This is a real simplification of the earlier argument, not a new unconditional numerical bound. It comes in addition to the linear count of opposite degree>=5 sites in the tight setting of Pass 231 section 5 and the fixed-t maximum-degree bound in the tighter setting of Pass 230.

## 5. Scope and verification

The reinsertion/majority arguments above use only physical crossing subgraphs at the true finite comparison. The native control enumerates the possible low-degree two-transversal contact profiles, all four color placements and their per-side capacity inequalities. It agrees with the exclusion of an adjacent cubic site at all tested high degrees 4--11, the independent cubic/high lower degree 8, and the high/high exclusions at low degrees (including 4+4, 4+6, 4+7 and 6+6). These are literal arithmetic necessary-condition checks, not exhaustive graph enumeration. The independent second replay verifies the improved exceptional thresholds and even-subspace parity sums. No further claims about realizability from the surviving contact profiles are made.

No Lean certification or unrestricted resolution. The main pending finite gap remains actual structural supply of a useful low-defect exterior or a guaranteed rank-decreasing surgery. The growing fixed-base candidate and these direct finite constraints are kept separate.
