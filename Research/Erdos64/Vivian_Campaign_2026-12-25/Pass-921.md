# Pass 921 — Leviathan: simultaneous physical matching quotas across receivers

Pass920's boundary cover reduction applies simultaneously to whole families, not just one receiver. In the guarded bounded-ratio short-exterior regime we can force disjoint actual label-to-foot matches of any fixed polynomial size **at every qualifying test at once**, even when the same original labels contact innumerable tests. The required resources cannot be counted multiple times, nor can numerous names sitting on a single physical foot supply them.

## 1. A common cover, actual tests, and the moment bound

Use a finite family of strict-order tests in one simple dyadic-free physical host of order <=2N. The open ordinary sets Z_i are nonempty connected and pairwise disjoint and miss the common union Y of their actual labels. Every test retains its actual label incidences, no label-label edges, an individually prescribed nontrivial cut of its labels, actual transverse prices D_i,P_i, and low count z_i. Suppose every opposite-color pair has a simple actual exterior connector of length <=h_i missing Z_i (it can meet other tests). We need no simultaneous disjointness of these exterior connectors, since each connector is used only to disprove an offer in its own test.

Fix R>=1 and any real s>0. Use the constants gamma, A and C of Mabel II radial_cut_power §8 (guarded simultaneous arbitrary moment) with ratio guard 2R and xi=gamma/2. Require
```
D_i>=4, P_i<=R D_i,
D_i>=2 A(1+z_i), h_i+2 < gamma*(D_i-2)/2.
```
We may increase A to at least 2 without changing the assertion. For any subfamily I take the **common actual bipartite incidence graph** F_I on Y_I and union Z_i, with its edge set the incidences used by the tests. Let tau_I be its maximum matching size. A common minimum vertex cover U union V has size tau_I, where U is in Y_I and V in the union of open regions. (Discard unused cover sites.) Use this same cover in Pass920 for *every* original test in I, restricting V to its own Z_i, and U to its own labels. Each retained open ordinary region is a subset of Z_i; choose a connected component that has both colors as in Pass920. Its true used label set is a subset of U union (V intersect Z_i), so the union of all new label sets has size at most tau_I. The new regions are disjoint and miss the whole new label union, not merely the labels of their own test.

All ordinary stars remain intact relative to their old tests; z_i'<=z_i. The transverse minimum D_i' is between D_i-2 and P_i; P_i'<=P_i. In particular P_i'<=2R D_i' and D_i'>=D_i/2>=A(1+z_i'). The true exterior connector extended by the at most two original incidence edges of Pass920 has length <=h_i+2. If a signed offer attained E_xy >= gamma*d_xy/2, its surplus would exceed that real exterior price, producing an old dyadic simple cycle. Thus ALL these new tests fail the successful conclusion of Mabel's §8, and its common-host order and individual strict-order guards both hold. Apply its moment bound:
```
sum_{i in I} (D_i')^s <= C tau_I.
```
Since D_i' >= D_i/2, for a constant C_s=2^s C depending only on the fixed guards, this yields the actual simultaneous inequality
```
                 sum_{i in I} D_i^s <= C_s nu(F_I).          (1)
```
This also holds for every subfamily, with the SAME coefficient C_s. The result is conditional on the stated Mabel signed theorem, not on Broken Chain or on a path exponent from Pass804. In particular neither the original nor the promoted labels require a uniform degree bound. A subfamily with high label multiplicity at a bounded number of actual feet cannot satisfy (1), no matter how many different original names those feet see.

## 2. Convert all subfamily inequalities into simultaneous matching quotas

Put q_i=floor(D_i^s/C_s), increasing C_s to at least one if necessary. Then every subfamily I satisfies sum_{i in I} q_i <= nu(F_I). This is exactly the following finite capacitated matching criterion, proved here to avoid assuming independence merely from individual matchings.

Construct a flow network: source to each region index i with capacity q_i; index i to each of its ordinary feet with capacity one; these feet to their actual original adjacent labels with capacity one; labels to sink with capacity one. The ordinary zones are disjoint. Integral flow of size sum_i q_i is equivalent to a set of distinct actual incidence edges with at least q_i from every region, with no shared label and no shared ordinary contact site. To check all cuts, let I be the indices on the source side. The source edges to other indices cost sum_{i notin I} q_i. The part of any such cut on feet and labels costs at least nu(F_I): for any matching of F_I, the unit-capacity paths from their respective i to the sink are edge-disjoint, even when several start at the same i. Each must cross the cut. Therefore every cut has capacity at least sum_i q_i, so the integral max-flow min-cut theorem gives the matching. The converse follows simply by restricting the resulting matching to each I. This proof also covers zero quotas and unused labels.

Consequently for every fixed exponent s, a collection of eligible receivers must support simultaneously q_i private real one-edge attachments at each receiver. The total private resource demand is sum_i q_i, counted on both sides. There is no assumption these attachments extend to mutually disjoint proper paths inside a particular receiver; that is a substantially stronger assertion.

## 3. Relation to the thick owner and the radial obstruction

In a family with D_i tending to infinity, bounded P_i/D_i, exterior costs h_i=o(D_i), and z_i=o(D_i) uniformly, the hypotheses eventually hold for any fixed s. When there are repeated actual contact classes, applying Pass920's poor-class bound globally gives a cover by at most four robust representatives and nineteen original weak feet per poor class **occurrence**, plus the actual chosen rich cover. Shared robust names may be counted only once. Thus the sum of all large powers of the individual scales cannot be met by poor classes of only polynomial total occurrence count (uniform at the appropriate scales). The necessary resource is a true simultaneous matching, not a sum of individually possible menus.

The theorem gives a stronger obstruction to a bounded shared exterior resource than the single-test Pass920. It does not itself bound physical matching size in a huge remote receiver; it does not cover unbounded ratios or long exterior prices. No absolute series-class ceiling follows, and BC-WEAK, BC-STRONG and Erdős #64 stay open. The next target is bounding this private incidence resource using actual geodesic/owner geometry or exploiting its forced spread for compatible detours.

[Controls](check_pass921.js) and [receipt](check_pass921.txt) test the matching quota criterion on small overlapping-label physical banks by independent exhaustive matching and subfamily tests. The controls establish the finite quota ledger, not the asymptotic signed input.
