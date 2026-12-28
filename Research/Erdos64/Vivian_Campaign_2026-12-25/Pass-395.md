# Pass 395 — bounded signed excursions, a colored tree partition, and a cheap-return obstruction

**28 December 2026. Written argument with independent finite controls.** The new result rules out the tree-decomposable, sparsely damaged exterior of a long central geodesic with a cheap compatible return, when the complete menus of its smaller ordinary constituents have a common fixed relative-gap bound. It requires neither bounded degree nor bounded arity of the exterior trees. It handles marked leaves and repeated spine contacts. The remaining case involves many contacts in genuine central components or substantial damage/expensive access; the unrestricted vertex ceiling is still open.

Inputs from the pinned Mabel handoff: [geodesic excursion scales](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/geodesic_excursion_scales.md), [arbitrary geodesic trees](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/geodesic_tree_bank.md), [damaged margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/damaged_margin.md), [bounded-gap absorption](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/bounded_gap_singleton.md) and [true local tiles](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/true_tiles.md). See also [Pass 394](Pass-394.md) for the genuine central geodesic selection. The comparison margin and smaller-body licenses are prior written inputs, not new Lean verification.

## 1. Bounded negative signed excess: count distinct long-span excursion endpoints

In a finite dyadic-free graph fix an actual geodesic P of d edges. Excursions have private open interiors off P and distinct ends on P; different excursions may repeat endpoints. On an excursion let g be its spine span and suppose it offers every integer in [l,2l+a] with a>=-K, K>=1 an integer. By geodesicity l>=g. All circuit tests below use physical independent choices on private supports.

Close the excursion with its spine segment. For spans g>=8(K+1), the preceding power P_i of the cycle interval is well-defined, and with r_i=P_i-l_i the strict integer tests give

  (g_i-K+1)/2 <= r_i <= g_i-1,   l_i>P_i/2.                  (1)

Take a scale B>=8(K+1) and spans [B,5B/4), and group their starting coordinates into bins of length B/8. Two such excursions in a bin overlap on the spine. Using their two open passages with the complementary spine segments forms a simple circuit, including the cases of nested or equal spans. Write y=g_1+g_2-2o for the length outside their overlap, where o is the overlap. We have y<B/2, and equivalently y is the sum of absolute differences of their two start and end coordinates. The preceding power D for the combined interval satisfies, with r=D-l_1-l_2,

  (y-2K+1)/2 <= r <= y-1.                                   (2)

If the individual preceding powers are equal to P, (1) gives D>P-K>P/2, and

  D <= 2P-r_1-r_2+y-1 < 2P.

Thus D=P; r is negative, and (2) implies y<=2K (a deliberately loose integer bound). All same-power excursions in that bin therefore have starts and ends within 2K of those of any one of them. There are at most 8K+2 **distinct endpoint sites**, regardless of multiplicity.

If P_2>P_1, then D>(P_2+P_1)/2-K>P_2/2, while D<P_2+P_1<2P_2 by the same upper estimate. Hence D=P_2 and r_2=l_1+r>=l_1-K. If there were three powers P_1<P_2<P_3 in the bin, then

  r_3 >= l_2-K > P_2/2-K >= P_1-K
      >= 3B/2-3K/2+1/2,

contradicting g_3<5B/4 and (1). Thus at most two powers occur, and at most 16K+4 distinct endpoints per bin.

There are at most 9d/B bins when B<=d. Summing the scale estimate over successive factors 5/4 yields, for any b>=8(K+1),

  **# distinct endpoints belonging to excursions of span >=b
       <= 900(K+1)d/b.**                                    (3)

Do not replace "distinct endpoints" by "number of excursions": unlike the older a>=-1 case, repetition is a real arithmetic obstruction. For K>=3 and large dyadic P0, take arbitrarily many abstract private excursions with the same endpoints and l=g=P0/2+1, interval [l,2l-K]. The single intervals closed with span g and the pair intervals closed to one another all avoid dyadics. This is a numerical counterexample to bounding multiplicity from those tests, not a physical graph construction. It explains why the distinct-site formulation is needed.

## 2. Bounded-depth arity with signed-deficit arms

At one exterior center choose private paths to k distinct sites x_i on P. Each offers [l_i,u_i], with 2l_i-u_i<=K. Geodesicity gives l_i+l_j>=|x_i-x_j|, so the real intervals [x_i-l_i,x_i+l_i] have a common point t within the occupied span g of the sites. Put B0=8(K+1); at most 2B0+2 sites have distance <B0 from t. On each side group remaining distances into successive ranges [B,5B/4), starting at B0. In a group, l_i>=B, all pair spans are below B/4, and the pair-cycle preceding powers D_ij have

  -K <= rho_ij=D_ij-l_i-l_j <= B/4,
  rho_ij >= (g_ij-2K+1)/2,   D_ij >= 2B-K.

