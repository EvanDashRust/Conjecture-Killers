# A finite bound with arbitrary omitted exterior vertices

2 January 2027 UTC. This uses a smallest unmarked occurrence **inside** a fixed decomposition to cap the lengths to be packed. The two packing rounds no longer cost a power of the ambient order. This estimate is complementary to [SecondPacking](SecondPacking.md), which counts physical volume rather than maximum price.

## 1. Theorem

Let X be a simple dyadic-free graph of order at most the numerical one-defect cutoff N. Let F be a true subgraph with two different poles, 2-connected on adding their edge, or a single edge. Take \(S\subseteq V(X)-V(F)\), \(|S|=s\). At all but z internal sites require degree at least three in the graph of F and the actual incidences from F to S. Other X edges are not needed. In particular an interior bivalent outside the exceptions has a neighbor in S. Allow arbitrary multiplicities of the **use** of a given S site, without parallel edges.

Let k be the number of different actual terminal lengths in F, and m their maximum. With
\[
 \begin{split}
  L&=10^{120}(k+2)^{134},\qquad P=10^{400}k^{300},\\
  Q&=10(L+k+10)(P+1),\qquad A=8Q^2+8,\\
  E&=4+z+4sA+4(s+4sA)A,
 \end{split}
\]
we have
\[
                  \boxed{m\le1000(E+1)kQ
                         \le 10^{2700}(k+2)^{2171}(1+z+s).}     \tag{1}
\]
The exponents are loose. There is no hidden upper bound on the order of a support in terms of its through maximum, and neither of the two original-scale analytical inputs of SecondPacking is used here. We use the finite decomposition, graph and weighted inputs of [PolynomialMarked](PolynomialMarked.md) and [InteriorAlphabet](InteriorAlphabet.md).

The completion hypothesis is important. A branch that attaches at one joint of the terminal block but has edges into S cannot be ignored in the degree accounting. One application is an ordinary connected interior all of whose sites lie on some proper passage between two given exterior labels. Adjoin just those two labels with their actual incidences and count every other forbidden exterior site in S. Every edge of F is a true edge.

## 2. Two capped packings

