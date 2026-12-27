# Pooled signed growth for arbitrary true-slot contacts

This removes the exceptional-incidence condition in [slot signed](slot_signed.md) and allows a family of disjoint systems sharing a label set. The new ingredient is [the exact two-site bound](exact_two_sites.md). The statement uses the previous written descent, ladder, projection, arithmetic and comparison inputs. The pooling is important when the total number of exterior sites is much greater than a typical terminal price.

## Statement

Use the fixed true-slot data \(J_0,\delta_0\) of [slot signed](slot_signed.md#scope), the growing convention with all finite one-defect comparisons, and a common physical dyadic-free realization. In particular every simple logical circuit has maximum price at most \(L_0\) times its length, \(L_0=J_0(1+1/\delta_0)\). Take h logically connected, mutually vertex-disjoint sections with two specified distinct terminals in each, retaining whole slots. The same 3-connected logical host supplies full incidences at internal sites except at a total of u marked sites and except for actual slots to a set Y of exterior sites. The sections, including their marked sites and terminals, miss Y. All slots are private outside their incident logical sites. Y can be shared with arbitrary multiplicity.

In section i let \(E_i\) be the set of all physical terminal passage lengths and put \(d_i=\min E_i,\ b_i=\max E_i\). Use
\[
 \Phi_i=|(3E_i-E_i)\cap[2d_i,2b_i]|-1 .
\]
Take \(M\ge10\) bounding the \(b_i\) and two plus the length in **logical steps** of every simple path in a section. Write \(L=\log_2(2M)\). There is no requirement that M dominate \(|Y|,h\) or u. Then
\[
           \sum_i d_i =
           O_{J_0,\delta_0}\left((h+u+|Y|+\sum_i\Phi_i)L^{203}\right).     \tag{1}
\]
In particular one can replace \(\Phi_i\) by \(2(b_i-d_i)\). No assumption placing Y on one other rail or completing its own turns is made.

## Payments in disjoint sections

For any set S of actual logical labels, openings with disjoint interiors missing S between distinct members of S cost \(O(|S|L)\) when the logical lengths are at most \(M+2\). Each is a duplicate of price two or a path of power price. Indeed prices above \(L_0\) times their respective logical lengths give a forest on S by the simple-cycle mean, also for a pair of parallel paths. At each other power the projection is simple by doubling and dyadic-free by lifting. This is [the expensive-path exception](slot_signed.md#opening-costs-and-final-constant-length-with-actual-labels). Each interior or pole in a payment below is an actual logical site or a whole slot. A selected opening obtained by identifying labels uses the merged site only once, and a repeated original endpoint would have given a physical cycle or a physical duplicate. No price bound on an isolated slot to a label is required.

Perform the signed descent on the systems separately, keeping their label identities for these shared payments. Use \(j_i=\Phi_i+|E_i|-1\le2\Phi_i\) from [the potential](truncated_potential.md), and \(j=\sum_i j_i\). Use precisely [the logical cut and stop rules](slot_signed.md#transfer-through-the-signed-descent), with **no** marks introduced merely because a nonbare slot touches a label. In particular the direct terminal-edge stop pays for its actual shortest route. A terminal edge slot of maximum above the fixed cap gives at least \(\delta_0 p\) choices if its maximum is p. All replacement sites at a positive stop are marked. Such marked physical routes may stand for bare paths in the final combinatorial reassembly. No unmarked interior slot in an exact through subnetwork is nonbare, by substitution. All original vertices and incidences used for projection remain literal in a wholly unmarked interior, including at a genuine marked contact.

The potential inequalities, with maximum-total physical rails and a logical separator using the realized rungs, give \(O(h+j)\) runs, at most \(46j\) new internal marks and labels, and \(O(jL^{200})\) marked sites at stops. A paid step charges its decrease, a positive branching uses the bound on the number of positive leaves, and each original section contributes one root. See [the descent calculation](exterior_potential.md#descent-and-charges). We give a pooled proof of the lookahead, since using a separate cardinality bound on Y at every node could change the logarithm.

## A frontier with arbitrary label cardinality

In each section attempt the lookahead of [exterior potential](exterior_potential.md#reaching-a-clean-node-and-forcing-a-unit-edge), with a depth of \(\lceil30L\rceil\) free choices. At the **first** run in a section for which it is impossible to reach a clean node or the end of the run by then, set that section aside. Stop its descent at that point. Use only one such obstruction per section. Say a sections were set aside. Each gives at least \(2^{30L}\) frontier nodes, with disjoint interiors avoiding all frontier poles. These facts are unchanged by arbitrary labels. A free branch is open-connected, with no direct terminal edge, so at least one pole moves on each step to another free node. Different initial sections are disjoint.

Let S contain Y and every new label needed by these frontiers. Within a section these current labels miss all the frontier bodies and poles. Across the selected frontiers the total new bill, and the bill for initial and new internal marks, are \(O(u+aM)\), since \(j_i\le3M\). Omit the nodes with an internal mark at this cost. Every remaining node fails the common fold of its internal incidences to S or would be clean. Its two open branches both see S from their interiors by 3-connectivity of the host. There are other sites beyond either pair of poles, in particular in the opposite branch.

1. Take a maximal subfamily of vertex-disjoint nodes. The failed folds give openings on S. Mark both poles of each selected node, costing \(O(|S|L)\). Every remaining node now has a marked pole, since distinct frontier interiors never meet and no interior contains a frontier pole.
2. Among the nodes with just one marked pole take one for each distinct unmarked pole. Fold the marked pole into S. The other pole has degree at least two and the apex at least three, with full degrees elsewhere, so this gives an opening by the one-defect test. These openings have disjoint interiors off S and the marked poles. Mark the other poles at total cost \(O(|S|L^2)\).
3. Now fold **both** poles with S at every remaining node, using only its own internal incidences and connections to the poles. No direct terminal edge exists. The apex can be the only low site and has at least two incidences unless the fold already duplicates. The openings are private outside this last label set, since all frontier poles are labels. This costs \(O(|S|L^3)\) nodes.

If a marked site is needed as a pole in this argument it is still an actual site of the current task. The projections here precede the reassembly. Thus
\[
                  a\,2^{30L}=O((u+|Y|+aM)L^3).
\]
For large M absorb the term in a on the right. The total contribution \(\sum d_i\) of the set-aside sections is at most \(aM=O((u+|Y|)L^3)\). Bounded M is immediate in (1) from \(hM\).

## All clean runs now admit the window argument

In each surviving section continue exactly as in the [returned-price ladder](exterior_potential.md). Let R denote its returned price, and f the number of its free choices. After a clean node the common fold persists throughout its run. At a free choice with another free descendant both poles have degree two on that side by the three-apex-incidence comparison. Thus both poles move in the nested choice. Keep the guarded pieces and D,E chains of that proof. The **constant** connections between successive choices within a clean run are bare in their through cores. Every unmarked hanging component that supplies a bivalent has two real exterior labels by logical 3-connectivity or is a direct slot. Consequently [the exact bound](exact_two_sites.md) gives a fixed upper bound C for each of these through lengths, whether or not the connection is a path.

Use [the windows of 43 rungs](window_gcd.md#windows-in-the-actual-ladder) and their gain gcd g. The use of the first common fold even across paid cuts is justified by [the two earlier guard rungs](window_gcd.md#access-to-the-common-apex). No new exceptional marks have to be explained. The ordinary cut-related marks and new labels have precisely the recorded exit to an earlier discarded rail, which the two guards exclude inside the kept links and rungs. Both the positive lower movement and the bounded upper movement required in a window hold.

* At \(g=1\) use the cap closure in the common fold. The socket and price checks for true slots are [the lifted-rung checks](slot_signed.md#transfer-through-the-signed-descent). In particular the needed \(O(L)\) dyadic choices are counted by closing the selected arm through another rung before bounding its price. The same true-slot mean applies on a circuit of a successful fold, since its actual independent passage intervals cannot contain a dyadic there. No bound depending on the number of unvisited labels is involved.
* When \(g>1\) and the two-part q is at most four, use [the unit-when-possible policy](window_gcd.md#the-low-2-adic-cases). If the chosen nonunit movements lack an exceptional V, the two outgoing alternatives there also lack one. The unexceptional three-neighbor and short-connection tests in [slot signed](slot_signed.md) then give the stated contradiction. This is a local use of the earlier tests in the absence of exceptional V's, without any mark charge. A chosen exceptional V has bounded cost and a power at least four.
* When \(q\ge8\), all central left lengths are multiples of q. A pure path of length at least eight has no W of lead at most one. A nonpath has no such W anywhere by [the two-site comparison](exact_two_sites.md#elimination-throughout-the-core). Thus **all** its strict bivalents have bounded maxima in terms of the fixed data. The [high-divisibility count](window_gcd.md#a-high-divisibility-case-without-giant-nested-hangings) applies with zero exceptional bivalents. The unused-alternative merger there is valid with only one apex incidence per decorated site, as verified in [exact two sites](exact_two_sites.md). It gives a bounded power at least q in the required window.

The grid and closing selection of [window gcd](window_gcd.md) therefore have no remaining high-gcd exception. The summation in [exterior potential](exterior_potential.md#summation-and-consequence) gives, per surviving section,
\[
                    f=O((1+j_i)L)+O(R/L^{11}).
\]
The constants are uniform at the fixed data. The finite comparison pole needed for unbounded ladders can be fixed once on a contrary sequence with such ladders. It need not be chosen separately at every rank or label.
## Reassembly without a three-edge cap

Pool all surviving systems. Put \(R_*=\sum R_i\) for their total returned price. There are
\[
 h_0=O(h+u+jL^{200}+\sum f_i)
\]
initial marks at reassembly, including the terminals and poles required by the descent. Transfer a mark in an off-core component to its attachment and omit that component. There are at most \(|Y|+46j\) labels in the common bill. At an unmarked bivalent choose either a direct slot or a whole remaining private off-core component with its exits. The latter sees at least two genuine exterior labels by the same full-star test. A component containing no other outside sites beyond its one joint and one exterior label cannot occur away from a terminal or mark. If a chosen decoration already fails its fold, mark the base by the opening count. All retained individual decorations now fold successfully.

Write S for the current labels. Use the binary grouping of series lists in [the marking argument](paired_gcd.md#passing-from-clean-pieces-to-k), balanced by the **number of constituents**, leaving parallel alternatives ungrouped. This is the exact series-parallel decomposition of the returned terminal core, made of unit edges including the marked replacement paths. Call an expansion large if its common length exceeds a fixed \(H\ge5\) at least the clean bound of [exact two sites](exact_two_sites.md). A minimal large expansion has length at most \(2H\). Indeed it is a binary series node since all alternatives of a parallel node have the very same length, and it has two children of length at most H. Its interior contains at least three bivalents if it is a pure path or a nonpath. In the latter case each alternative of any deepest parallel part already supplies at least two. The internal bivalents are genuine in the entire returned core.

Minimal large expansions are incomparable and can meet only at their poles. If such an expansion has no internal mark, its interior and both poles are original logical sites. Any path through an artificially inserted stop vertex is on a marked replacement, with both boundary sites marked as well. A long expansion could not include it without an internal mark. An edge of a replacement with both poles marked and no interior would be the direct terminal edge of that expansion, incompatible with its large constant length. Thus projections from the expansions used next are legitimate whole-slot projections.

* Among the minimal large expansions with neither interior nor pole marks, select a maximal vertex-disjoint list. Each fails the joint S fold by the clean bound. Mark its two poles, costing \(O(|S|L)\).
* Among those still missing an interior mark but with only one marked pole, take one per distinct other pole. Fold the marked pole with S, using the interior decorations. The apex has at least three incidences. Prune the other pole if it is a leaf, leaving at most one bivalent. This forces an opening on S and the marked poles. Its cost for all such other poles is \(O((h_0+|S|)L^2)\) by the same disjointness check as at the frontier.

Every large expansion with no internal mark now has both poles marked. In fact it has length at most \(2H\). Take any minimal large descendant. Its two marked poles cannot be interior sites of the original expansion, so the descendant has the same poles and the same length. Thus every expansion having no internal mark costs at most \(2H\) in returned length. Put \(h_1=O((h_0+|S|)L^2)\) for the resulting total mark count.

Retain a chosen route in each returned core, stopping immediately at expansions with no internal marks. At a series node retain both children. At a parallel node retain one child with the fewest **internal** marks. An expansion with positive mark count passes at most its count to the two series children together and at most half its count to the chosen parallel child. At depth d in the number of such parallel steps, the initial mass for maximal consecutive series stretches is at most \(h_1/2^d\). Between parallel steps the balanced binary series depth is \(O(L)\), since any list has at most M unit or longer constituents. Thus summing the mark masses bounds the number of retained positive nodes by \(O(h_1 L)\), even if one route passes through many distinct series lists. There are at most \(O(h+h_1 L)\) leaves of this selection. Each costs at most \(2H\), giving
\[
 \begin{split}
 R_*&=O((h+u+|Y|+jL^{200}+\sum f_i)L^3)\\
    &=O((h+u+|Y|+j)L^{203})+O(R_*/L^8).
 \end{split}
\]
Absorb the last term for large M, add the previously set-aside sections, and use \(d_i\le R_i\) and \(j\le2\sum\Phi_i\). This proves (1).

## A scale consequence

For example let the scale be P with \(\lambda=\log_2(2P)\) and \(\log M=O(\lambda^3)\). Let each terminal minimum be at least \(P/\lambda^{100}\) and each width at most \(O(P/\lambda^{1000})\). Then (1) implies
\[
                    h=O((u+|Y|)\lambda^{709}/P).
\]
The right hand side is summable over the dyadic tail even with an additional fixed power of \(\lambda\), when \(u+|Y|=O(m)\) in every scale class. The order of an individual donor is not part of this estimate. A required logical path cap must still be checked. In a bare block with terminal maximum at most \(O(P)\), two links bound circumference by \(O(P)\), so a simple internal path is \(O(P^2)\) by the vine bound. At a successful attached component with maximum at most Q the block description in [true slot partner](true_slot_partner.md) gives \(O(1+Q^2)\) logical steps per simple path. Each path in the union enters such pendants only at its ends. Direct label slots are external. Thus \(\log Q=O(\lambda^3)\) suffices in that setting.

This applies to a near-neutral return through a large block only if the prices used really include **all** terminal paths in the block. A large maximum paid mostly by an earlier stem, an uncontrolled largest child, or the restriction to the two centered accesses alone does not give those scale hypotheses.

The [finite control](check_pooled_slot_growth.py) checks the two pole-marking rounds on all frontier incidence graphs over six vertices and the bounded-length stopping and mass accounting in a thousand synthetic balanced expression trees. These controls do not assert realizability of the expressions or test the signed descent. [Receipt](check_pooled_slot_growth.txt).