Comparing opposite-pair sums on four distinct arms, all l_i cancel; the offset difference is at most B/2+2K<2B-K. The power difference must be zero, since divisible by the smallest power. Thus all opposite-pair offset sums are equal. As in [Pass 394](Pass-394.md), the two extreme eighths of a group of occupied diameter r>4(K+1) cannot both contain two sites: the within sum is at most r/4-2 and either crossed sum is at least 3r/4-2K+1. Peel one extreme and shrink to at most 7r/8. A group has at most 4(K+1)+2+ceil(log_(8/7)(g+1)) sites. A safe one-center bound is

  A_K(g) = 2B0+2 +
    2(1+ceil(log_(5/4)(g+1)))
      (4(K+1)+2+ceil(log_(8/7)(g+1))).                        (4)

All group and peeling statements use actual pair circuits, not a circuit reusing a star center.

Now let a reduced exterior tree have **logical diameter <=q**, with leaves distinct sites of P, actual bare or weak interval edges, and trim it to its minimal subtree spanning these P leaves. At an internal vertex choose one leaf in each direction. Each arm uses at most q such edges, and has signed cost <=q (bare edge contributes +1; each weak edge at most -1). These are real independent arms through the center. Thus the maximum internal degree is <=A_q(g), where g is the entire leaf span. With depth <=q, the number of P leaves is at most the safe bound

  B_q(g) = (1+A_q(g))^(q+1).

For fixed q this is polynomial in 1+log(g+1), not a bound linear in g. It requires neither physical degree cap nor a uniform actual price cap on the weak edges.

## 3. Long shallow components cost few distinct spine sites

Suppose there is a collection of such private trimmed trees, each with diameter <=q, possibly with repeated contacts between different trees. For a dyadic span class [b,2b), b>=16(q+1), every leaf has another leaf of the same tree at span >=b/2 (choose the farther extreme). Make a maximal bipartite matching of trees to distinct P sites they touch. Every site of the union either is matched or belongs to a matched tree (otherwise the matching could be enlarged). Each matched tree has at most B_q(2b) leaves. In each matched tree choose the excursion from its matched site to the far extreme. The excursions have private open interiors, each span >=b/2 and signed cost <=q. By (3), their matched sites (distinct endpoints of this family) number at most 1800(q+1)d/b. Therefore the number of distinct sites in the entire class is at most

  1800(q+1) B_q(2b) d/b.

Summing over b=B·2^j gives a bound d times a function of B tending to zero as B increases for fixed q. The log-polynomial factor is summable against the geometric denominator. Thus:

  For every eta>0 and fixed q there is B=B(q,eta) such that
  all shallow components of span >=B touch at most eta*d
  **distinct** spine sites.                                 (5)

This argument explicitly handles arbitrarily many components repeating identical endpoint names. It is inappropriate to sum the count of all excursions with bounded negative excess; the matching is what makes the distinct-site conclusion sufficient.

## 4. Colored tree record count with additional marked leaves

Allow each reduced exterior tree to have two kinds of leaves: real distinct contacts on P (P leaves, total occurrences T_P over the collection) and other formal or marked leaves (Z leaves, total count Z). Every internal reduced site has degree at least three after adding these named leaves. A Z leaf is bookkeeping; no path price may traverse a formal leaf. All used P-to-P paths have genuine independent physical bare/weak choices. The physical slot interiors used below have their full stars; any additional deficit is recorded at a logical site by a Z mark or explicitly charged separately. This is a hypothesis on the real representation, not a construction of ordinary slots by deleting hidden defects.

The geodesic-tree record proof with the following modifications gives

  **T_P <= 5212 d + 9 Z.**                                   (6)

Here is the counting ledger. In a tree with at least three leaves let I be its internal tree, B the sites with at least two leaf neighbors, U those with one. Each B site with at least two P leaves (B_+) supplies one extreme direct P-to-P record. Its open support consists only of the two chosen arms meeting their parent. At other B sites there is at least one Z leaf, so there are <=Z such sites and they account for at most Z direct P leaves. For B_+ the original one-center estimate of the cited geodesic excursion scales applies **only to its direct P leaves**, whose arms are bare or weak slots. Thus their total leaf count <=5042 d using the same all-scale count of the extreme records; no Z leaf is used in the price tests.

