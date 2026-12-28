# Adjusting the two starts of a four-contact region

**Finite comparison.** Let K be simple, 2-connected, dyadic-free and of order below the one-defect minimum N. Let \(L=\{x_0,x_1\}\) and \(R=\{y_0,y_1\}\) be disjoint. All sites off these four have degree at least three. Use \(d_{ij},M_{ij}\) for the minimum and maximum real simple lengths from \(x_i\) to \(y_j\), allowing visits to the other two sites. For any integer start charges \(p_i\),
\[
       \sum_{j=0,1}\max_i(2p_i+M_{ij})
             \ \ge\ 2+2\sum_{j=0,1}\min_i(p_i+d_{ij}).           \tag{1}
\]
In particular, if
\[
                      d_{00}+d_{11}=d_{01}+d_{10}                \tag{2}
\]
then **some crossing has \(M_{ij}\ge2d_{ij}+1\)**. Indeed choose \(p_0-p_1=d_{10}-d_{00}\), making the two adjusted minima in each column equal. If every maximum were at most twice its own minimum, (1) would be impossible.

The two estimates use different scores on the same paths. No vertex of the graph is given a formal length in a cycle test. This is a use of the [separator budget](core_budget.md) under its local hypotheses. We give the transfer details because K need not be an extremizer of the ordinary detour problem.

## The physical chain and the local licenses

