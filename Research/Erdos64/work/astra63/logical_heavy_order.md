# Heavy chord geometry on the logical circumference scale without W

29 December 2026 UTC. Written comparison in an arbitrary [ordinary derivation](general_pole_geometry.md) of order below the one-defect minimum N. Neither V nor W is assumed anywhere. The main inputs are [donor trimming](donor_trim.md), [physical detour divergence](physical_detour_diverges.md), [the no-raw price bound](no_raw_prices.md), [heavy matching geometry](heavy_power_ladders.md) and [the sharp word bound](sharp_even_word.md). We need logical positions and logical gaps here, rather than an assumed low-price representative on each slot.

## 1. Two classes of true slots

Write M for the maximum of three and every simple logical circuit length over the openings, omitting markers. Thus \(L=\log_2(2M)\) bounds the price logarithms up to \(O(L^4)\), by the cited price theorem. Denote the true maximum and minimum of a slot by \(p_e,d_e\). Choose a fixed ordinary donor of order v and minimum a as in [the donor comparison](donor_trim.md#setup), and put \(R=v/(a+1)\). These parameters can be bounded absolutely by the bare-leaf argument there. For statements with no nonbare slots the heavy sets are empty.

Use the following disjoint classes.

* Class H consists of slots with \(p_e\ge 2R d_e\).
* Class P consists of all other slots with \(p_e\ge P_0\), for a sufficiently large absolute \(P_0\).

All statements below concern **one logical circuit C** unless otherwise specified. Its opened slots as well as other genuine slots can be used in physical tests with their available menus. We claim the following.

1. On C, outside \(O(L^8)\) class H slots, the class H maxima sum to \(O(M)\). On any other tested logical circuit of j slots there are at most \(O(j/D+\log(2D))\) class H slots with \(D\le p_e<2D\). Moreover, for arbitrary selections of such slots in multiple shells with each selected count at least \(C_0\log_2(2D)\),
\[
                         \sum_{\rm selected}p_e=O(j).            \tag{1}
\]

2. Among **all** class P chord slots of C, with no restriction on repeated ends, delete \(O(L^8)\) of the chords. The total of the remaining true maxima is \(O(M)\). In particular the number of these chords of maximum at least J is
\[
                           O(M/J+L^8).                          \tag{2}
\]

3. Consider a matching of any chord slots of maximum at least J. Put \(U_*=\min(J,M^{.99})\), \(\eta=1/100000\). For sufficiently large J, apart from \(O(M U_*^{-\eta})\) ears, the matching splits into \(O(M U_*^{-\eta})\) disjoint ordered ladders, with all their rail intervals mutually disjoint on C. They may be taken to use only class H slots. All successive **logical** gaps in a ladder are at most \(U_*^\eta\) on each rail and the two lists of its matching tips correspond in order up to reversal.

4. On any family of mutually disjoint ordered ladders on C, each with at least three rungs, use [the cap quotient](stacked_ladder_charges.md#statement), now on the logical graph. Include the C connectors and any b further real logical edges as exterior, avoiding the chosen ladders except at their cap sites. For each ladder i count the class H rungs in \(D\le p_e<2D\) by \(k_{iD}\), for powers of two D. If I indexes nonbridge ladder edges, then
\[
                \sum_{i\in I}\sum_{D:\ k_{iD}\ge C_1\log_2(2D)}
                                      k_{iD} D=O(M+b).          \tag{3}
\]
Here a ladder with no contributing shell may stay in the quotient. All omitted slots, even at its caps, are charged only a logical bill.

Later sections give the short-departure and rigid-order consequences. The price statements concern arbitrary actual menus. The order tests involve the [one-defect minimum](terminal_comparison.md), not the minimum with two defects.

## 2. Why large slots outside H have proportional excess

We first show that every P slot gives its own genuine interval of upper endpoint minus twice lower at least \(\beta p_e\) with some absolute \(\beta>0\). Unpack the slot into raw terms of minima and maxima \(a_i,b_i\), and u unit edges. If there are k raw terms then \(u\le k+1\). By [the charged margin](general_pole_geometry.md#physical-bodies-and-decomposition),
\[
                      b_i-2a_i\ge 1+\gamma b_i
\]
for an absolute \(0<\gamma\le1\). Choose \(Q\ge 100(2R)/\gamma\). Call a term small-ratio if \(b_i\le Q a_i\), and write B for the sum of their maxima. All such individual maxima are uniformly bounded by [physical detour divergence](physical_detour_diverges.md). The other terms' minimum sum and their number are each at most \(p_e/Q\). Consequently
\[
                         p_e/(2R)<d_e\le 1+2B+2p_e/Q.
\]
Thus \(B\ge p_e/(8R)\) for sufficiently large \(P_0\).

Activate all small-ratio raw terms by the [explicit endpoint loss](route_trim.md#an-explicit-interval-loss), costing a bounded additive error. Use each other term at its minimum. After paying u, the resulting interval has excess at least
\[
                    \gamma B-2p_e/Q-O(1)\ \ge\ \beta p_e
\]
by increasing \(P_0\). This is a physical interval for the entire slot with no assumption on how often the slot can occur.

## 3. Donor accounting by shell

The first two H assertions in item 1 follow from [the donor bound and trim](donor_trim.md#a-bound-for-every-subfamily), since \(p_e-Rd_e\ge p_e/2\) in class H. In (1), take the interval loss \(E(2D)=O(D\log(2D))\) separately in each selected shell. The actual intervals add across all selected shells, because each slot appears in just one. Put \(F=\sum E(2D)\) over these nonempty shells. In the proof of [the donor inequality](donor_trim.md#a-bound-for-every-subfamily) the single common interval for the selected sum now has endpoint error F. Thus
\[
      \frac12\sum_{\rm selected}p_e
         \le \sum_{\rm selected}(p_e-Rd_e)
         \le (R-1)j+(R+1) F+3v.
\]
Choosing \(C_0\) large permits absorption of the F term. No bound on the price of **any omitted slot** has entered. In particular the j term was not paid separately for each shell.

## 4. All large chords of class P

On C delete the \(O(L^8)\) H exceptions of item 1. Add all the class P chords to the remaining graph, keeping every site of C. In this graph take every P slot, on C or a chord, as variable with the positive excess of Section 2. On a simple logical circuit the intervals add and every other slot can take its minimum. Dyadic exclusion implies
\[
                       \beta\sum_{\rm variable} p_e
                               \le\sum_{\rm fixed} d_e .
\]
All the fixed slots lie on C and have total minima \(O(M)\), by item 1 and the bound \(P_0\) on the remaining small terms. Take a random uniform even edge subset and decompose into edge-disjoint simple circuits. Each nonbridge has inclusion probability one half by toggling on a circuit containing it. Summing these inequalities over the decomposition and taking expectations gives total \(O(M)\) over **all nonbridge P slots**. Repeated endpoints cause no conflict because cycles in the decomposition are tested separately.

At most \(O(L^8)\) of the added chords are bridges. Before adding them there were at most \(O(1+L^8)\) path components, counting any isolated vertices. A bridge chord must join different ones and all such chords form a forest on the components. This proves item 2.

The same proof works for any set of mutually open-disjoint paths between C sites, internally off C, each furnishing its own positive interval of excess \(w_i>0\). Require them to miss C slots physically except at their end sites, and to have independent physical choices on any simple cycle of their projection. Put one projected edge per path with no loops, allowing parallel pairs when their cycles lift to genuine simple cycles. The nonbridge paths have total \(w_i=O(M)\), and there are \(O(L^8)\) bridge paths.

## 5. Logical normalization, including widely separated smaller scales

In item 3 count the P chords by (2) and set them aside. For the H chords repeat [the heavy matching order proof](heavy_power_ladders.md), working in the **logical** opening. Here are all changes.

Use single classes for each \(D\le p_e<2D,\ D<M^{.99}\) at scale \(U=D\). Pool all shells \(D\ge M^{.99}\) into one top class, \(U=M^{.99}\). A logical circuit of length j uses at most \(O(j/U+\log(2U))\) such rungs in an ordinary class. In the top class the bound is \(O(j/U+L^8)\), by summing the individual bounds and the true logarithm estimate. In particular at most \(O(M/U)\) of either class are on any one true logical circuit. These are the only load bounds needed for switches, including those with another class as a transverse connection.

After [cutting at short spans and nonmonotone triples](heavy_power_ladders.md#cutting-at-nonmonotone-triples) the pieces are actual logical intervals, at most \(U^{1-\rho}\) sites apiece with \(\rho=2/100000\). There are \(t=O(M U^{-1+\rho})\) of them. Use the simple graph of occupied pairs of pieces, with one rung per pair. A simple cycle of r edges lifts to a logical circuit of at most \(r(1+U^{1-\rho})\) edges by the actual turns in the distinct pieces. It uses r class rungs. Hence
\[
                 r\le O(rU^{-\rho}+\log(2U))
\]
in ordinary classes, with \(L^8\) in place of the logarithm at the top. For large U absorb the first term. Each subgraph of this piece graph has a vertex of degree at most its circumference or one if acyclic, by a longest-path end. Thus at most \(O(t\log(2U))\) pairs occur, or \(O(tL^8)\) in the top class. Those of multiplicity at most \(U^{.9}\) therefore carry \(O(M U^{-.08})\) rungs. This replaces the power-bin projection entirely. No relation between true activation costs and a short physical realization of these logical bins is needed.

The [connector and mixed-scale arguments](heavy_power_ladders.md#a-dense-pair-and-consecutive-images-in-it) now apply verbatim with the budget M, using only the \(O(M/U)\) circuit counts. They give class runs of successive logical gaps at most \(U^{.2}\), numbering \(O(MU^{-.1})\), with \(O(MU^{-\rho})\) exceptional tips. The same gap rule for **all other links** is tested at this one class before combining scales. The mixed comparison uses \(U\ge U_*/2\) and \(R'=U_*^\eta\), independently of the donor ratio R. In particular the resulting exceptional count summed over powers is \(O(M U_*^{-\eta})\). If requiring the omitted P tips not to lie inside the new rails, also split the two lists at any gaps containing these tips. This adds only \(O(M/J+L^8)\) intervals and possible singleton omissions. This proves item 3.

## 6. The logical quotient

For each ladder count all rich H shells, meaning those with \(k_{iD}\ge C_1\log_2(2D)\). As in [the cap comparison](heavy_slot_quotient.md#a-simultaneous-bridge-bound), unmerge each cap vertex into two original sites joined by its true outer rung. Attach the longitudinal edge to any one of the end sites at each end. Its nonbridge status is unchanged since the caps have these original edges. Use a path along the rails visiting all strictly internal rich H rungs on that ladder, switching at them, omitting at most one for parity. With none selected, one can also switch once at any internal rung if needed. No longitudinal passage visits the unused cap site.

On any simple circuit of the unmerged graph containing longitudinal edges these choices yield a simple logical circuit. At every used ladder each rich shell loses at most three rungs. Thus the pooled count per selected shell satisfies the hypothesis of (1) by taking \(C_1\) large enough. Apply (1) to just these rungs in this circuit, keeping every cap rung, connector, horizontal slot and exterior slot as omitted if used. At least half the counted rungs of each rich shell occur on the circuit.

Take a uniform even edge subset of the unmerged graph and decompose as before. The total lengths in logical steps over all the lifted circuits containing longitudinal edges are \(O(M+b)\). Every C, cap or longitudinal path edge costs just one step and occurs at most once across the decomposition. This applies even at exterior contacts of arbitrary degree. Sum (1) and take expectations to obtain (3). There is no need to delete a noncontributing ladder or charge its expensive cap as a fixed physical cost. Its cap was included in the omitted menu comparison. The simple circuits applying (1) are priced separately.

## 7. Logical departures and the terminal test

Use the [offset argument](stacked_ladder_charges.md#4-a-use-on-repeated-departures) in logical rank coordinates. On any disjoint family of such ladders of H rungs with maxima at least J, take \(s\ge C_2 L^8\). The total number of rungs in nonrich shells per subladder is \(O(L^8)\), so in any subladder of at least \(s/5\) rungs the rich weight is \(\Omega(sJ)\). Except at \(O(M/J)\) positions, a start at least s ranks from the ends admits no proper logical C-ear of length at most \(\epsilon sJ\) going outside its ladder or at least \(2s\) in coordinate. Count integer parts of rank positions, with either rail permitted. Indeed in the offset proof w retained blocks provide w nonbridge subladders among the \(2w\) tested, with a common additional exterior of at most \(\epsilon wsJ\) logical edges. Formula (3) gives \(wsJ=O(M+\epsilon wsJ)\), and absorption and averaging prove the statement for sufficiently small fixed \(\epsilon\). Every edge used here is a genuine logical slot of the given opening, excluding the marker.

For a single ordinary class use \(s=\lceil C_3\log(2D)\rceil,\ J=D\); only the single-shell weight is needed. Applying this to each class run before the mixed comparison and discarding end neighborhoods loses \(O(M U_*^{-\rho})\) positions altogether by the geometric sum, including the top class with \(s=\lceil C_2 L^8\rceil\). These tests may be on different layouts. Repeated ends and shared interior sites between the different witnessing departures were allowed.

Finally, in **a proper rigid opening**, a sharper count for H chords follows by the [quadratic rigid-load theorem](rigid_ladder_load.md#graph-statement) in the unit logical metric. For a fixed shell one has
\[
                         A=O(M/D+\log(2D))
\]
for the cycles. The terminal test also has this bound. Use the two logical approaches of length at most M each, and C segments and matching chord edges. Their total logical length is \(O(M)\), since the chord tips on C are distinct. Close at the parent by the other slots of any one simple circuit through this occurrence and the two flanks in its slot. The resulting physical series ring has only \(O(M)\) logical pieces. In particular the two flanks are series of ordinary bodies with at most one more unit than the number of bodies per flank, including possible zero-length flanks. In the donor comparison, unpack these as omitted raw menus, so the residual unit charge is \(O(M)\) even for very long flanks. Every price choice is a simple physical cycle, entirely within the support order comparison. The same single-shell estimate follows. Therefore on C every **matching** of chord slots with true maxima at least J satisfies
\[
                        O(M^2/J^2+L^{12})                     \tag{4}
\]
as an upper bound on its size, by summing the squares over \(O(L^4)\) shells and including (2). This last count is in M alone. For a root with no actual external return, the donor comparison does not by itself license the terminal test. The preceding circuit bounds and the weighted bridge assertion still hold there.

The estimates concern genuine slots. In particular a large class H chord can be one of many spokes to a single site. No claim of a bound on their multiplicity follows from a matching bound. These are written arguments with the cited analytical, comparison and finite inputs.

The [finite controls](check_logical_heavy_order.py) and [receipt](check_logical_heavy_order.txt) separately test the small-ratio ledger and the bridge count after deleting arbitrary ring edges. The general inequalities and activation arguments are proved above.