Vertices of I-degree at least three number at most |B|; suppress degree-two U sites. There are at most 2|B| maximal runs of degree-two U nodes, plus at most Z extra runs after splitting at U nodes whose one leaf is Z. Within each resulting P-only run take disjoint consecutive triples, leaving at most two unused sites. As in the earlier tree proof, take a neighboring pair with a nonbare edge when available; if both adjacent passages are all bare, use the four-edge outer path as a counting record. Each triple carries three P leaves. Thus P leaves in U number at most 5|B|+2Z+3q0, where q0 counts these triple records. Trees with exactly two leaves give one direct record if both leaves are P, and a single P leaf can instead be charged to a Z leaf. (A tree with only such marks contributes nothing.) The total P leaf ledger is at most

  (direct P leaves of B_+) +5|B_+|+3q0+2r0+9Z,

with r0 the number of two-P-leaf tree records.

All the records have private open support; the only multiplicity is at P sites across different records. Each interval record offers excess at least -1 (the chosen route uses at most three tree edges and at least one nonbare); bare records have two or four bare edges. Square and octagon exclusion and geodesicity bound their spans and forbid repeated endpoint pairs for each respective bare type. The original all-scale count bounds interval records by 30d and bare records by 4d. Thus |B_+|+q0+r0<=34d. The 5042d bound plus at most 170d proves (6). This argument does not use the generalized negative-excess endpoint count of section 1 for multiplicities; it uses the stronger earlier result exactly on the original short records which satisfy its excess hypothesis.

**Consequence for unit changes.** If T_P>=epsilon d and Z=o(d) on a growing sequence, the same record tail estimates as in the original tree bank make the number of leaves attributed to long-span records less than epsilon d/2 by a sufficiently large fixed span cutoff. Indeed their B_+ weighted tail is bounded by 420d sum_{j>=J}(j+1)²2^-j and the other record tail by 150d/2^J, plus 9Z. Hence a positive multiple of d bounded-span records remain. As there are at most three records per endpoint pair (one per type; for intervals the previous pair test excludes a repeated pair), enlarge the bounded intervals by three sites and greedily choose disjoint ones, still linearly many. Each gives an actual interval [l,l+w] on a subspan g_i in its enlargement: w>=l-1 on the interval records, l>=g_i, and the bare two/four records provide the actual unit changes described in the cited tree proof. For the latter four-edge counting record, one neighboring two-span gives the available three-edge detour; this uses no formal Z leaf.

With a compatible outside return interval [alpha,beta], signed cost sigma=2alpha-beta <=C d, the same original budget applies. Choose the largest l_a interval as reserve. Other disjoint records can use their old spine segment or their entire new interval; the jump l_i-g_i<=l_a-1<=w_a can be absorbed. The resulting cycle excess forces

  sum_{i != a} w_i <= d+sigma-3.

Thus among the linearly many disjoint bounded-span records, a positive fraction have uniformly bounded l_i,w_i, and supply a pair of actual choices differing by one with bounded prices. Their open supports use at most four logical tree edges and their physical interiors are private even if a later cut omits a slot they used. This transfer uses the same geodesic and outside-return hypotheses as the original bank, not a claim for arbitrary marked central blocks.

## 5. A bounded-span partition after cheap depth cuts

Assume now a collection of such marked-tree exterior components of P, with Z=o(d). Suppose B is the actual finite geodesic host below N, and all other physical components off P can be omitted at a cost of o(d) **distinct** spine sites. Include in this last cost any other originally deficient spine sites and explicit uncontrolled incidences to omitted components, besides the two ends. We do not assert this sparsity for the central block selected in Pass 394: that is a distinct unresolved issue.

Then (6) gives T_P=O(d). Each reduced tree (with the formal leaves) has at most twice as many vertices as leaves, since internal degrees are at least three. Thus their total reduced degree sum is <=4(T_P+Z)=O(d). Fix a large integer R0. Root the trees and remove one residue of internal vertices by depth modulo R0 with smallest combined degree sum, paying at most 4(T_P+Z)/R0 removed incidences. Never use a formal direction as a physical price. Every retained tree piece has logical diameter <=q=2R0+2. All retained real slots remain complete actual expansions, with cuts only at their indicated ends. A physical boundary mark is kept for every surviving incidence-loss site; one site costs at most three degree deficit units.

Within each piece retain the minimal subtree joining its real P leaves. A discarded branch attaches at a single site and contains a formal leaf or a new leaf made by a cut, otherwise it would have contained a P leaf. Distinct discarded branches are disjoint. Charge their lost-incidence sites to these Z leaves or cut incidences. A piece with one P leaf omitted is similarly charged to an original Z leaf or a cut (or its P incidence was already cut); pieces with none can be omitted. Keep every original marked site in the retained physical pieces as a mark. Thus before the span reduction the total damage charge is O(Z+(T_P+Z)/R0) plus the originally omitted spine sites. No internal degree is silently restored. A retained nonbare slot is used in full.

