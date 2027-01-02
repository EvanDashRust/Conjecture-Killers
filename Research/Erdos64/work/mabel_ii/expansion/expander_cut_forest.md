# A full incidence forest using only proper prices at unbounded arity

2 January 2027 UTC. This strengthens [the full incidence forest](label_forest.md) by replacing its cap on prices with intermediate label visits by the maximum over **proper** passages only. The number of labels can grow. A separate near-label count is paid in the lower threshold. The proof uses the [central-ear separation](expander_cut_many.md#8-any-rail-and-any-distant-subset) and [the simultaneous two-level argument](radial_cut_linear.md#2-simultaneous-cuts-with-one-projection-count), with their own dependencies. Without the latter a logarithmic label payment suffices.

## 1. Result

Take the physical regions \(Z_i\) and actual label sets \(L_i\) of [the incidence test](label_forest.md#1-the-actual-incidence-test). Thus the \(Z_i\) are disjoint connected open graphs off a common set of labels, and each actual comparison \(F_i\) consists of one such graph with just its own chosen boundary incidences. It is simple, dyadic-free, of order strictly below the numerical one-defect threshold N. All real comparisons lie in one simple dyadic-free host, with no numerical order requirement on the entire host. Count \(z_i\) low sites in the open graph using all these incidences, \(k_i=|L_i|\ge2\), and write \(D_i,P_i\) for the least and greatest proper prices over all different pairs in \(L_i\). The open interior of a proper passage is nonempty and entirely in \(Z_i\).

For every fixed \(R\ge1\), the bipartite graph between all indices satisfying
\[
                 \boxed{\displaystyle
                       P_i\le RD_i,\qquad
                       D_i\ge A_R(1+z_i+k_i)}                   \tag{1}
\]
and all their actual labels is a forest, for a sufficiently large finite \(A_R\). In particular every nonempty sublist of these indices obeys
\[
                        \sum_i(k_i-1)\le
                              \left|\bigcup_i L_i\right|-1 .
\]
There is no extra requirement \(k_i=O_R(1)\) and the allowed ratio R is the same at arbitrarily different physical scales. Replacing \(k_i\) in (1) by \(k_i\log(2P_i)\) only needs [the single-level separation](expander_cut_many.md#8-any-rail-and-any-distant-subset) in place of the simultaneous input.

## 2. Separating distant labels when a bounded list is nearby

We prove the requisite two-level variant. Use the graph on Z and L of [the rail test](expander_cut_many.md#8-any-rail-and-any-distant-subset). Let \(d\to\infty\), all proper prices at most \(Rd\), \(z+|L|=o(d)\). Take any proper Q and any interval J of ordinary sites along it. Suppose F is a subset of L at **restored graph distance** at least \(\kappa d\) from J and \(|L-F|\le B\), for fixed \(B,\kappa>0\). Then the maximum number of disjoint paths in Z from J to neighbors of F is \(o(d)\). No assertion of this stronger form with arbitrarily many labels near J is needed.

Indeed suppose there are \(\Omega(d)\) disjoint paths. Apply [the first branch extraction](expander_cut_many.md#2-many-exits-would-give-private-branches) with the [rail modifications](expander_cut_many.md#8-any-rail-and-any-distant-subset), \(\theta=\gamma\kappa/10^5\), and scale d. It uses only the geometric hypotheses and the small open low count at this stage. We have \(t=\Theta(d)\) disjoint connected branches \(U_j\), with distinct joints \(v_j\) within Z-distance \(\theta d\) of J, missing J, all the joints and the bounded set S of the extraction. All open stars are kept in the tests with contacts \(v_j,S,L\), including an actual incidence to F. Drop branches with an open low site, costing \(o(d)\). All proper passages between distinct contacts cost at most \(2Rd\) by [the local cap](expander_cut_many.md#3-all-local-prices-are-bounded-before-any-label-fold).

Put \(S'=S\cup(L-F)\) and use distance to J **in the graph with all actual labels restored**. This distance is 1-Lipschitz on every tested physical edge, even those reaching nearby actual labels. The list \(S'\) has bounded size. We give the details for applying [the simultaneous estimate](radial_cut_linear.md#2-simultaneous-cuts-with-one-projection-count) to one of the following lists of branches.

* If some contact in \(S'\) is at distance at most \(\kappa d/3\), keep \(v_j\) in the ordinary open set, with just the edges incident with \(U_j\). Divide the contacts \(S'\cup F\) at an empty open interval of distances in \([\kappa d/3,2\kappa d/3]\) of length at least \(\kappa d/(3(1+|S'|))\). Place contacts at the lower endpoint on the near side and at the upper endpoint on the far side. Both classes occur by the near contact and the incidence to F. The transverse minimum is at least that interval length, and the maximum at most \(4Rd\) by splitting at \(v_j\) if present. The open low count is at most one.
* Otherwise keep \(v_j\) as the sole label of one class and all remaining contacts as the other class. The ordinary open graph is \(U_j\). The minimum is at least \((\kappa/3-\theta)d\), the maximum at most \(2Rd\), and the open low count zero.

Pick a list of linear size. In either list the interiors are disjoint from all labels in that list, and all tests are in the original graph of strict order. The individual label counts are \(o(d)\) and the number of **different** names is \(O(d)\), even counting the separate bases. Hence the aggregate hypothesis in [the simultaneous estimate](radial_cut_linear.md#2-simultaneous-cuts-with-one-projection-count) holds by \(d\ln(2d)=o(d^2)\). All but \(o(d)\) tests have true proper intervals at fixed label pairs of excess at least \(\gamma/2\) times their transverse minimum.

In the first list there are at most \(|S'|(|S'|+|F|)=o(d)\) possibilities for the true ends. Two equal pairs give a forbidden dyadic by adding their intervals on one simple cycle. In the second list use the short Z approaches to J. None meets another branch of this list: every S contact of such a branch is farther from J than \(\kappa d/3\), even in the restored graph. The sole other access in Z is the branch's own joint. They also miss every possible second endpoint, since they stay in Z and within \(\theta d\) of J. Group the approach feet in boundedly many bins of span at most \(\theta d\). Two indices with the same bin and same second endpoint exist by \(|S'|+|F|=o(d)\). Their joints have an actual simple connecting path of cost at most \(3\theta d\) outside both open branches, avoiding the common second endpoint. Join the approaches along the bin and erase loops. The sum of the two interval excesses more than pays this connector, giving a forbidden dyadic. This proves the desired \(o(d)\) cut by Menger.

## 3. Keeping one actual geodesic and all of its label visits

Argue on a sequence denying (1) as \(A_R\to\infty\). For each chosen incidence cycle, handle one region at a time. Drop indices on the parameters of the current region, so \(D\to\infty,\ z+k=o(D)\) with \(P\le RD\). Uniformity over all regions follows by selecting any one failing sequence.

Choose any different labels x,y of this region, and a shortest x-to-y path Q with all actual labels restored. It has length between D and \(RD\) by splitting at the label visits and using the available proper x,y path for the upper bound. In the restored graph different labels always have distance at least D by the same splitting. Mark as near all labels at restored distance at most \(D/10\) from Q. There are at most \(1+5R/4\) such labels. Indeed choose a closest Q site for each. The Q portions between any two chosen sites must have length at least \(4D/5\), or the two actual labels would be too close. All labels visited by Q are near.

Split Q at the labels it visits. Each of at most R segments is a proper passage. Use §2 on each with \(d=D\), J its whole open part and F all labels other than the near ones. We may take \(\kappa=1/10\). Taking the union of these cuts gives \(T\subseteq Z\) of order \(o(D)\). No component of \(Z-T\) meeting the surviving ordinary sites of Q can see a far label. In the logarithmic version of (1) this same conclusion follows by [the single-level estimate](expander_cut_many.md#8-any-rail-and-any-distant-subset).

Keep these components, restore T and all near labels, and take the induced graph on the retained sites within the tested region. Take the connected component containing Q. The whole path Q is retained since its label sites were near and all cut sites were restored. Every surviving unmarked ordinary site off T retains its entire original star. Only T, the near labels and the original low sites can contribute to the low count, so this count is \(o(D)\). Every path between any two of the retained labels has price \(O_R(P)\), even allowing intermediate label visits: every segment between successive visits is proper in the original graph and there can be only \(O_R(1)\) segments.

This retention uses a different actual subgraph for each requested pair. It does not assert that several different geodesics in one region can be equipped simultaneously. One pair per visited region is enough.

## 4. A positive value on a genuine route

In this retained graph take the chain of blocks between x and y. Its block sections on Q are all shortest between the respective contacts. Freeze the whole Q passage in each block containing a label, and use variable intervals on the remaining runs of blocks, as in [the original fixed-visit proof](label_forest.md#2-a-route-with-fixed-behavior-at-every-label). Only \(O_R(1)\) blocks are frozen: a label can occur in at most two blocks of a simple chain. Their entrance-to-exit maxima are \(O_R(P)\) by extension along the rest of the chain. Each block has \(o(D)\) low sites by the strict one-joint comparison. Thus the frozen cost is \(o(D)\) by the guarded arbitrary-terminal estimate, counting a bridge at cost one. Each intervening run is label-free and has \(o(D)\) low sites, using the same comparison on the whole run. Its maximum is \(O_R(P)\). All these applications are inside an actual subgraph of the original strict-order test.

Applying the connected signed estimate on the boundedly many runs and adding the true frozen costs gives total value at least
\[
                      \gamma |E(Q)|-o(D)>0 .
\]
A run contributes its interval excess, a frozen edge contributes \(-1\). All choices keep all actual label visits fixed. This is stronger than an unspecified interval in the whole x,y menu.

For completeness, take a simple cycle of the original incidence graph and use this construction separately at each visited region. Compress each chosen variable run to a single edge and keep all frozen edges. The resulting value-weighted graph is even since all incidence ends are paired, **including** at any unplanned shared label visited on one or more routes. Its total value is positive. Decomposing it into simple circuits gives one of positive value. Lift only that circuit, expanding its variable edges inside their private runs. They contain no extra labels, and never meet retained sites of their own route off their ends. The open supports of different regions are disjoint. Even a parallel pair lifts to a simple cycle of at least three edges, since the actual graph is simple and edges of different regions are distinct. With all actual choices made independently on this simple cycle, the prices cover a whole interval whose maximum exceeds twice its minimum. This gives a dyadic, impossible. It proves (1).

The lifting argument is the [physical circuit step](label_forest.md#3-from-an-incidence-cycle-to-one-true-cycle). It never treats the original concatenation through potentially repeated labels as a simple cycle.
