# A linear obstruction count with no arity or packing ceiling

2 January 2027 UTC. Extension of Vivian Passes [875](https://github.com/EvanDashRust/Conjecture-Killers/blob/19200f7687430483250fc678bab129c6d2ac3cde/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-875.md) and [876](https://github.com/EvanDashRust/Conjecture-Killers/blob/6301eaffdc451074de7015dac760f024e6e70bd8/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-876.md). The one-joint reduction and cycle count below are finite. The large-price conclusions use the named guarded comparisons. No assertion of an absolute ceiling.

## 1. Setup and conclusion

Use a simple dyadic-free host H of order at most \(2N\) with the strict numerical one-defect comparison. Let U be a connected ordinary open set with all its star incidences to exterior labels L, \(|U|+|L|<N\), and at most one low ordinary site. Partition the actual labels into \(m\ge2\) classes. Assume the following.

* Every proper passage between labels of different classes costs at least D. Every proper passage between **different** labels in the same class costs at most a. Take a=0 for singleton classes.
* For each pair of labels in different classes a genuine exterior interval has excess at least \(-F\). Its interior avoids U. The interval can depend on the pair, and its paths can visit other labels.
* Let S be any nonempty ordinary set meeting all proper passages between classes, \(t=|S|\). Each component C off S sees old labels in at most one class. Include true incidences to S and to all those old labels. No edges between labels belong to a child test.

One may take \(t\le2q\), with q the maximum number of pairwise ordinary-interior-disjoint cross-class passages, by V876. The leaf-per-incidence reduction there correctly handles repeated physical names. In [Schrijver's form of Mader's theorem](https://homepages.cwi.nl/~lex/files/mader5.pdf), use the exceptional set and all but one member of each nonempty boundary. Each admissible path avoiding the exceptional set uses at least two members of one boundary. Replace a selected terminal leaf by its ordinary foot. This gives the stated 2q bound. Only the hitting property is needed below.

Write \(\gamma\in(0,1]\) for Mabel's connected signed coefficient. Put \(\theta=\gamma/32\). Fix \(R\ge1,\ s>0\) and a constant \(z_0\ge3\). Assume
\[
                  a+2\le\theta^2 D,\qquad 0\le F\le\theta D .
\]
The smallness requirements are explicit. In particular they hold eventually when \(a+F=o(D)\). At V860's separated-class instance choose its saturation factor sufficiently large **before** taking large D. Do not apply the separated-class statement to a cross pair with a low price. The all-high survivor after low-union deletion allows singleton classes.

A class is counted by either of these tests.

1. It has an actual approach of length \(<\theta D\) to S, with open part in \(U-S\). Direct incidences are allowed.
2. In some child carrying the class, there is a connected ordinary restriction with at most \(z_0\) low sites, using any subset of the actual incidences to this child's labels. A nontrivial cut of the retained labels puts all retained old labels on the same side, and all its actual proper transverse prices are in \([b,Rb]\) for some \(b\ge\theta D\). There must be a crossing. Either side can use hubs, and even a restriction using only hubs qualifies.

**Theorem.** Under the family estimate [M radial_cut_power §8](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/radial_cut_power.md#8-a-simultaneous-bound-of-arbitrary-moment), for sufficiently large D the number counted is at most
\[
                         \boxed{t+C_{R,s,z_0}t/D^s.}                    \tag{1}
\]
The threshold and constant have the same guarded finite-order and signed inputs as M. No limit in R or s is taken at a fixed graph. The count is simultaneous across both alternatives, with no factor for the number of contacts in S, no bound on the old arity, and no comparability across b. If \(t\) has any fixed polynomial bound in D, take s larger than its exponent and use integrality to get at most t. The actual number of labels within one old class is still arbitrary.

## 2. Finite one-joint reduction

Choose one certificate per counted class, giving priority to the short approach. Consider one certificate of the second kind with at least two used old labels X. Call its connected ordinary graph Z. Its chosen cut is A versus B with \(X\subset A\), \(B\subset S\). Use just the indicated incidences. Set \(r=\lfloor a/2\rfloor+1\), taking a integral by rounding down.

Choose a shortest proper X-to-B path Q, measured in the test. Its length is at least b and for large D exceeds \(r+1\). Let K be the connected component, in the ordinary sites at distance at least r from X, containing Q's site at position r. Here distances start with a true label incidence and use only ordinary sites afterwards. The entire Q tail up to the last ordinary site lies in K. Indeed every prefix realizes distance from X by shortcut and loop erasure.

There cannot be two vertex-disjoint X-to-K paths in Z with distinct initial labels. Stop each at first hit of K and connect the two hits by a simple path in K. The result is a proper path between different labels of X of length at least \(2r>a\), impossible. Vertex Menger allowing deletion at the ends therefore supplies a single separator w. It is ordinary, because every label of X reaches K through the connected Z. It lies on the prefix through Q's r-th site. Thus its prefix cost \(p\le r\). This also covers a separator in K itself.

Take the component Z' of \(Z-w\) containing Q's last ordinary site. It has **no** X incidence, and no ordinary neighbors in Z outside \(Z'\cup\{w\}\). Keep all its indicated hub incidences, and make w a true boundary label in A. The cut still has a crossing, using Q's tail. Every proper w-to-B path now lifts by the same fixed prefix of cost p, since the prefix before w misses Z'. Every surviving A-hub to B-hub path is already real. The resulting cut has prices in \([b-r,Rb]\), loses no additional ordinary incidence and has strict order. Its labels lie in S together with **one** other site. If zero or one old label was present, use the old test unmodified and set \(p=0\).

This is a reduction of actual cuts, not an identification of a class in a graph assumed to avoid powers. All tested ordinary sets are mutually disjoint and miss the union of their new label sets. Their prefixes are in their own original children. In particular a restored path has no new internal hub or old label.

## 3. A virtual root costs at most one bank per circuit

Here is the finite counting step. Assume a subcollection of the second kind has, in its reduced tests, one fixed transverse pair per test with a run of consecutive prices of excess at least \((\gamma/2)d'\), where \(d'\) is the actual minimum at that pair. Lift the interval as in §2. Write \(l_i\) for the length of the lifted minimum path, whether or not that path is in the interval. Thus \(l_i=d'+p\) if w is used and \(d'\) otherwise. Its lifted excess satisfies
\[
              E_i\ge(\gamma/2)d'-r\ge(\gamma/4)l_i .
\]
Indeed \(l_i\ge b\ge\theta D\) and \(r\le\theta^2D/2\). For a short certificate keep its single actual price, of excess minus that price.

Draw the selected pairs on \(S\cup\{*\}\), representing every old endpoint by one virtual vertex *. Draw the short certificates as *-hub edges. There are no loops. There is at most one chosen edge per old class, even for a hub-hub choice. The resulting **multigraph is a forest**.

To prove this, take a simple circuit including a possible parallel pair. A circuit avoiding * is already a simple physical cycle of independent positive-excess intervals through different children. A circuit through * opens to an actual path between old labels in distinct classes. It uses only distinct hubs and disjoint ordinary parts, and it encounters no other label of L. Use the actual minimum paths defining \(l_i\) and the short certificates first. The old lower bound D applies. At most two short certificates occur, with total length \(<2\theta D\). Thus the other edges have total \(l_i\) at least \((1-2\theta)D\). Install their intervals instead, and close with **one** exterior interval at the two actual ends. The resulting simple cycle interval has signed excess at least
\[
               (\gamma/4)(1-2\theta)D - 2\theta D-F>0 .
\]
All intervals add on this same circuit. A consecutive interval of simple cycle lengths reaching twice its bottom must contain a dyadic. This contradiction proves the forest claim. It charges at most t certificates in total, including the short ones. In particular one cannot independently spend t on short approaches and another t on good transverse records.

The same argument gives a weighted obstruction even without a uniform positive excess. Every selected hub circuit has total signed excess strictly negative. A circuit through * has total excess strictly less than F before inserting the bank. No cycle in an artificial quotient is assumed to lift without checking the number and identity of the old endpoints.

## 4. Aggregate failures pay only the hubs and themselves

Call a selected reduced test failing if it has no pair as in §3. Take the sublist of **only those** f failures. The union Y of boundary sites of this sublist has size at most \(t+f\) by §2. Each transverse minimum \(D'_i\) is at least \(b_i-r\ge\theta D/2\) and the maximum is at most \(2R D'_i\). The low count is bounded by \(z_0\). Apply M's family moment (4) just to this sublist at ratio \(2R\), exponent s, tolerance \(\gamma/2\). Its strict test, ordinary disjointness, host order and label exclusions were checked above. For large D,
\[
            f(\theta D/2)^s \le \sum_{\rm failures}(D'_i)^s
                                \le C(t+f).
\]
Absorbing the f term costs a factor of two. The forest counts every remaining certificate. This proves (1). Applying the family estimate before reduction could instead charge an unbounded number of labels in just one failing class.

## 5. Consequences for actual entrances and ratios

Fix \(R_0\ge1\) before the thresholds. At all but \(t+O_{R_0,s}(t/D^s)\) old classes **every** actual child with that class has transverse minimum \(D_C\ge\theta D\) and an incidence e for which
\[
      \min_{f\text{ of opposite type}} p(e,f)> R_0 D_C .
\]
The two types here are actual old incidences and actual S incidences. If this fails, each incidence has a partner of maximum price at most \(R_0D_C\). The [finite extraction in Archimedes EntranceDetour §§1–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/780a8f715445b8be8958b5f22e436a8c36dfe0ac/Research/Erdos64/work/archimedes/EntranceDetour.md) keeps a transverse pair at cost of at most two lost stars with all proper maxima at most \(13R_0 D_C+2\). This qualifies in §1 with \(R=15R_0\) and \(z_0=3\). It needs no exterior path to a preselected hub. The expensive incidence can itself be on the hub side.

For any fixed J, also exclude a child with at most J hub labels and all individual different-group ratios at most \(R_0\). Treat its old class as one group and each hub as a singleton. A minimum spanning tree of the group-pair minima has largest weight \(b\ge D_C\) since the old group must attach. Splitting components below b gives a cut with minimum at least b. Along a tree route the proper-maximum triangle gives maximum at most \(J R_0 b+(J+1)a\), using the actual old-class hypothesis to change representatives. This is a numerical bound on actual maxima. No simultaneous tree concatenation is asserted. Take R large enough for both applications in the one theorem. This proves, with that same joint exception count, a genuine same-pair ratio \(>R_0\) in every such bounded-hub child, with **no bound on old arity or on t**. The bad pair can be hub-hub with small minimum.

In particular for bounded packing, large D leaves at most t exceptional old classes for both conclusions simultaneously. For arbitrary packing, if all classes have such a moderate certificate or a short approach, then \(m\le(2+O_s(D^{-s}))q\). This only counts disjoint ordinary interiors. It does not assert that their real endpoints can form one directed substitution on a bank route.

## Audit and next obstruction

The failure charge requires M's full simultaneous estimate, not its single-cut bound. Without it the finite joint and cycle proofs remain valid for supplied intervals. A repeated class cannot furnish two independent edges in this version. Large \(a/D\), failure of a cross minimum, and lack of a true exterior bank are explicit exits. The new count permits unbounded ratios and far-separated contacts of the same child. A high incidence maximum at common scale is weaker than an unbounded ratio at its own pair. [Finite controls](check_separator.py) test joint selection, actual lifts, small packings and explicit cycle reconstructions. They do not establish the guarded signed estimates.
