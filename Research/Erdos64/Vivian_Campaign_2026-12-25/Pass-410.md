# Pass 410 — price-free connector packing and weighted packed-parent spacing

29 December 2026 UTC. This strengthens the full-packing approach of [Pass 408's addendum](Pass-408-Addendum.md) and [Pass 409](Pass-409.md) in two independent ways. First, a private connector bank with distinct contacts on a maximum cycle packing has an absolute bound in terms of the **number of packed cycles alone**, regardless of their physical phases, logical lengths, marks, or connector prices. The proof counts cycle rank in a real subcubic subgraph and applies the elementary disjoint-cycle estimate of Pass 405. It gives a price-free endpoint cover for the remaining high-high boundary paths. Second, the high-minimal packing exchange rule extends to returns through free high anchors: the number of old high anchors on a parent imposes a lower bound on the new high-anchor count and logical return length. A weighted tree spacing estimate depends on the number of **free high vertices**, rather than on the entire low forest order. These are genuine parameter reductions, not an unrestricted bound on the number of packed cycles or high hubs.

## 1. The price-free connector-bank rank bound

Work in the actual finite opened logical graph G. The graph is simple; vertex-disjoint logical cycles expand to true physical cycles through independent private slots. In this section only we use maximum-cardinality disjoint logical cycle packing, with no high-count or phase tie-break required.

Write R(q) for the largest nonnegative integer mu satisfying

    mu <= q K(mu),
    K(mu)=2 ceil(log_2(2mu+1))+2.

Take R(0)=0. It is finite. For example R(1)=12 and R(2)=32. Recall [Pass 405, Section 6](Pass-405.md#6-the-low-rank-escape-is-a-private-bank-of-actual-cycles): any graph of maximum degree three and cycle rank mu has at least ceil(mu/K(mu)) vertex-disjoint genuine cycles. This result uses the actual lifted degree-two paths of the cubic kernel, not artificial cycles in contracted price records.

Here is an explicit coarse majorant for R(q) when q>=1:

    R(q) < T(q)=32q(1+ceil(log_2(q+1))).                  (1)

Indeed put L=ceil log_2(q+1) and U=T(q). Then ceil log_2(2U+1)<=2L+7 and K(U)<=4L+16. If mu>=U, take t>=0 with 2^t U<=mu<2^(t+1)U. It follows K(mu)<=4L+18+2t, whereas mu/q>=32(L+1)2^t>4L+18+2t. Thus mu cannot satisfy the defining inequality. The finite maximum can be checked by enumerating through U for a specified q; no monotonicity of mu/K(mu) at the dyadic jumps is assumed.

Let C_1,...,C_q be any q selected cycles from a maximum-cardinality disjoint cycle packing of G. Take a bank of m actual simple connector paths between distinct contacts on these cycles, including returns to two contacts of one cycle, subject to the following exact support conditions:

* their open interiors miss the entire original packing and one another;
* they are edge-disjoint and every packed contact is used by at most one selected path;
* they have no additional visits to the selected cycle nodes.

Form the real logical subgraph J consisting of the q full parent cycles and the m paths. We do NOT contract a parent or a path to a fake edge. All cycle nodes in J have degree at most three, and all open connector vertices have degree two. Thus J is subcubic even when a vertex has enormous original logical degree. Starting with the cycles, every connector contributes one to |E|-|V| because a true path of ell edges introduces ell-1 new internal vertices. With c_J the number of components of J,

    mu(J)=m+c_J.

Any vertex-disjoint cycles in J avoid all originally packed cycles not among the q parents. More than q such cycles would enlarge the full original maximum packing, impossible. Therefore mu(J)<=R(q). In particular

    m <= R(q)-c_J <=R(q)-1,    q>=1.                      (2)

For q=0 there is no such bank. This is independent of the original degree bound, actual weak margins, phases, mark counts, physical prices, and logical lengths of the connectors. It is solely an actual support and maximum-packing restriction. For a **single arbitrary packed parent**, at most eleven private return ears with distinct contacts can coexist in such a bank, even when the parent has no high anchors or has small phase. For two parents the corresponding total count is at most 31. The q log q dependence in (1) cannot by itself be replaced by a constant linear factor without another argument; prior mixed-phase results remain valuable there.

## 2. Allowing extra free high labels with degree cap three

The same certificate permits s distinct free high labels outside the entire packing as additional nodes, initially isolated. Select actual connector paths whose ends lie on the q parent cycles or these s labels, with no open support meeting another path, any packed cycle, or any named label. Require at most one selected connector incidence at each packed contact and at most three at each free label. Simple loops at a label count as two incidences if used. The union J of the real cycles, labels and paths is again subcubic. Its rank is

    mu(J)=m-s+c_J.

It still cannot contain more than q disjoint cycles, since all unselected original packed cycles are disjoint from the constructed support. Thus

    m <= s+R(q).                                          (3)

No change to R(q) is needed when s>0. For q=0 the actual full complement is a forest, consistent with the sharper acyclic bound m<=s-c_J. Unused isolated labels can be omitted. The degree-three constraint concerns the selected physical support only; it does not assert a degree bound on the full atom.

There is a variant for the high-minimal maximum packing of Pass 409. Choose g packed high-containing parents and a set U of their high vertices containing at least one high vertex from each of these parents. Let there be s free high labels in a selected bank as above, every connector interior low and satisfying the stated support constraints. Suppose |U|>s. Delete U from the parent cycles and discard connectors incident to U (at most |U|). Because high anchors are independent, the remaining parent fragments form exactly |U| disjoint paths or singletons, including possible empty selection of connectors. The real remaining subgraph has maximum degree three and cycle rank at least m'-|U|-s, where m' is the number of retained connectors. It cannot contain g vertex-disjoint cycles: replacing the g parents by those cycles would omit at least |U| old high sites and add at most s free high sites, decreasing the high count of the maximum packing. More than g cycles are forbidden by cardinality. Therefore

    m <=2|U|+s+R(g-1).                                   (4)

This optional bound is useful only for an actual choice of U and genuine private paths. It does not imply that every free high must be removed or that all parent slots are disjoint after a shared endpoint is duplicated.

## 3. Endpoint covers of actual packed-high boundary paths

Choose a maximum full packing as in Pass 409, retaining the high-count tie-break. Let g be the number of packed cycles containing at least one high anchor, H_f the free high labels (outside the packing). Consider a bank of actual high-to-high paths through the complementary low forest F_0, with pairwise disjoint low interiors and distinct edge supports; all named high vertices may have many incidences in the bank. Exclude the closed paths temporarily. Choose a maximal subbank subject to at most one used incidence at each packed high vertex and at most three at each free high vertex. Its paths meet only the g high-containing parents and the used free labels, outside the original packing in their interiors. In (3) take q=g, s<=h_f=|H_f|. The selected count m_0 is at most h_f+R(g). Every unselected nonclosed connector has a saturated endpoint among those of the selected subbank, by maximality. Thus its endpoints meet a set of at most 2(h_f+R(g)) actual high anchors. This is a coverage statement about the actual path supports; it is not a cap on the degrees of those covering anchors.

A genuine closed connector through a free high label, otherwise lying in F_0, is impossible since the full complement is a forest. A closed connector through a packed high v can only occur on a parent with exactly one high anchor under the high-minimal selection (Pass 409). Even without that tie-break, if two distinct packed high vertices of the same parent have closed paths with the stated private interiors, the corresponding cycles are disjoint and would replace that one parent by two. So at most g labels can carry closed connectors in the whole bank. Add those labels to the cover. We have proved:

    all but <=h_f+R(g) of the high-high paths
    meet a genuine high label set of size <=2(h_f+R(g))+g.

For bank paths with **both ends packed high**, the same proof takes s=0 and gives all but R(g) paths incident to at most 2R(g)+g high labels. This controls paths of any logical length and price rather than only a short-near-cycle rank or short-circuit endpoint cover. It is most useful when the number of high-containing parents is small relative to the high population. A cover of many paths at one vertex does not license counting those paths as mutually vertex-disjoint.

There is another contact cover on a fixed pair of distinct packed parents C,D, at least one of which contains a high anchor. Take actual low-interior connectors between their contact sites, with private interiors outside the full packing. If they use distinct contacts at both parents, at most ten such connectors can exist. To see this, choose one high v of C and omit the connector touching v if there is one. If originally there were at least eleven connectors, ten remain. List their contacts in the linear order on C-v, and list the corresponding contacts in any fixed linear cut order on D. The elementary increasing/decreasing subsequence lemma gives four connectors whose contacts are monotone on both cycles (a permutation with no monotone subsequence of length four has at most 3*3=9 elements). Pair the first two and the last two in their C-v order. On each parent use the two disjoint linear arcs joining the paired contacts, not the wrapping arc. These choices yield two genuine disjoint cycles, omitting v, meeting no other packed cycle, and adding no high interior sites. Replacing C and D by the two cycles contradicts the high-count tie-break. Therefore a maximal distinct-contact subbank of any connector family on this fixed pair has size <=10, and its <=20 contact vertices cover all remaining connectors on that pair. If neither parent contains a high anchor, the universal rank bound (2) still gives <=31 distinct-contact paths on the pair. This high-minimal exchange has no phase or mark hypothesis.

## 4. Higher high-anchor counts force long or high-rich return paths

The following strengthens Section 1 of Pass 409, still using a maximum packing minimizing its high count before other tie-breaks. Let a packed parent C contain r_C=r high anchors. Take any genuine ear between distinct contacts x,y on C, with open interior outside the FULL packing; the interior may now contain free high vertices. Let t be the count of such new high interior sites, and let epsilon be the number (0,1 or 2) of high endpoints among x,y.

The two arcs of C have high counts adding to r+epsilon, since their endpoints are counted twice. The lower-count arc has at most floor((r+epsilon)/2) highs. Its union with the ear is an actual simple cycle meeting no other packed cycle. The high-count tie-break then implies

    r <= floor((r+epsilon)/2)+t,
    hence r <= 2t+epsilon.                                (5)

Every interior high of the logical ear consumes two incident path edges and every high endpoint one. These edges are all distinct since high anchors in the opened atom are independent (Pass 364). Thus for its logical length ell,

    ell >= 2t+epsilon >= r.                               (6)

For a genuine closed cycle returning to one site on C, otherwise missing the packing, its high count must be at least r; high independence on a cycle then gives logical length at least 2r. These restrictions do not require choosing the high-containing-length tie-break of the Pass 409 addendum. They apply under the original phase-first choice after minimizing high count and are distinct from the length-first bound ell>=|C|/2.

For example two private paths from one free high label to contacts of a packed parent, with low interiors outside the full packing, join to an ear with t=1. They are forbidden if r>=5, whatever the contacts and physical path prices. If both paths end at the same packed site, the resulting closed cycle has at most two highs, which is forbidden if r>=3. This controls arbitrary high-free access to high-rich parents before paying a weighted incidence count. For r>=5 a single free high label supplies at most one such path to that parent.

## 5. High-weighted spacing in the full complementary forest

This sharpens the tree-spacing alternative in the Pass 409 addendum when a parent has many high anchors. Use the full complementary forest (including its free high sites), with s free highs in total and c components. On an edge of this forest put length one if it touches a free high vertex, and zero otherwise. No forest edge has two high ends, because high anchors are independent. The induced weighted tree pseudometric obeys the triangle inequality; zero-weight subtrees cause no problem for disjointness of separated balls.

For a fixed packed parent C with r>=7 highs, consider its actual boundary edges to vertices of this full forest. In any single tree component take two different boundary tokens to C. Their unique tree path, together with the two real boundary edges, is a return ear if the parent contacts differ, and a closed return when they agree. In the former case (5) forces the number t of free high vertices on that tree path to be at least m=ceil((r-2)/2). In the latter case the contact can supply at most one old high to the new cycle, so t>=r-1>=m. In particular the attachment vertices of the two tokens in the tree are distinct (coincidence would supply at most one free high). The weighted distance between them is

    2t - (#high attachment endpoints) >=2m-2.

Put rho=m-2>=1. Weighted vertex balls of radius rho about these attachment sites are pairwise disjoint, since 2rho<2m-2. In any component with at least two tokens every ball contains at least ceil(rho/2) free high vertices: follow the unique tree path to another token site to weighted distance rho, which is possible since weights are integers 0 or 1 and the total distance is larger. Each of its rho positive-weight edges has a high endpoint in this prefix, and one high site accounts for at most two of these edges. All such high sites are in the ball.

Pay singleton-token components by one each. The number of actual boundary edges from this one parent to the full forest is therefore at most

    c + s / ceil((ceil((r-2)/2)-2)/2).                      (7)

For r>=3 we also have the unweighted version: distinct attachment sites in a multiple-token component have tree distance at least r-2 by (6) (and the stronger closed-return length), so ordinary balls of radius floor((r-3)/2) give

    c + f_all / (floor((r-3)/2)+1),

where f_all is the number of all forest vertices. Equation (7) is potentially much sharper in an atom with few free high sites and enormous low trees. For a particular packed high v of this parent, repeated tokens at v always make a closed return; t>=r-1, so the weighted bound per v uses rho=r-3 and denominator ceil((r-3)/2), for r>=4.

These are per-parent and per-hub counts. Balls for different packed parents or different hubs need not be disjoint; do not sum the numerators over parents as though they were. Direct edges between packed parents are not forest tokens. This is a new high-mass-dependent constraint on the packed-high surplus, not a cap on that entire surplus.

## 6. A rank-free residual forest inequality without phase or mark thresholds

Use any maximum full cycle packing of q parents in the logically opened atom, with h_f free high vertices and f low sites outside the full packing. As in [Pass 408's full-packing addendum](Pass-408-Addendum.md), the full complement is a forest, and F_0 (the free low induced forest) has c components. Attach a token to F_0 for every actual incident edge to a packed site or free high. If d<=6 is the original marker degree deficit, the token count is f+2c-d. Root the subcubic token trees and pair bottom-up, sending at most one unpaired token per edge. At the root pair two from at most three. This gives at least (f+c-d)/2>=(f-6)/2 actual private paths: their low interiors are mutually disjoint, and no endpoint is in F_0. Loops are allowed in this pairing; free-high loops are impossible in the full complement. For the following bounds there is no need to discard long paths or bare triangle loops.

Let I_H be the number of boundary token incidences from F_0 to **any high anchor** (free or packed). Every paired path which does not join two packed low vertices uses a high token; there are at most I_H such paths. The remaining paths join distinct packed low contacts (one surplus incidence per site), including returns. Thus (2) bounds their number by R(q). In particular

    f <= 2R(q)+2I_H+6.                                    (8)

This is an entirely rank-free bound in terms of packing cardinality and actual high boundary incidence. It does not require phase, mark budget, signed-cost cap, or maximum physical connector price.

One can additionally restrict the high anchors that absorb the uncounted paths. Set aside all loops: their endpoints are packed highs and at most one distinct loop label per high-containing parent is possible by the cardinality exchange used in Section 3. Let g be that count of high-containing parents. From the nonclosed paired paths choose a maximal subbank with at most one path at each packed contact and at most three at each free high. Its count is at most h_f+R(q) by (3). Every unselected path hits a saturated endpoint. A packed low site cannot be shared by a selected and an unselected private path, because it has just one surplus logical incidence; thus the relevant saturated endpoints are only high anchors. Including the loop labels, we obtain a high label set S with

    |S| <=2(h_f+R(q))+g,

such that every unselected paired path meets S. All these paths use distinct actual boundary tokens, so if I_S is the number of edges F_0 to S then

    f <=2(h_f+R(q)+I_S)+6.                                (9)

If the high count on the packing or the maximum packing cardinality remains small, (9) localizes the entire large residual forest to a small set of actual high anchors, not to an unbounded independent rank term. This is complementary to the stronger signed-incidence bounds of Pass 408/409 when many parents are large-phase and marks are bounded. Neither (8) nor (9) bounds I_H or I_S without another structural comparison.

For a separate quick global check, write S_ex=sum_{v in H}(deg_G(v)-3) of the original atom. Its original edge count is (3n+S_ex-d)/2, d<=6. Delete S_ex surplus edges at the high vertices, possible independently since H is independent, to obtain a subcubic actual subgraph J spanning n sites. Its cycle rank is at least (n-S_ex-6)/2, and J has at most the original maximum packing cardinality q. Hence

    n <= S_ex+2R(q)+6.                                    (10)

This offers no bound if S_ex is near n, but identifies the exact surplus-versus-packing quantity in a completely phase-free form.

## 7. What remains

The main gain is that one need not take increasingly elaborate physical interval sums just to bound a genuine bank of private distinct-contact connectors: the **packing cardinality alone** supplies (1)–(3), even on short-phase or highly marked parents, and high-rich parent returns consume new high anchors by (5). Repeated contacts at a high anchor still require control by actual high surplus, per-parent weighted distances, or a finite comparison. The maximum packing cardinality q itself remains unbounded, and there is no reason yet that the two terms q log q and high incidence cannot simultaneously grow in a least failure. The new rank-free inequalities isolate this obstruction rather than declare a conditional bound absolute.

[Pass410Control.js](Pass410Control.js) and [receipt](Pass410Control.json) check explicit rank thresholds, exact small graph packing ranks, connector rank identities, the high-incidence ear inequality, weighted-tree ball separation, ordered-contact subsequences and maximal-matching covers. They are independent finite arithmetic and graph controls, not a physical avoiding-graph census or a new Lean proof. Latest branch heads unchanged at start (Mabel 109dba4, Eastern 55ced8d, Clarence 83e9975). **No unrestricted logical circumference or vertex ceiling has been established.**
