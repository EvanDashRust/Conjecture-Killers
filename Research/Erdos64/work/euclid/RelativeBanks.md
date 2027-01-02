# Terminal parity pays for a whole frontier of inherited banks

2 January 2027 UTC. The finite mechanism is an edge-counting lemma for parity at ordinary sites. Its use with the exterior theorem is conditional on the same named inputs as [ExteriorBill](ExteriorBill.md) and [ExteriorNames](ExteriorNames.md). An actual short exterior **length** is no longer needed. The cost of all preceding physical deletions is charged once at the frontier, with no multiplicity for shared labels. No intermediate region is treated as a new minimum.

## 1. A finite relative-cycle inequality

Take a finite undirected multigraph J with real weights on edges, and a set L of terminal sites. Parallel pairs and loops count as circuits. Call an edge eligible when it is on a circuit or on a simple path joining two different terminals. Assume

* every simple circuit has weight at most zero, and
* every simple path from x to y in L, \(x\ne y\), **without an internal terminal**, has weight at most \(f_{xy}\).

Let \(\Lambda\) be the maximum total weight of a forest on L, with edge weights \(f_{xy}\), allowing the empty forest. Then
\[
                \boxed{\sum_{e\ {\rm eligible}} w_e\le2\Lambda.}       \tag{1}
\]
In particular \(\Lambda\le(|L|-1)_+ F\) if all \(f_{xy}\le F\) and \(F\ge0\).

Choose a uniform binary edge set with even degree at each vertex outside L. The eligible edges are exactly its possible nonzero coordinates. Indeed first remove edge-disjoint simple circuits, until a forest remains. All remaining leaves are terminals, and pairing at every nonterminal decomposes its edges into simple paths between different terminals with no terminal internally. Conversely each indicated circuit or path is an allowed set. Each possible coordinate occurs with probability one half by toggling one fixed allowed set through it.

The paths just obtained project to a forest on L. A circuit of projected edges would expand to a nonempty closed trail in the remaining forest. Repeated terminal ends across paths do not invalidate this argument. The selected total is therefore at most \(\Lambda\). Take expectations. Equivalently, eligibility can be tested by identifying all of L for cycle-space membership **only**. The identified graph is never a physical price comparison.

For integral weights with strict path upper bounds, use \(f_{xy}-1\). If all path upper bounds are instead at most \(-g\), \(g>0\), and r terminals can have odd degree in an allowed set, the same proof gives total eligible weight at most \(-gr/2\). Each such terminal has odd degree with probability one half, each path accounts for two odd ends at most, and removing circuits preserves parity.

## 2. Actual signed interpretation

Let U be an open region of a simple dyadic-free graph. A terminal in L is an actual outside vertex. For each pair of different terminals x,y assume a genuine exterior interval \([l_{xy},u_{xy}]\) of simple paths with open part off U. These exterior paths may meet **other terminals**. Use
\[
                   f_{xy}=2l_{xy}-u_{xy}.
\]
A singleton path of cost c has \(f_{xy}=c\). An interval of nonnegative surplus has \(f_{xy}\le0\), even when each possible length is large.

Inside U with its actual L incidences, keep no edge wholly between L sites. Give a fixed edge weight −1. A private variable section between specified sites is an interval edge of weight equal to upper minus twice lower price. Use these weights only when a simple circuit or terminal-free-inside path lifts to independent variable choices on the actual indicated supports. Every circuit must have negative total. A terminal path must have total strictly below \(f_{xy}\), by inserting **one** exterior interval at those same ends. Otherwise the attainable integer interval of simple cycle lengths reaches twice its bottom. No path through an intervening terminal is charged as a single bank request.

Two forms of lifting are useful.

1. In a projected simple circuit or proper terminal path where intermediate projected sites have physical connectors, expand those fixed visits and retain repeated edges with multiplicity. Variable interiors must be private and miss those visits. If no other terminal is hidden inside the expansion, cycle removal reduces the path comparison to the **same** pair, and all discarded circuits are negative. This proves the individual hypotheses of (1). A physical closed trail may split into several cycles. Never test its summed length as though it were one.
2. When L sites can be hidden at frozen internal visits, expand the **entire selected edge set at once**, requiring simultaneous privacy. The degree is still even off L because any extra internal visit has even incidence contribution. First remove physical circuits and then split the remaining forest at every actual L site. This bounds the entire selected value by \(\Lambda\), with no matching of prescribed endpoint pairs across expansions. This second version is used below only with centers of degree at most three and disjoint variable sections across centers. It does not allow using several unrelated offers from a single owner.

