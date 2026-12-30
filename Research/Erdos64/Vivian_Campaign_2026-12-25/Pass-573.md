# Pass 573 — arbitrary joins and a linear pair-fusion subbank

30 December 2026 UTC. Removes a major attachment limitation of [Pass 572](Pass-572.md). For repeated ordinary stopped types in an actual one-defect minimum, one can now retain a constant fraction with identical outward interface bits and degree-legal whole-copy fusions for **every pair**. The exact exterior witnesses include identifications, tiny loop/duplicate openings and two-hub cycles. This is a genuine structural reduction for the repeated-type branch; it is not a finished vertex ceiling.

## 1. A stopped slot is an actual core with two interfaces

Let G be a simple dyadic-free graph of order at most the one-defect minimum N, of minimum degree two with at most one bivalent vertex, as in [terminal comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction). The intended use is G=H_N, the actual smallest obstruction in that class.

A nonbare stopped slot can be read as a connected full two-port **serial core** F of order n, with distinct bivalent poles and every other vertex at degree at least three. Its ordinary constituent bodies, intervening leads, and identifications are retained. The proof does not require F itself to be 2-connected: its graph must be an actual private two-contact core, with both outer interfaces specified. For the ends x,y of the slot write alpha,beta in {0,1} for the outer interface bits, respectively. A bit 1 is a true unit lead; a bit 0 identifies the corresponding core pole with the actual exterior anchor. If L is the core's exact simple two-terminal path menu, the slot menu is L+alpha+beta. The contribution to the host order beyond its exterior anchors is n-2+alpha+beta. A core has n>=3, since distinct bivalent ports cannot themselves form a simple two-vertex graph.