For ordering only, add a source adjacent to both x sites and a sink adjacent to both y sites. This auxiliary graph is 2-connected, since K is. Use the [ordered separator construction](overlap_inner.md#the-separating-pairs-in-a-2-connected-graph) and [assignment of the components on a pair](pair_pockets.md#where-the-omitted-components-go). Take a maximal chain of two-site separators between the artificial ends, excluding the ends themselves. The extreme pairs are L,R, since they are separators comparable with every other such pair. Use the [disjoint interval geometry](disjoint_core.md#the-intervals) and [overlap geometry](overlap_run.md#geometry-of-an-overlap). Their ordering steps use only this auxiliary 2-connectivity and 2-connectivity of the core. In particular:

* Resources entirely on a pair (an edge or a connected component attached there) supply a positive rung between those two sites and can be separated from the adjacent intervals. Use a longest such rung when available.
* After this separation, an interval between disjoint consecutive pairs is a four-port cell with no within-pair edges, a 2-connected cap on adding both pair edges, and no separator of its crossings of size at most two apart from the two sides. Any other separator there would refine the chain. A consecutive overlap has a stationary site and a moving part. Either the stationary site is isolated in the interval or the [active overlap](active_overlap.md) hypotheses hold.
* All sites internal to a cell or a moving part have the required physical incidences. An interior site cannot be a mark from either extreme pair by the interval property. In a run with isolated stationary sites, a site introduced and then dropped before the next rung or active or disjoint step has all its incidences within the corresponding whole rail.

In these comparisons the only earlier minimality input on private approaches is available directly. A connected set of full interior vertices with just two outside neighbors gives through maximum at least twice minimum minus one. Strip up to two end leaves and use the [ordinary three-edge bound](full_third.md). Two leaf ends cannot coalesce, by the 2-connectivity of K and the full interior. A single direct edge satisfies the bound as well. The [three proper maxima](three_port_sums.md) comparison for a connected full set with three neighbors uses precisely this two-neighbor estimate and the connectivity of the pieces. It is therefore licensed with K below N. These facts also apply when the exterior sites of a tested interior piece include a site inside a cell. We do not assume the capped cell is itself dyadic-free.

## Transport with unequal starts

At each current pair use prefixes in K from either original x site. A clean prefix avoids the other current site. Let \(f_i\) minimize length plus the charge of the starting site over clean prefixes. Let \(F_i,U_i\) maximize length plus **twice** that starting charge over clean and unrestricted prefixes respectively. Use \(Z=f_0+f_1\) and the [transport quantities](full_transport.md#two-estimates-at-the-same-cut)
\[
 \begin{split}
 H&=F_0+F_1-2Z,\quad \Phi=\max U+\min F-2Z,\quad
 \Psi=U_0+U_1-2Z,\\
 I&=\max(\Phi,H+1),\qquad O=\min(\Phi,\Psi-1).
 \end{split}
\]
Trivial prefixes before using any resource on L give \(f_i=p_i,\ F_i=U_i=2p_i\). Thus \(H=\Phi=\Psi=0,\ I=1\).

List the rungs, active overlaps and disjoint cells in order. Each satisfies \(O'\ge I\), and across every gap of the remaining consecutive rail moves \(I'\ge O\). Here primes denote the quantities after the step. To check the two different scores, extending any prefix adds exactly the new physical length to its old score, in either convention. Only inequalities on minima update Z, and all lower estimates of maxima use entire previously available prefixes with the same maximizing convention. No subtraction of a path-dependent initial weight after concatenating is needed. More explicitly:

1. A rung leaves the clean data unchanged and gives \(\max U'\ge1+\max F,\ \min U'\ge1+\min F\), retaining both old unrestricted options. These give \(O'\ge I\).
2. A run of isolated-stationary moves uses the [private rail calculation](paid_rails.md). On a moving rail with minimum D and maximum B the bound is \(B\ge2D-1\). A fresh final site on that rail permits the unrestricted prefix on the other rail to be used cleanly when the latter does not move. When both move, both unrestricted prefixes extend cleanly, in separate choices. The calculation gives \(I'\ge O\) in each case, with no requirement on the difference between the two original starting charges.
3. For the other overlaps, [the through comparison](active_overlap.md#consequence-for-transport) gives \(\Psi'\ge\Phi+2,\ \Phi'\ge\Phi\), and \(\Phi'\ge\Phi+2\) if \(\max U=\max F\). The shortest comparison there is \(Z'\le Z+D\) for the moving minimum D. Since the scores are integral, \(I=\Phi\) or else \(\max U=\max F,\ I=\Phi+1\). Both cases give \(O'\ge I\).
4. For a disjoint cell use A for the smaller matching sum of its proper minima (paths avoiding both unused ports). Thus \(Z'\le Z+A\). The [matching alternative](unprotected_matching.md) and [its algebra](transition.md#the-quantity-to-carry) give \(\Phi'\ge\Phi\). An unrestricted prefix extends using a proper path out of its end. A clean prefix may extend by an unrestricted path. Prescribe an input attaining \(\max U\) in the [one-unit bound](unprotected_input.md#two-applications) to get \(\Psi'\ge\Phi+1\). If \(\max U=\max F\), prescribe instead the output minimizing \(F'\) in the reversed comparison. This gives \(\Phi'\ge H+1=\Phi+1\). In this case the complementary [charts](chart_ports.md) extend the two clean prefixes to different outputs by paths of summed length at least \(3A\) in two separate uses. Hence \(\Psi'\ge H+A\ge\Phi+2\), proving \(O'\ge I\) also when \(I=\Phi+1\).

The first and last moves are listed steps. For example if there is no rung at L, a first overlap with isolated stationary site would leave the departing site and its rail attached only through the arriving site, contradicting 2-connectivity of K. Use the same argument in reverse at R. There is at least one listed step since the extreme pairs are disjoint. A single disjoint cell needs only its own estimate. Thus at R we have \(O\ge1\) and \(\Psi\ge2\). There \(U_j\le\max_i(2p_i+M_{ij})\) and \(f_j\ge\min_i(p_i+d_{ij})\), which proves (1).

The graph arguments here retain the earlier physical detour and computer-assisted dependencies. In particular a disjoint matching is used for two numerical comparisons and branch labeling. The two maximizing paths contributing to (1) need not exist disjointly. See [the application to consecutive cuts](double_cut_coverage.md).