A doubled fixed edge has negative value and needs no simple-cycle lift. A circuit using a variable edge must lift simply, in particular the variable support cannot duplicate an edge of another offered route. All these tests take place before any exterior is inserted. Different paths of the final forest are each tested separately, so their exterior intervals need not be mutually compatible.

**Negative control.** Two internal serial networks on 0,1 and 1,2 each have prices [5,11] from independent pairs \(\{1,2\},\{2,4\},\{2,5\}\). Their private exterior paths cost 4 and 12 respectively. The two local cycle lists are [9,15] and [17,23], besides the internal lengths 3,6,7. There is no dyadic cycle. The route 0-to-2 can cost 16 both internally and externally, giving a spurious 32 if the visit to 1 on both sides is ignored. This 41-site check in [check_relative.py](check_relative.py) is a geometric control, without the degree requirements of H.

## 3. Relative version of the exterior theorem

In the true minimum H take a strict ordinary test U with all its label incidences to L and no L-to-L edges. Keep the actual separate banks of §2. Let K be any physical subgraph of this test whose **every component meets L**. Add isolated L vertices if needed. Set \(Y=V(K)\), \(b=|E(K)|,\ r=|L|\). Select any full components of \(U-Y\), restoring all actual contacts in Y, with every proper pair in each selected component of ratio at most R. These are actual components of \(H-Y\). Use individual strict tests. Then
\[
            \boxed{\displaystyle
       \sum_Z\big(|L_Z|+M_Z(L_Z)\big)\ll_R 1+b+r+\Lambda.}              \tag{2}
\]
Only the old labels used by K or by selected children need to be counted. Discard unused isolated names before computing r and \(\Lambda\).

Here is the transfer audit. Set the size allowance in the two exterior notes to \(1+b+r+2\Lambda\). It covers the number of sites of Y because each component of K contains a terminal. The height cost, ordinary deletion weight, HubDescent rooted-count bound, bounded-power projection and quantitative cuttable decomposition use only that number, the marked and low counts and the signed charges specified below.

* Everywhere an exterior circuit payment is used on proper records, put the actual edges of K into the projection with charge −1. An edge between true Y names is eligible since its ends are connected after identifying L. Similarly, a center carrying at least two records to Y has all these edges eligible. For the retained-piece projections of the marked class and remote-site calculations, there can be at most one unpaid edge per additional node in total, since after identification K connects Y. This is the same bridge count as in the connected version. In checking a simple terminal path stop at every terminal of L, never identifying such sites to price the path.
* These records have no hidden L visit. They are either between actual Y names with open parts off Y or have intermediate connections inside a retained ordinary piece. A fixed path in K is represented by its individual edges. The same vertex or block joint may occur in distinct tests only with frozen visits. The first form of §2 therefore gives (1), replacing the previous exterior cost by at most \(b+2\Lambda\) in each of the fixed number of payments. This includes the positive-arm and large-window estimates. The bounded-depth proof has fixed depth at this use. An unbounded number of independent payments is not charged to this one budget.
* In [PassageBill §§5–6](PassageBill.md) keep the fixed networks as **actual edges**, even when they pass labels internally. A panel can have an extra frozen internal visit at a portal. In a uniform relative edge set every abstract panel center has even degree and at most three spokes. Thus it takes at most one transition in the whole sample. Choose its promised frozen route once. All variable sections across used centers are simultaneously private. Apply the second form of §2 to the expanded sample. In particular the possible additional visits to L remain visible when the forest is split. Each spoke is still eligible, since after identifying L there is a connection avoiding that star center along the other directions of the original active tree and K. The expected distance payment is again at least one fourth of the sum of the portal diameters. The right side of (8) there now pays b fixed edges and at most \(\Lambda\) additional value plus the previously specified errors.
* The final connected network inside **each owner with its labels** used to upper-bound its numerical tree cost does not include K. It is unaffected by the change of exterior. The actual variable-support intersections and small-error absorptions are exactly those of the earlier notes. First get the active bound with the extra number of active names and then use [ExteriorNames](ExteriorNames.md), whose own name count does not depend on the active bound.

This proves (2) conditionally on the preceding comparisons. The root components of K need not be joined by mutually compatible paths in the old bank. Its virtual connectivity is only the linear parity constraint.

## 4. Removing the number of old names from the price