Take a bank of such slots with the **same core terminal spectrum L**, and with pairwise private open interiors; every outer anchor is outside the open interiors of all chosen slots. Each slot has distinct exterior ends. No reuse of an interior from another slot is permitted. This is the open-interior antichain condition of [dense private descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/dense_private_descent.md#3-stop-all-branches-in-a-fixed-price-window) when the occurrences actually lie in a minimum of the stated class. It is not assumed merely from equality of numerical spectra.

An anchor receives 2-alpha incident physical edges from the x side of a core and 2-beta from the y side. These incidences are disjoint between actual slots since the host is simple and the open supports are private; even a possible direct terminal edge in a fully identified core is one genuine edge, not two edges sharing a copy.

## 2. A linear extraction that makes every pair degree-safe

Color all actual exterior anchor sites by two colors. A random bipartition retains at least half the slots in expectation as crossing edges, so choose one retaining at least half. Orient these from the X role to the disjoint Y role. Reversal preserves the exact core spectrum and swaps the interface bits. Retain a largest one of the four classes of (alpha,beta); its size is at least one eighth of the original bank. Both role sets are now disjoint and both bits are constant.

Put a conflict between distinct remaining records if they share a label in a positive-bit role whose original physical degree is at most three, or in a zero-bit role whose original physical degree is at most four. At a positive-bit label of degree at most three there are at most three slot incidences of the selected kind, since each contribution is one. At a zero-bit label of degree at most four there are at most two, since each contributes two. Each record has at most four conflicts across its two roles. A greedy independent set retains at least one fifth of this class, thus at least **one fortieth of the original bank**, rounding upward as needed.

For every pair of records in the resulting set, whole-copy fusion is now degree-safe whenever no unintended simple-graph collision occurs (those collisions will themselves be classified in §3). Specifically:

* A positive-bit role creates a new real raw pole with two inherited internal edges and one or two distinct unit leads. Distinct exterior labels keep their original degrees; if both leads meet the same label, the single duplicate lead is intentionally collapsed. The original degree at that label is at least four by the conflict exclusion, so its new degree is at least three.
* A zero-bit role identifies the two original exterior labels in that role with the pole of the retained core. For distinct labels their two degrees each lose their two selected raw incidences. At most one original vertex in the entire graph was bivalent. Thus their combined remaining exterior degree is at least one, and adding the two edges at the common raw pole gives degree at least three, unless there is a loop or unintended duplicate. If the two labels were the same, the original degree is at least five by conflict exclusion: remove four selected raw incidences and return two, leaving degree at least three.

The two roles are disjoint, so no anchor is inadvertently processed in both operations. Every original unmerged vertex has its old degree except for the accounted duplicate unit lead; every new or merged pole has full degree. A unique original defect, if any, is either retained or removed, not multiplied. This proves the pairwise degree guard with no bounded logical degree assumption.

This first extraction by itself concerns **pairs chosen from the subbank**, not unrestricted fusion of the entire subbank at once: removal of arbitrarily many duplicate leads can overwhelm a degree. It works equally with a serial core or a single raw body. In particular it removes the need in Pass 572 to prove that a large repeated stopped-type bank has two unit leads on every occurrence.

### An additional half-bound that makes every subfamily degree-safe

The subbank is a bipartite multigraph between the chosen X and Y roles. Pair incident bank edges at each label, leaving at most one edge unpaired at that label. The edge pairings decompose the edges into paths and closed trails, and every closed trail is even because the multigraph is bipartite. Alternately two-color the edges along each such trail. Every paired incidence has one of each color, so at each label the two color counts differ by at most one. This works also for two parallel edges paired at both labels. Keep a largest color, at least half the subbank: hence at least **one eightieth of the original bank**.

Consider *any* subfamily of at least two members of this balanced bank, and let s be its incidence count at one label, r the incidence count before the balanced split, d the original physical degree. At a positive-bit label of degree <=3, the conflict exclusion already gives r<=1, so no lead is lost. For d>=4 we have s<=ceil(r/2)<=ceil(d/2)<=d-2. Collapsing s leads to one leaves degree d-s+1>=3. This proof uses ordinary incident counts, even if the selected edges share several other labels.

At a zero-bit label with r>=2, at most ceil(r/2) slots were retained, so the remaining exterior degree after removing the chosen 2s core incidences is d-2s>=2 floor(r/2)>=2. At a label with r=1 that is chosen, d-2s>=1 unless it was the unique old bivalent defect. Consequently the H-incidences across all zero-role anchors of any subfamily sum to at least one, since the only countercase would be a single old bivalent anchor with just one selected record (excluded by subfamily size>=2). Once the retained core contributes two physical edges at the merged pole, its degree is at least three. These are the degree counts in the absence of unintended loops or duplicates, each of which has the tiny witness in §3. Thus the stronger balanced bank licenses whole-copy fusion for **every subfamily**, rather than just every pair. The comparison may delete an arbitrarily large selected collection of interiors at once, giving an exterior witness avoiding all of them.

## 3. Whole-copy fusion with zero and unit leads

Take any two records from the pair-safe bank, or **any subfamily of at least two records from the balanced bank** (or any larger bank whose degree guard is separately verified). Let H be the exterior after removing the selected cores' open interiors and their edges, retaining all their actual exterior anchors. A zero interface's anchor is a vertex of H, not a fictitious new endpoint. Keep any one smallest-order core of the same menu L, as a fresh copy. For each role, a constant bit 1 attaches its new pole to every distinct anchor of that role by a unit lead, collapsing repeated identical unit leads; a constant bit 0 identifies its new pole with all those anchors. The role label sets are disjoint, so the two new poles never coalesce.

Let n_* be the minimum core order and k=2 (or larger if degree-legal). The original order was
~~~
               |H| + sum_i(n_i-2+alpha+beta).
~~~
The new order is at most
~~~
               |H| + n_*-2 + alpha+beta.
~~~
Indeed zero-role anchors may be identified in H, which only decreases that bound, and a positive-role pole is one additional vertex. The order falls strictly by at least (k-1)(n_*-2+alpha+beta)>0. This is strictly below N even when the original graph was the actual N.

### Tiny collision witnesses

Intentional duplicate positive-bit leads are collapsed as already counted; none of the following is one of those harmless duplicates.

* Any loop is an actual exterior edge between two different zero-role anchors that have just been merged. It supplies an exterior path of length one between distinct original labels.
* Unintended duplicates of exterior edges at just one merged role supply a two-edge exterior path between two original anchors through their common former neighbor. If two distinct exterior edges collapse between the two merged roles, both bits are zero. If the edges shared one original endpoint, they give a two-edge path between the distinct original endpoints in the other role. Otherwise they give two **vertex-disjoint** one-edge x-to-y paths.
* The only possible duplicate between an exterior edge and an edge of the retained raw core is its terminal-to-terminal edge, with both outer bits zero. The original H edge is from some x_i to y_j and the core has actual menu value 1. This exterior pair cannot already have been matched in the original bank: otherwise its old zero-lead core already supplied the same direct physical edge, contrary to original simplicity. The two unit prices sum to two at an unmatched pair.

All these are tiny **power witnesses** of total 1 or 2; do not call them dyadic cycles of a simple graph. In the zero-zero two-hub case two disjoint one-edge paths have total price two. In any duplicate involving one nonhub site the common former endpoint has not been identified with either of the two path ends. These cases exhaust loops and duplicates: all other raw vertices are new and have only the prescribed interfaces, positives meet distinct roles, and original H was simple.

If any of these events occurs record it directly, without trying the resulting nonsimple graph in the one-defect comparison. In their absence the smaller graph is simple and the §2 degree guard applies, hence it must have a dyadic cycle D>=4.

## 4. Exact witness table, including zero-cost access

For actual H vertices s,t let T(s,t) be the set of physical lengths of simple exterior paths, with T(s,s)={0}. The following lists the only possible new power witnesses (tiny totals from §3 included).

1. A same-role exterior path:
~~~
                  D in T(x_i,x_j)+2alpha
       or         D in T(y_i,y_j)+2beta,
~~~
with distinct actual original labels. In the graph comparison case a cycle avoiding the core but using just one shared pole is of this kind. For a zero-bit role, its two exterior incidences must be traced to their former actual anchors in H. If both came from the same anchor, that cycle already existed in H.

2. An unmatched cross pairing:
~~~
                  D in T(x_i,y_j)+L+alpha+beta.
~~~
Any cycle using raw edges and also exterior edges must transit the retained core between its two poles exactly once. Its remaining path in H, plus the actual zero or one interfaces, gives this menu. If the chosen actual endpoint pair belonged to **any** old selected slot, the same raw price already existed through that copy at identical charges; the cycle then lifts to an old physical cycle. Therefore the witness must use an unmatched original label pair. This is the place where exact menu equality, rather than equality of maxima, is necessary.

3. Two mutually vertex-disjoint exterior paths from distinct X labels to distinct Y labels:
~~~
                  D = t_1+t_2+2alpha+2beta.
~~~
Here the smaller-graph cycle avoids raw edges and visits both shared poles. Trace its two H stretches back to their actual exterior anchors. If the original endpoints are distinct on each side, the paths are genuinely vertex-disjoint in H: their interiors could not visit any merged hub and the cycle's open stretches were disjoint. If they originally shared one zero-bit anchor, concatenate at that actual old site to get a path between distinct labels of the other role. The shared access charges are both zero, so this is precisely case 1. Sharing a positive-bit anchor would require reuse of the same retained lead, impossible. If the two paths originally shared endpoints at both hubs (both zero), their union is an old H cycle of the same length, impossible. Thus the displayed disjointness does not come from silently splitting one zero-cost anchor.

This is an exact three-family power-witness conclusion for every pair in the pair-safe bank, and for every subfamily of at least two in the balanced bank. In a subfamily of zero-bit bases at a common receiver, the case-1 path opens at two distinct chosen bases and its open interior avoids all other chosen bases, since the witnessing cycle visited their merged pole only once. No physical path uses an identification as a positive-length edge. Except for the explicit tiny cases the resulting witness is a dyadic as in the original problem.

As in Pass 572, with two records of distinct tips, a disjoint two-hub witness using matched old pairs implies
~~~
                  t_1+alpha+beta notin L,
                  t_2+alpha+beta notin L;
~~~
otherwise the other matched path together with that actual price through its own old core closes D. If the pairing is transposed, the two old cores and exterior paths give D+L+L; hence D notin L+L (a power there equal to D would close 2D). The latter inference uses D>=2, so 2D is a dyadic. Tiny D=1 gives no such inference.

### Common receiver with either outer bit

If the two Y labels agree at one actual y, the Y pole is either the old y itself (beta=0) or has one distinct outside lead to y (beta=1). A cross transit always lifts using whichever original x label was selected. A cycle avoiding raw edges cannot gain any new crossing at this sole Y label: if beta=1 the Y hub outside the raw core has degree one, and if beta=0 no different Y anchors were identified. Thus the forced witness is in the X-side family:
~~~
        there is a simple exterior x_i-to-x_j path of cost t
                       D=t+2alpha                          (1)
~~~
between distinct actual bases, with D a power (tiny or dyadic). In particular if both original endpoint labels were the same, all possible excursions would lift unchanged, and a degree-safe whole-core fusion gives a contradiction. When the exterior path in (1) avoids y, the original two bodies and that path give menu D+2beta+L+L, so for D>=2,
~~~
                         D-2beta notin L+L.                 (2)
~~~
If it visits y, its two legs simply give a path through that actual site; we do not close a circuit revisiting y. These statements include the unit-lead conclusion D=t+2 of Pass 572, and strengthen it to D=t when the common type uses a zero interface at its bases.

### A mixed-bit one-pole check with distinct labels

For clarity the one-pole comparison can also be generalized without the equal-bit extraction when **all** exterior labels of the chosen records are distinct. Retain their separate raw cores F_i and identify only the first raw poles. After this identification any loop is an old H edge between two merged zero x anchors. Any duplicate exterior edge is an actual two-edge path through a common neighbor of two zero anchors, or a one-edge path between a zero anchor and a positive x label whose unit lead now duplicates it. An H edge from a zero x anchor may duplicate another raw terminal edge only when the other end is a zero-interface y label and that raw menu offers 1. Each collision therefore gives a power 1 or 2 in the following corresponding menu. In the absence of collisions the degree guard is automatic because anchors are distinct, and the quotient loses k-1 vertices. A forced cycle through the merged pole has two arms: an x access of cost alpha_i, or a raw transit to y_i of price in L_i+beta_i. Therefore its exact witness is one of
~~~
     T(x_i,x_j)+alpha_i+alpha_j,
     T(x_i,y_j)+alpha_i+L_j+beta_j,
     T(y_i,y_j)+L_i+L_j+beta_i+beta_j,              i != j.
~~~
The matched arm would lift to its old body. If two external incidences were both from one zero anchor, the external cycle is old. This comparison does not demand equal core spectra. As before, an original path's open interior avoids all selected raw interiors and does not silently revisit any merged site. This covers mixed leads for the distinct-anchor one-pole test independently of the whole-copy uniform-bit extraction.

## 5. A simple endpoint count for the fixed repeated type

The same fixed spectrum and bits give a further elementary projection constraint, not dependent on the degree-safe fusion subset. The slot menu A=L+alpha+beta contains at least one power of two D_0, possibly 1 or 2. To see this use the strict smaller core comparison:

* For alpha+beta=2, add a fresh vertex adjacent to the two raw poles. The core plus that vertex has order <N because the actual slot had two distinct exterior sites in addition to the core. The forced cycle must visit the fresh vertex, and offers a power in L+2.
* For alpha+beta=1, adjoin the direct pole edge if it is missing, using the core order <N. Otherwise 1 belongs to L and 2 to L+1.
* For alpha+beta=0, identify the raw poles. An old terminal edge or a common neighbor gives 1 or 2 in L, respectively. Otherwise the identified graph is simple and all vertices full at order <N. A forced dyadic opens to a raw terminal path. No 2-connectivity of the serial core is required in these comparisons.

Fix one such D_0 for the whole repeated type. Its actual private slots give a graph on their outer anchors with one edge per occurrence. Two edges on the same unordered pair would form a real 2D_0-cycle if D_0>=2; if D_0=1 they would be the same physical edge, prohibited by private slot simplicity. Thus the projection is simple. Any logical dyadic cycle lifts to a real dyadic by choosing price D_0 on each of its independent slots. Its anchor count is strictly below N since the selected physical cores have private open interiors. Hence every subgraph is 2-degenerate by the original comparison, and the number of selected slots is at most twice the number of distinct exterior anchors. This fixed-power projection is a direct incidence count, not a fusion witness and not an assumption that every slot has low numerical price.

If a bank of repeated stopped slots were superlinear in the rim scale M but all its exterior anchors lay in O(M) sites, this inequality would exclude it. The known dense-private-descent theorem does **not** establish that exterior anchor bound: deep stopped types may have their own growing exterior sets. The linear extraction in §2 retains a constant fraction of a bank in a true minimum and forces the pair tables regardless of whether the two role sets themselves are sparse. Its balanced half forces a power witness in the exterior of any selected subfamily, even when all its raw interiors are simultaneously removed. These facts narrow the outstanding repeated-type problem without making a volume count into a global ceiling.

## 6. Controls and frontier

[check_pass_573.js](check_pass_573.js) and [receipt](check_pass_573.txt) verify the zero-bit classifications independently on explicit synthetic expanded graphs.

* Mixed one-pole fusion: 400 cases with 1,000 zero interfaces, 201 simple fused graphs, 36 loop outcomes and 163 duplicate outcomes; all 276 novel simple cycle lengths are in the corresponding exterior families and every tiny outcome has the stated type of power witness.
* Uniform-bit whole-copy fusion: 600 constructed cases, 43 discarded because the original was nonsimple. The 557 remaining cases include 437 with repeated exterior anchors, 145 with a repeated actual anchor pair, and 204 with one common Y receiver. Among them 358 fusions were simple and strictly decreased order; 124 had loops and 75 had unintended duplicates. All 55 novel simple cycle lengths and all tiny collision outcomes satisfy the classified tables, including the common receiver restriction. The other disjoint-path candidate count was 308.
* Independent arithmetic extraction control on 500 random incidence banks (14,873 records) obtained 7,820 retained records and checked 67,680 retained pairs, including 16,227 positive-label and 8,116 zero-label collisions in the respective roles. Every pair obeyed the derived degree guard and the 1/40 extraction bound. This is a control of degree accounting, not a claim that those arbitrary incidence banks are physical minimum graphs. A separate [balanced-bank control](check_pass_573_balanced.js) on 500 additional banks with 18,659 initial records and 9,515 balanced survivors checked the incidence color balance and 389,561 subfamilies of size at least two. All positive-label and zero-hub degree guards held. [Receipt](check_pass_573_balanced.txt).

Synthetic raw graphs are deliberately not asserted dyadic-free, and the exterior degrees in the graph identity controls need not make a valid one-defect witness. The formulas, not the global conjecture, are being exercised.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38), Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. The previous barrier was that repeated stopped types might not have unit leads, distinct tips, or a high-degree common receiver. The present uniform-bit extraction, balanced half and fusion certificate remove those attachment restrictions for pair tests and for arbitrary subfamilies of the balanced bank in a genuine one-defect minimum. They do not license moving the comparison into a proper body with two defects; one must apply it in the actual minimum or with a separate completion/degree license. Still open: localize the forced exterior paths, exploit the repeated bank with actual simultaneous supports, or return the absolute ceiling by the independent finite feedback route.