The remaining P-spanning pieces have logical diameter <=q; signed weights of their tree paths satisfy the bounded K=q license of sections 1–3. Omit all pieces of span >=B0, with B0 so large for this fixed q that (5) bounds their distinct spine sites by eta*d for any previously chosen eta>0. Repeated contacts matter only as distinct sites here: a retained internal P site loses at most one unit of its required degree-three threshold if all its exterior incidences disappear, since its two spine edges remain. Whole omitted piece interiors are not counted as newly deficient vertices.

Choose a fixed tile length k much larger than B0. For a uniform shift modulo k, a retained piece of span <B0 crosses a tile boundary with probability at most B0/k. Summing its contact occurrences, some shift omits crossing pieces costing at most (B0/k)T_P. Keep the whole physical pieces whose P feet belong to one tile. All such pieces then meet different tiles only at shared boundary sites (in fact within their assigned tile), and their independent true paths may be combined along P. Two end strips cost fewer than 2k bare edges. Count a bounded degree-deficit charge at the two tile endpoints, if the connected damaged comparison needs them; at most a constant per tile. The actual tile graphs are connected and simple with full private interiors. With R0 chosen first, B0 then k sufficiently large, and d finally sufficiently large, the total true deficit over the tiles can be made <=eta' d for any eta'>0. This is a sequential choice, not a claim that every tile is clean. In particular it avoids the invalid requirement that the small density of cuts be less than 1/k² merely to make most tiles entirely unmarked.

The tile size measured on the reduced tree may be bounded in this construction, but their actual physical slots can have huge price maxima. The following remaining margin and ratio hypotheses are needed for the exact cycle conclusion.

## 6. True maxima can be paid on all but a few tiles at a globally first large relative gap

In addition to the hypotheses of section 5 assume that the actual nonbare slots in the represented trees have complete price menus of common fixed relative gap ratio R>=1 and satisfy the licensed charged margin p_i-2d_i>=gamma p_i-(1+gamma), gamma>0 fixed (bare unit satisfies it exactly). This is valid if they are ordinary smaller passing constituents at a **globally least ordinary body having a raw relative gap >R**, of order at most the least (W)-failure X: every smaller ordinary body has the relative gap bound by this minimal choice and passes (W) by the original least failure. Chains and actual ordinary joins preserve the R gap bound and the appropriate slot margin, by the earlier physical price formula. A deepest occurrence in just one decomposition without this globally smaller-body condition would not by itself justify arbitrary new smaller blocks.

Assume further the compatible outside return interval to the full P has signed cost sigma<=delta*d/4, where delta>0 is the fixed damaged detour margin constant (decrease delta to <=1 if needed). The return must be independently compatible with all retained tile and reserve paths, e.g. its open interior is outside the physical geodesic host. The full physical tile comparison is below N. For a tile of k edges its actual minimum equals k, by geodesicity; denote its true maximum b_i. The connected damaged comparison gives

  b_i - 2k >= delta*k-K*z_i,                                (7)

where z_i is the actual degree deficit (including endpoints if required) and K is absolute. All used physical slot interiors are real; the only omitted incidences have just been counted.

Choose inside each tile a genuine logical route attaining b_i, exposing its full independent slot menus. Concatenating these routes and the unaltered end strips gives an independent list of j=O(d) real terms: total available tree edges are O(T_P+Z), there is no repeated private slot, and along the line there are d ordinary units. Every nonbare term offers a weak interval and the full R-bounded true menu.

The earlier bounded-gap absorption proof works unchanged with the outside interval added at the end, paying its signed cost sigma. For precision: start with a nonbare interval of largest chosen width w0; maintain a full interval of width w. If the next menu's maximum gap <=w+1, absorb it completely. Otherwise its first gap with lower endpoint x exceeds w+1, so x>w/R. If its true minimum d_i<=w/(4R), absorb the prefix through x: width gain >3w/(4R), excess >w/(2R). Otherwise use its weak interval, width gain >w/(4R), excess at least one. Each such exception increases width by a factor >=1+1/(4R), and adds nonnegative excess. Absorbed entire other terms each have excess >=-1 by the charged margin. Once w>=4R max(w0,j+max(sigma,0)+3), the second exception case is impossible and the first would by itself pay more than 2(j+max(sigma,0)+3); completing with actual weak intervals/bare units and the outside return would produce a forbidden nonnegative-excess cycle interval. Hence there are O_R(log(d+2)) exceptional terms (including the initial reserve). If all terms are bare, the estimate is immediate. Since the final cycle interval avoids dyadics, the total true extrema of the nonexceptional terms satisfy

  gamma sum p_i <= max(sigma,0)+(1+gamma)j = O_(R,gamma)(d).  (8)