Suppose additionally that every old proper price in U is at least D and every exterior debt \(f_{xy}\le F\), \(F\ge0\). Fix R first. There are constants \(c_R>0,\ D_R\) such that when \(D\ge D_R,\ F\le c_R D\),
\[
               \boxed{\sum_Z (|L_Z|+M_Z(L_Z))=O_R(b).}                 \tag{3}
\]
This includes a disconnected K and costs no factor for the number of old names.

For the count only, insert the numerical tree on the labels of each selected child into K, giving each inserted edge its actual proper minimum price. Use every actual node of K, keeping edge multiplicity. Each connected component of the resulting network corresponds to a closed list of the selected children and the associated K components. No contact of one such child belongs to another list. Discard components with no selected child and apply (2) separately to every remaining list. Its proof requires no old terminal outside that component. Every actual edge or variable section used for that list has no hidden old name from a different list. Pair banks may still visit unrelated old labels.

In one list write \(A\subset L\) for its old names, \(r_A=|A|\), \(b_A\) for its K cost, and \(M_A\) for its summed tree cost. If \(r_A=1\), the debt forest costs zero and \(b_A\ge1\). Otherwise the only available label would be the unique old name, impossible for even one of the selected full components by 2-connectivity. Its whole expense is therefore \(O_R(b_A)\).

If \(r_A\ge2\), take a spanning tree of this connected numerical network and traverse each of its edges twice. Between any two consecutive **different** old names encountered, realize the edges by their actual paths. This might give a walk. It contains a simple old proper passage of at most its cost by loop erasure. Every old name on a contact or fixed edge has been recorded, and the inserted edges have proper interiors. Thus the cyclic list, compressed at successive equal names, has at least \(r_A\) transitions costing at least D each. In particular
\[
                  r_A D\le 2(b_A+M_A).
\]
No independent lift of a tree as one simple cycle was used. Now (2) gives, after increasing its coefficient to cover the constant term,
\[
             M_A+\sum_{Z\text{ in list}}|L_Z|
                \le C_R\left(b_A+\frac{2(1+F)}{D}(b_A+M_A)\right).
\]
Choose \(D_R\) large and \(c_R\) small to make \(2 C_R(1+F)/D\le1/2\). Absorb and sum over lists. In particular when \(b=0\) no such moderate child is possible.

More generally write \(M_U(A)\) for the minimum spanning cost on A with weights the original proper minima in U. The same tour proves \(M_U(A)\le2(b_A+M_A)\). The argument works whenever every relevant list with at least two old names satisfies
\[
                1+|A|+\Lambda(A)\le\epsilon_R M_U(A)
\]
for a sufficiently small fixed \(\epsilon_R\). Here \(\Lambda(A)\) is the **maximum** forest cost of the bank debts restricted to A. These opposite extremizations are essential. A cheap connecting tree in the debt weights alone need not pay a different forest.

## 5. Simultaneous multistep application

Start with the old labels as isolated sites and build K by any finite succession of genuine paths joining two distinct sites already present with nonempty ordinary interiors outside the accumulated K. Each new interior is physically fresh. Thus \(b=\sum |E(Q_i)|\) and every K component contains an old name. All current components retain their actual full stars at their entire new boundaries.

Apply (3) **once at the final frontier**, for arbitrary depth and any order of choices. All pair-moderate regions at that frontier have total proper minimum-tree cost \(O_R(1+\sum |E(Q_i)|)\). Any path or cycle of the original host using only proper visits there, with each contact used at most twice per owner, pays the same bound by the matching argument. No previous boundary is charged again. At a single step Q can be a shortest proper path between a specified pair, and the much longer path P at that pair may be fully interleaved with Q. For every fixed R, if \(|P|/|Q|\to\infty,\ D\to\infty,\ F=o(D)\), then all but \(O_R(|Q|)\) edges of P occur in children with their own ratio above R.

Two qualifications are essential. First, prices of portions of P with both ends in Y and no open sites are not counted as proper passages. For the single path Q the direct Y-Y edges of P number at most \(|Q|\), since P is proper at the old labels. For a longer hierarchy and one original proper P the same count is at most \(b+1\), since introduced ordinary sites number at most b. Second, a larger maximum at some pair of a surviving child still need not occur at a pair used by P. No proof here forces a sufficiently cheap stopping hierarchy or proves descent all the way to a contradiction.

[Arithmetic and graph controls](check_relative.py) independently enumerate all eligible coordinates, usual and relative parity, circuit removal, terminal forests and the repeated-label example. See [receipt](check_relative.txt).
