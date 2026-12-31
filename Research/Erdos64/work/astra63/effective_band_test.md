# An effective bounded-band packing argument at the first order

31 December 2026 UTC. Written proof with a terminating hierarchy of finite linear programs. This strengthens the effective fixed-deletion estimate by asking that the deleted sites hit only one **bounded** interval of cycle lengths. It uses [the relative switch projection](relative_switch_projection.md), [the finite-block marked law](apex_one_defect_band.md#4-what-comparisons-the-marked-limit-actually-uses), [the explicit girth estimate](explicit_girth.md), and [the incidence geometry](bounded_interval_packing.md#2-an-actual-decomposition-at-two-separated-lengths). The programs have not been run to a terminating cutoff.

## 1. Statement

Write \(N_3\) for the least order of a finite simple nonempty dyadic-free graph of minimum degree at least three, possibly infinity. For each integer \(L\ge4\) there is an algorithm returning an integer \(A\ge L\) such that the following holds. Let H be any finite 2-connected simple dyadic-free graph of order \(n\le N_3\), and let d count its vertices of degree below three. If S hits every cycle in H of length in \([L,A]\), then
\[
                            n\le A(1+d+|S|).                    \tag{1}
\]
Thus every inclusion-maximal vertex-disjoint packing in this interval contains at least \((n/A-1-d)/A\) members. The algorithm computes a coefficient for **all** such graphs. One possible outcome along the way is a genuine unrestricted counterexample, in which case (1) needs only its order. Another is infeasibility of a finite collection of explicitly specified rational linear constraints. The latter outcome places no upper bound on \(N_3\).

We use a simple observation about the order license throughout. Every simple dyadic-free graph on fewer than \(N_3\) vertices is 2-degenerate. On at most \(N_3\) vertices it has at most twice its order in edges: for \(v\ge4\) sum the bounds \(2(v-1)-3\) over its v single-vertex deletions, which count each edge \(v-2\) times. The smaller cases are direct.

We give all the finite tests first. A null test at a single finite level suffices, regardless of what would happen in larger programs. In the proof of termination we use all fixed comparison orders in a limiting argument only if no unrestricted example has ever been found.

## 2. Finite charts and consistency

We use the principle of [the boundary certificates](boundary_certificate.md#one-rational-program) of retaining a common degree distribution across cutoffs. Here we impose the stronger compatibility of rooted components themselves and use a separate two-cutoff path charge. At an integer level a use parameters, radii and degree cutoffs up to a, taking only statements whose specified data can be read at those cutoffs. Increase a successively from \(4L+1\). The relaxation is for a hypothetical H with
\[
             d+|S|\le n/a,\qquad H-S\ \text{missing }[L,a].
\]
For \(1\le j\le a\) write \(Y_j=S\cup\{v:\deg_H(v)>j\}\) and \(F_j=H-Y_j\). Give each surviving site the tag \(\deg_H v\), never recalculated as the cutoff changes. The variables are probabilities of rooted induced balls of radius r for \(0\le r\le a\) in \(F_j\), with tags in \([0,j]\), and with an additional symbol \(*\) for a deleted root. The intended root is uniform on **all** of H. These are finite lists, since every seen degree is at most its tag. Retain only connected rooted ball types, with all their vertices in the given radius, apart from the symbol \(*\). All event probabilities and expectations below are sums over the listed types, with a zero contribution from \(*\) unless specified.

Require nonnegativity, normalization, and consistent restrictions, both by decreasing the radius and by deleting sites whose tags exceed a lower cutoff and keeping the root component. Deleting the root gives \(*\). For equal radius this last operation includes trimming to that radius in the residual graph. Impose
\[
 \Pr_j(*)\le 1/a+4/j,\qquad
 {\mathbb E}_j[\text{root tag}]\le4,\qquad
 \Pr_j(\text{surviving tag below three})\le1/a.
\]
Exclude any ball type exhibiting a dyadic or a cycle of length in \([L,a]\).

Impose the mass transport equalities separately at each j. More explicitly, for \(2r+2\le a\), and each doubly rooted tagged type of the union of radius-r balls about a pair at distance at most r, equate the expected number at the first root to the expected number at the second root, respecting which site is distinguished first. All relevant data are seen within radius \(2r\) of either root. This list suffices for the usual mass transport identity on the resulting bounded-degree law when all r are taken, by summing the finer cylinder events and then extending from them. Each equality holds on actual finite graphs by counting the same ordered pairs.

### Small projections to the deleted sites

A site of \(F_j\) is marked at j if its degree there is smaller than its tag. Denote its event by \(M_j\). The root with two or more missing incidences at j has probability at most \(2\Pr_j(*)\), imposed as an inequality. For each \(i\le j\) and each dyadic \(p\ge4\) with \(p+1\le a\), impose
\[
     \Pr_j(\text{the root starts a simple path of length }p-2
          \text{ in }F_i\text{ with both ends marked at }j)
              \ \le\ 2p(i+1)^p\Pr_j(*).                        \tag{2}
\]
The higher cutoff j is used to check the marks, and the lower cutoff i only to bound neighborhood size. In particular the two limits will not be taken together.

For a finite witness, at each power p take a maximal family of p-edge paths between **different** \(Y_j\) sites with pairwise disjoint open interiors in \(F_j\). The projected graph on \(Y_j\) is simple and dyadic-free by doubling and multiplication, so has at most \(2|Y_j|\) edges. At price two this directly bounds the sites with more than one missing incidence. At larger p a path of (2) either closes a forbidden cycle at a common label or must meet the interiors of the family. Those sites in \(F_i\) have at most \((i+1)^p\) possible starting sites per such intersection. This proves (2). No finite projection at price p requires disjointness from a family at another price.

### Seeing a finite cycle

Let \(T=2^{48},\ C_g=2^{2^{39}}\) from [the explicit girth bound](explicit_girth.md). That proof applies for \(n\le N_3\): its only use of a smaller-order comparison is 2-degeneracy of projections on strictly fewer sites. Put \(w_{jr}\) equal to the probability of a surviving root at distance at least r in \(F_j\) from every vertex on a cycle of length below T there, including infinite distances. In particular \(w_{j0}=1-\Pr_j(*)\). Impose, for \(r+T+2\le a\),
\[
              w_{j,r+1}\le C_g(\Pr_j(*)+1/a+w_{jr}-w_{j,r+1}).
                                                                    \tag{3}
\]
The indicated set of sites at distance at least \(r+1\) induces girth at least T in H, has at most d original low sites, and has its exterior neighbors among \(Y_j\) and the distance-r layer. This proves necessity. The large value of T may delay the first use of this test.


## 3. Incidence tests at one cutoff

For \(X=F_j\) use the [short-class decomposition](bounded_interval_packing.md#2-an-actual-decomposition-at-two-separated-lengths). Edges are equivalent if equal or on a common cycle shorter than L. At \(a>4L\) this is transitive, a nontrivial class is 2-connected of circumference below L and diameter at most L, and distinct classes meet in at most one site. A trivial class is called a bare edge. Denote by I the bipartite incidence graph between class centers and sites belonging to at least two classes, called ports. It has no cycle with at most \(a/L\) centers by lifting a shortest one. These facts use the forbidden interval in X, independently of any order comparisons.

The following quantities are normalized per original site:
* \(z_j\) is the sum of \((2-d_I)_+\) in I, divided by n. Only centers can contribute.
* A good class is nontrivial with exactly two ports x,y, both bivalent within it. All its nonports have degree in the class at least three and equal to their tags. Require its actual simple x,y path menu to have a unit change and maximum at least twice its minimum plus two. Let \(t_j\) count good classes divided by n.
* Let \(u_j\) count edges of X not in good classes, divided by n.

These are expectations of local quantities. Divide a center's contribution equally among its physical sites, and an edge's contribution equally between its ends. There is no independence hypothesis on these quantities. All the tests on a class are finite at fixed j. One can read the whole class by finding the short cycles containing an incident edge. For incidence neighborhoods out to distance b it suffices to inspect the physical ball of radius \(10(L+1)(b+4)\), including tags at all visible sites and ordinary edge incidences to test the port counts. Use a test only when its required radius is available. Invalid local class data may be given probability zero whenever they violate one of the preceding necessary facts.

### A charge on the good classes

Set \(P=L^2,\ C_0=2P(P+1)\). At \(a>(2P+3)C_0\) impose
\[
         \tfrac32 t_j
             \le u_j+2(1+C_0)(\Pr_j(*)+\Pr_j(M_j)).             \tag{4}
\]
Indeed compress all good classes **in H** to edges at their ports. Their interior stars are complete in H by the tag test. Every compressed edge is on a circuit since H is 2-connected. To see the exterior return, start with an outside incidence at x and reach y after deleting x. Until the first hit at y this path misses the open class. It projects through any further good class at its two ports. A simple circuit in the compression, possibly a parallel pair, lifts simply with independent price choices.

If it contains g good edges and b other edges, \(2g\le b+C_0\) by the [serial payment](variable_apex_bands.md#3-a-serial-payment). Explicitly all through prices are at most P by the vine bound. If \(g\ge P\) reserve P unit pairs giving width P at lower price at most \(P^2\), then add the extrema of the other good menus by overlapping translates. A nonnegative excess over twice the lower price would force a dyadic. For \(g<P\) the estimate is automatic. On a circuit missing \(Y_j\), we have \(\frac32 g\le b\). Otherwise \(g<2C_0,\ b<3C_0\), so this lifts in X to a cycle through more than one class of length less than a, impossible.

Split a uniformly chosen even edge set of the compression into edge-disjoint simple circuits. Each cyclic edge occurs with probability one half and each other edge never occurs. Each circuit meeting \(Y_j\) can be charged to a different included edge incident to \(Y_j\). These edges of H lie in the induced graph on \(Y_j\) and the marks, so there are at most \(2n(\Pr_j(*)+\Pr_j(M_j))\) of them. Averaging proves (4).

### A quantitative test for branching

Choose positive integers \(E,r,W\) and a rational \(0<\alpha\le1\). Test each nontrivial center B for these properties.

1. The sum of the degrees in X of its sites is at most E. Two distinct ports have two passage prices in B differing by one or two.
2. In each direction out of B there are at least \(s=100(E+2)\) incidence nodes of degree at least three within distance r, excluding B and its immediate neighbors. Count in the incident tree ball, using the first neighbor to specify each direction.
3. Within incidence distance \(4r+10\) of B there are at most W centers including B itself.

Let \(\rho_j\) be the probability of lying in at least one such center. Use
\[
 R=1+\lceil100EW/\alpha\rceil,\quad R_0=P+4R.
\]
Let h be the explicit integer of [the high-girth switch bound](relative_switch_projection.md#5-consequence-at-large-girth) at \(R_0\). Impose
\[
                         \rho_j\le\alpha+2EW z_j               \tag{5}
\]
when
\[
 a>100L(r+R+10)+(8h+2)(P+4R),
\]
and the required local radius is available. At each finite level take \(E,r,W\le a\) and numerator and denominator of \(\alpha\) at most a. Equivalently enumerate these tests by any effective nested exhaustion.

Here is the justification, with explicit bounds on the small components. If (5) fails choose qualifying centers greedily at mutual incidence distances greater than \(4r+10\), and then keep one of the two possible step sizes. This gives
\[
               m\ge \rho_j n/(2EW),\qquad m>z_j n
\]
such centers with a common step and pairwise disjoint vertex sets. In each keep just the indicated two ports as tips and remove all its edges and all its other sites from X. In I delete the chosen centers and the deleted port nodes, keeping the remaining nodes even when no longer ports. The new sum of deficits from degree two is at most \(z_j n+2Em<(1+2E)m\), charging degrees of the removed nodes.

Every remaining class loses at most one site by separation and the one-site intersection rule. It therefore remains connected, with a bare edge possibly reduced to one site. Thus all surviving port nodes of an incidence component with a tip belong to the same physical component of the remaining graph. A physical component on at most R sites containing a tip has an associated incidence component with at most R port nodes, necessarily a tree by girth. The tree contains the s counted branches in that tip direction. Paths to them and their incident edges are unaffected by other selected centers by separation, and any return to another deleted port of their own center would contradict the tree ball. This tree has deficit at least \(s+2\) by the tree degree sum. Distinct such physical components need different trees. Hence there are fewer than \(m/25\) small physical components with tips.

Use each such component as one part. In every larger component take a maximal set with mutual distances greater than \(2R\) and assign sites to nearest centers with common tie order. Each part has a spanning tree of radius at most \(2R\) and contains the radius-R ball, hence at least R sites. This adds at most \(n/R<m/25\) parts. Ignore small components with no tips. The resulting **disjoint physical trees** cover all tips.

The chosen centers give m edges between these parts. A circuit of i edges, including a loop or parallel pair, lifts by the tree turns and the chosen passages to a physical simple cycle of length at most \(i(P+4R)\) in X. A repeated contact needs a turn of length zero. In a loop the two tips are distinct. Each lift uses more than one original short class, by removal of all edges of each chosen class from the trees. Thus the graph on parts is simple of girth greater than \(8h+2\). With fewer than \(m/4\) vertices it has a nonempty subgraph of minimum degree at least three. Its order is at most \(n\le N_3\). The disjoint trees, private selected passages and common price step satisfy precisely the high-girth switch bound at \(R_0\). This contradiction proves (5).

The tests above are finite linear inequalities in the chart probabilities. The selection of centers and physical trees was used only to prove their necessity.


## 4. The algorithm and its termination

At each a first check whether there is any unrestricted counterexample on at most a sites, a finite calculation. If so return \(A=a\), since \(n\le N_3\le a\). Otherwise solve the finite rational linear feasibility problem above. On infeasibility return \(A=a\). All tests were necessary for a violation of (1), proving the soundness of this second return as well.

Suppose the algorithm never terminates. There is then **no finite unrestricted counterexample**. In particular every finite one-defect example is impossible, by identifying two copies at its defect if needed. This implication is only used to prove eventual termination, not in validating any displayed finite test. It supplies all comparisons in [the finite-block marked law](apex_one_defect_band.md#4-what-comparisons-the-marked-limit-actually-uses). One could equally use [the variable-aperture proof](variable_apex_bands.md#2-preliminary-inputs-and-the-marked-setting) on its marked event.

For each level take one feasible set of probabilities. By diagonal subsequence compactness of the finite simplices obtain limiting probabilities for every fixed tagged ball and cutoff. The compatibility equalities give a law of nested rooted charts, equivalently the elementary inverse limit of consistent finite probability spaces. Here are the details needed with unbounded degrees.

* The deleted-root probability at j is at most \(4/j\) in these limiting probabilities, so the root survives at all sufficiently high cutoffs almost surely. Starting there, the connected rooted graphs of all radii at cutoff j embed by the prescribed restrictions into the subsequent graphs as the lower-tag rooted components. Representatives can be chosen successively by identifying that rooted component with the preceding representative. The choice of isomorphism makes no difference to any finite chart. Degree tags of already present sites never change. The increasing union F is a connected locally finite rooted graph because every vertex degree is bounded by its finite tag. Each fixed ball and its finite degrees stabilize, by induction on its radius. Its root tag has expectation at most four. These assertions also construct the law of F by the limiting ball types.
* F is unimodular. Indeed the cylinder equalities at every fixed j give mass transport, with the deleted symbol contributing zero. To pass to F, first use pairs at distance at most r with the radius-r balls at both ends bounded by b sites, testing a prescribed doubly rooted type. The sums are bounded by b and converge by stabilization. Then extend from these finite types by the usual monotone class argument and increasing the size and radius bounds. Thus any root-null set of tagged vertices is absent throughout the component almost surely: a bounded mass transport to nearest members proves this or one may use the distance-bounded tests successively.
* The root now has tag at least three. Its degree falls below its tag by at most one, by the missing-incidence test and \(4/j\to0\). A vertex is marked if it has this drop of one. The assertions hold throughout F by transport. In particular bivalents are marked and smaller degrees absent. For each fixed p, a putative path between distinct marks of length \(p-2\) starting at the root would have finite maximum tag i on that path. Its ends remain marked at every sufficiently high j. For each fixed i, (2) tends to zero as \(j\to\infty\), so this event is null. Take the countable union in i and all dyadics p, and use transport again. Thus adding one fresh common neighbor to all marks preserves dyadic avoidance. Every cycle of F has length below L and every nonbridge block is finite, since arbitrarily distant vertices in a locally finite infinite block would lie on a long cycle.

The finite-block marked law eliminates the marks under exactly these hypotheses and the finite comparison license above. Equivalently its arguments use the physical marked graph, the common neighbor and finite genuine comparisons. There is no requirement here that a feasible system actually be the local limit of finite hosts. In particular \(\Pr_j(M_j)\to0\) by stabilization. The graph F has minimum degree at least three.

Every component seen at the root has a nontrivial block almost surely. Indeed for fixed r let j increase in (3). The limit \(w_r\) satisfies \(w_{r+1}\le C_g(w_r-w_{r+1})\). Letting r increase gives limit zero. Thus there is a finite cycle in the component.

In F the short classes are exactly the nonbridge blocks and the bridges. Every nonbridge block has at least two bivalents, since a block with fewer would contradict the finite comparison. Each bivalent is a port by the full degree. The incidence tree has minimum degree two, as also each bare edge has both endpoints as ports. It follows that \(z_j\to0\). Indeed the local contributions converge by stabilization and are bounded by twice the root tag, of finite mean. The quantities \(t_j,u_j\) converge similarly to the analogous quantities t,u in F.

If branching occurs with positive probability in that tree, every direction from every center contains arbitrarily many branching nodes on that invariant event, almost surely. Otherwise there would be an infinite unbranched tail from a last branch node. Each actual port sends one unit to nearest branch nodes, sharing ties, and sharing any amount addressed to a class center equally among its finite set of sites. Infinitely many tail ports have the same unique recipient branch. This violates mass transport and absence of root-null sets throughout the component.

Choose any nontrivial center on this branching event. Two bivalent ports offer a step of one or two by [the movable-end lemma](movable_step.md). For a sufficiently large E its total degree bound holds. For this E some finite r suffices to see s branches in each direction, and some finite W bounds the relevant larger ball. By countable exhaustion and visibility at the root some fixed \(E,r,W\) therefore give positive root probability of this center event. But (5) at these fixed parameters gives limiting probability at most \(\alpha\) for every positive rational \(\alpha\), since \(z_j\to0\). This is impossible.

The remaining incidence tree is a double ray. Every nontrivial center has just two ports, which must be its two bivalents. Its other sites have full stars. Its through prices satisfy the unit and margin tests by the finite comparisons, for example [the ordinary unit](unit_passage.md) and [the three-edge margin](full_third.md) on this finite block. Thus every nontrivial class is good. A physical site incident only with bare edges would be a branch, so each site belongs to at least one good class. In particular \(t>0\). Each end of a bare edge is incident to one good class, with at most one bare edge there. Hence \(u\le t\) by counting the two port incidences per good class. More explicitly, at the root the number of bare incidences is bounded by the number of its port incidences to good classes, whose expectation is \(2t\) by sending one unit per such port equally among the sites of its good class.

Taking limits in (4) now gives \(3t/2\le u\), a contradiction. The algorithm terminates.

## 5. Scope

The two-cutoff constraint (2) prevents a hidden dependence on the degree tail in a finite-state search. There is no fixed maximum degree or explicit rate for discarding a vanishing fraction of incidences. Likewise the shortage of branching is recorded by actual forbidden center frequencies, not by assuming that a locally consistent array is realized by a finite graph. The only first-order license used by the program is the coefficient two on smaller projections. All comparisons on the law are used under the separate assumption of an infinite run with every unrestricted census empty.

The result supplies a computable packing coefficient at every fixed lower threshold L, even at a finite unrestricted first obstruction. It does not supply a closing threshold L, a small numerical coefficient or simultaneous routings across different packed intervals.


[The checker](check_effective_band.py) and [receipt](check_effective_band.txt) test radius and degree restrictions, doubly rooted incidence counts, equal-price path flags and the incidence-tree degree formula on small simple graphs. No limiting law or level of the full program was certified by these bounded checks.