The use of the outside interval at the end is legitimate by independence. No fixed ratio is assumed on the exterior return itself; only its signed cost is used.

Discard any tile containing an exceptional term on its chosen maximizing route, at most O_R(log d) tiles. Over remaining tiles the sum of full true maxima b_i is <=C1 d by (8). For any fixed upper cap H0, at most C1 d/H0 of these tiles have b_i>H0. Discard those too (use the old spine there). Choose damage fraction first small relative to delta/K, then k as in section 5, then H0 so large that total removed tile length times 1+delta is a sufficiently small fraction of d. By (7) kept tiles have total guaranteed gain at least delta*d/2 after paying the bare uncovered edges, for all sufficiently large d. This uses the per-tile margin lower bound even if an omitted tile would have had an enormous actual maximum; no invalid truncation of a physical menu is used to assert the margin.

## 7. Reserve finitely many genuine unit changes and close the cycle

Every internal full spine vertex in the physical B has at least one off-P incidence, since P is a true geodesic and no nonconsecutive chord is possible. The original omitted-contact cost is o(d). Thus T_P>=d-1-o(d) in the represented trees, and Z=o(d). Section 4 gives a linear bank of disjoint bounded-span unit changes of bounded actual price, with private open supports.

Select H0 such changes (H0 fixed after k). Their enlarged spine spans are disjoint, and each change traverses at most four actual logical tree edges. Discard any used tile meeting the corresponding spine spans or containing a retained tree piece meeting one of those short logical supports. Each support meets only a bounded number of retained pieces, including if it passes across a deleted slot; each retained piece is assigned to at most one used tile. Physical interiors of other slots are private. Consequently only O(H0) further fixed-size tiles are lost, and the total change in the previous gain estimate is bounded independently of d. Along each reserved subspan take the actual adjacent pair instead of the unchanged spine. Their sum fills a full interval of width >=H0. All other omitted portions use the old spine.

For each kept tile choose its two **actual extrema** k,b_i; their difference <=H0. These two-point menus add in full to the reserve interval by overlap or abutment. They are alternatives in fixed actual connected tile graphs, disjoint from the reserve supports and other tile interiors. Substitution therefore gives an actual full terminal interval in B whose excess is the sum of the reserved gains, the kept tile gains, and the negative ordinary bare lengths. The reserve price and additional tile losses are bounded constants, so for sufficiently large d the excess is still >=delta*d/3. Adding the independent outside return subtracts sigma<=delta*d/4. This is a real cycle interval of positive excess, and contains a dyadic. Contradiction.

**Structural consequence.** In this fixed-R smaller-ordinary-slot setting and with a cheap compatible return, no sequence of arbitrarily long central geodesics can have tree-decomposable exteriors covering all but o(d) spine sites with only o(d) formal/deficient marks in those trees. There must be substantial non-tree contact, substantial damage, or a failure of the named comparison hypotheses. This addresses one real branch of the cheap-return alternative of Pass 394. It does **not** yet show sparse marks in the selected gap-source block, or exclude its sparse-access/expensive-route alternative; arbitrary relative ratios are not assumed bounded in the unrestricted problem.

## 8. Controls and limitations

Run `node Pass395Control.js` and compare `Pass395Control.json`. Independent synthetic checks cover bounded-deficit two-overlap and one-center arithmetic (including deliberate repeated-endpoint and two-scale configurations), the colored leaf ledger, maximal tree-site matchings, shifted interval deletion, and bounded reserve/deficit arithmetic. They do not model the existence of an actual least obstruction or provide a Lean proof. The former random pair fixtures gave no admissible simultaneous bins; the targeted exact two-scale fixtures and multiplicity counterexamples are recorded separately rather than reported as random successes.

Next: use the new tree partition and cheap-return contradiction to charge **genuine central-component contact mass** or inherited inaccessible marks in the far block. The sparse-access theorem gives only a small ordinary Menger separator in a bounded-volume collar, and does not yet make those hidden marks sparse. A correct transfer must track full physical stars, including lost directions, and deal with the remaining central blocks without treating them as ordinary two-ports. Neither a hard unrestricted vertex ceiling nor a counterexample is established.