Take the two successive packings of [SecondPacking §2](SecondPacking.md#2-the-two-different-packings), in each case only for prices \(2,4,8,\ldots\) through A. The first goes between different S sites, the second between the first paid interior sites J and S. Interiors in the first round use only F sites and edges, and in the second use only F sites off J. We use actual incidence edges at S. The packing in each round has disjoint open parts and is maximal jointly across the tested prices.

At one price the projection is simple and dyadic-free by the equal-price lifts. Its order is strictly below N whenever any path is available, since all the projection sites are in X and one internal site is outside the label set. Thus at most twice the number of labels occur as edges. Summing the **lengths** over the geometrically spaced prices gives
\[
                        |J|\le4sA,\qquad
                        |B|\le4(s+|J|)A
\]
for B the second set of paid interior sites. Mark \(J\cup B\), the z exceptions, and any four sites of F (taking all if smaller). There are at most E marks. The marks need not have bounded degrees.

## 3. A first violating occurrence would already be small enough

Use the reduced network decomposition of F with the two poles as in CleanPrices. An occurrence means the open network including its poles. A mark counts for that occurrence if it is **internal**, so an occurrence with no counted mark can have marked poles. Each occurrence has through price count at most k by extending over its ancestors. Every unmarked internal bivalent has a true S incidence. The initial four marks ensure that a network with no counted mark has order plus one strictly below N, since at least two of those four sites are absent. Cases of fewer than four original sites are immediate.

Claim that every occurrence with no counted mark has maximum at most P. Otherwise select a deepest such violation. Its children have maximum at most P. In a parallel node this already suffices. In a rigid node choose one actual maximum price per child. The terminal count on that weighted skeleton is at most k. [InteriorAlphabet §3](InteriorAlphabet.md#3-no-scale-loss) gives at most L steps on every physical route after projection to the skeleton. Hence the maximum at the violating node is at most \(LP\).

In a series node at most \(k-1\) children have variable prices by independence. In a run of constant children one can pay the first and last at cost P each. Any remaining middle portion is itself a network of constant through price, with no vertex in J and no internal degree loss except to S. Indeed its two ends are now internal to the original occurrence. All extra contacts at its internal sites are charged exactly as in F. No two bivalent internal sites there have a two- or six-step path, since this would force a price four or eight in the first packing or a true cycle. A pair of distinct S incidences at one site is already excluded by the price-two packing. The constant clean-strands rule gives length at most three for the whole middle. This argument does not bound a constant link touching a marked pole by three. The resulting total \((k-1)P+k(2P+3)\) is below Q.

In all cases the maximum is at most Q. Every cycle in its completion has length at most \(2Q\), by two approaches from the poles or by cutting off the closing edge. Any simple path in that completion therefore has length at most \(4Q^2\), by the elementary covering argument of RigidPrices §5. All relevant shifted-power tests on the occurrence are within the two packing caps. Block precisely the poles in J. A forbidden shift of two units between internal bivalents avoiding J is excluded by the first packing. A shift of one starting at a J pole and then using only internal sites is excluded by the second. Thus PolynomialMarked applies at zero exceptional interiors and at most k prices. It gives maximum at most P, impossible. This proves the claim.

The use of Q before applying the marked result is essential. We have not assumed that any particular high-priced graph is covered by packing only the first few powers.

## 4. The marked part of the decomposition

If the root has no internal mark the claim finishes. Otherwise keep those nodes containing an internal mark, and let t be the number of retained immediate children of such a node. Every mark other than the two root poles is introduced once at an internal skeleton site. It then occurs only as a pole, if at all, in lower nodes. Write b for the number introduced at this node.

At most E nodes introduce any marks and each retained leaf does. At most \(E-1\) nodes have at least two retained children, with the sum of their t values at most \(2E-2\). Therefore at most \(2E\) nodes are not unary nodes with \(t=1,b=0\). There are at most \(4E+1\) maximal strings of the latter unary nodes by the sum of the outgoing counts at the other nodes.

On a fixed maximum traversal pay at each visited node just the used links that are **not** retained children. Their true price contribution is at most \(Q(1+t+b)\). In a rigid node use L and the upper bound P on every such link. In parallel use P. In series pay at most \(k-1\) variable links, then break the constant runs at each retained link and at the b marked joins. Their number is at most \(k+t+b\); pay the two ends of each at P and the unmarked middle at three as in §3. Thus the total at the nonunary or introducing nodes is at most \(10EQ\).

In a visited unary string the route follows the one retained child until it ends the string or bypasses that child. At every parallel or rigid node of the string there exists a route avoiding that child of price at most Q. In parallel use a different child. In a rigid skeleton deletion of the parent marker and that child edge cannot disconnect it; all available links now cost at most P and the path has at most L steps.

At such a node let a be the cost of the fixed maximum route **outside** the occurrence. Inserting the bypass yields a true price at the original two poles. Thus
\[
                    a\in\bigcup_{\lambda\in\mathcal L(F)}
                                      [\lambda-Q,\lambda].
\]
Along the visited part of the string the a values increase weakly. Between two successive nodes with bypasses they increase by at most \(4Q\), since consecutive series nodes are excluded and the charge per unary node is at most \(2Q\). Thus the continuous interval from the first to last a at bypass nodes lies in the union of the k enlarged intervals \([\lambda-Q,\lambda+4Q]\). Its length is at most \(5kQ\). There is at most one leading and one trailing series step, and the last bypass node's own charge must also be counted. Including these costs one string contributes at most \(12kQ\). If no bypass node is visited there is at most one series node in the visited portion, and the same bound holds.

Summing the disjoint payments proves the first inequality of (1). In the second one may use \(Q\le10^{523}(k+2)^{434}\), \(A\le10^{1048}(k+2)^{868}\), so the exponent needed is \(434+1+2\cdot868=2171\). All paths in the price comparison use one old traversal and at most one substitute. We never require the different bypasses on an ancestor line to coexist.
