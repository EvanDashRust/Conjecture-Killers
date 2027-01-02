# Combining many returns on disjoint cycles without losing a power

2 January 2027 UTC. A graph lemma with no price or order guard. We use the separated-bin operation from [the two-order proof](../../astra63/almost_linear_rungs.md#4-one-promotion-stage). In the present setting there are no distinguished rail orders. Robustness of **the sites carrying the marks** supplies links whenever too much of the family would be lost. The links can move after every operation.

## 1. Statement

Let G be a finite simple graph. Take a vertex-disjoint family of simple cycles carrying \(N>0\) marked nonempty consecutive arcs in total. Marked arcs on one cycle are edge-disjoint and may share consecutive ends, but an arc is never the entire cycle. Designate a different site of each arc as its representative, possibly an endpoint. Require
\[
   \text{every two disjoint representative sets of size t can be
     joined by at least } t/B \text{ vertex-disjoint paths in G}           \tag{1}
\]
at some \(B\ge1\). Ends are included in disjointness and paths are not paired in advance.

If every cycle has at least \(10^{20}B\) marks, then **one simple cycle** contains at least \(N/16\) whole original marked arcs. One may reverse an arc. In particular if each arc has weight at least r at fixed nonnegative edge weights and the maximum cycle weight is p,
\[
                                Nr\le 16p.                       \tag{2}
\]

The representatives can also be grouped on disjoint connected subgraphs meeting different terminals of a set A. Suppose each such group has size through s, and A has retention with coefficient \(C\ge1\), meaning deletion of \(d\le |A|/(10C)\) sites leaves one component containing at least \(|A|-Cd\) of A. Then \(B=10(C+1)s\) suffices. Indeed a deletion as above prevents at most \(s(C+1)d\) representatives from reaching that component, by counting the groups touched or missing their assigned terminal. For a larger deletion use \(t\le s|A|\). Now apply Menger. This permission concerns the original physical connectivity. A connecting subgraph need not remain intact after changing the cycles because (1) is always used in G.

## 2. One operation

At stage j, starting at zero, write
\[
           H=10^{20}B(3/2)^j,\qquad
                    e=1/(200(j+1)^2).
\]
All current cycles have at least H surviving marks. Call a cycle small if it has below \(3H/2\) marks. At any check, if a cycle has at least \(N/16\) marks, finish. Divide the whole vertices of each cycle in cyclic order into bins containing at most \(w=\lfloor eH\rfloor\) representatives, grouping consecutive representatives in batches of w and allowing a final shorter batch. All other vertices are assigned contiguously, so a bin can include very long unmarked stretches. There are at most \(3N/(eH)\) bins. Within a bin the subarc between any two of its sites can touch in edges at most \(w+2\) marked arcs. Indeed other than at most two arcs crossing the ends, the arcs so touched have their representatives in the bin.

Use as potential links any family of vertex-disjoint paths between different current cycles, each internally missing the entire family and incident with at least one small cycle. If there are more than
\[
                          10^5 N/(e^2 H)                         \tag{3}
\]
links, their multigraph on bins has a cycle on distinct bins, allowing two parallel links, such that any two chosen bins on the same current cycle have at least \(2H\) intervening representatives **in either direction**.

Indeed at most \(20/e\) other bins on that cycle are too close to any one bin, counting both directions and the short last batch. Select bins independently with probability \(e/50\), retaining each selected bin with no selected conflict. Its retention probability is at least \(e/100\) by the union bound after conditioning on its selection. Retentions on different cycles are independent. The remaining multigraph has expected edge count greater than \(10N/H\), whereas its expected vertex count is at most \(3N/(50H)\). An outcome with more edges than vertices supplies the required cycle. In particular a small cycle is visited in just one bin.

In each chosen bin cut out the arc between its two contact sites **within** the bin and keep the ends. They are different by disjointness of the links. Install the chosen links. The degree-two union consists of vertex-disjoint simple cycles, as the inserted interiors avoid all old cycles and one another. A parallel pair of links in the bin graph uses four different physical ends. At every visit to an old cycle the retained pieces are nonempty. If the cycle was visited once, its one surviving piece carries at least \(H-w-2\) intact arcs. Between cuts on a multiply visited cycle there are at least \(2H-2\) intact arcs by the spacing and the two possible endpoint losses. Keep only marked arcs wholly surviving on such pieces. In particular any arc containing a new contact as an internal site has been charged. Each newly assembled cycle contains at least two retained pieces since each link joins different old cycles. Hence it has more than \(3H/2\) surviving marks. We have not assumed that all marks on the bin cycle lie on one resulting cycle.

The number of chosen bins is at most twice the number of participating small cycles. Indeed each chosen link has a small end, and each small cycle supplies at most two such ends. There are at most \(N/H\) small cycles at the start of this stage and no new small ones arise. Repeat until either finished or (3) fails for every available family. The loss through actual cuts in this stage is at most \(2(w+2)N/H\le 3eN\). Each step eliminates at least one small cycle.

## 3. The loss from the residual small cycles

Work while the retained mass is at least \(3N/4\) before the stage, and with no cycle through \(N/16\) whole marks yet. After the operations above there is still more than \(N/2\) mass. Put S equal to the current number of marks on small cycles. If S is positive, choose whole small cycles reaching \(S/4\) for the first time. Their mass is at most \(S/4+N/16\), so the complement has at least \(S/4\) marks too. Choose \(\lceil S/4\rceil\) representatives on each side.

By (1) at least \(S/(4B)\) disjoint paths go between the two sides. Along each take a segment between consecutive visits to the current cycles at a crossing from the chosen side to the other. The endpoints may be unrelated to the original representatives. These are available links with no new intersections. Thus
\[
                             S\le 4\cdot10^5 B N/(e^2 H).        \tag{4}
\]
Discard these small cycles and continue. All remaining marks are still represented by their old sites, so (1) applies to any subset used later.

The sum of the cutting and discard losses over all stages is less than \(N/4\). Indeed \(\sum 3e<3/100\), and \(\sum_{j\ge0}(j+1)^4(2/3)^j\le24/(1-2/3)^5\) by the binomial series. Thus every stage can start until a success. Eventually the required minimum mark count would exceed N, impossible. This proves §1.

## 4. Scope

In the [weighted circumference setting](width_cycle.md#2-a-genuine-simple-skeleton), each mark can be a whole heavy rung on a current cycle. Choose its representative at one tip. If at most s marks came from one of the original disjoint paths between robust terminals, use the group version of §1. No simultaneous lift of those connecting paths with a new cycle is required. A maximizing physical passage for each link of the final **single** cycle gives the weighted price lower bound.

A family of open paths does not suffice for the input. Nor can one use arbitrary disjoint two-rung cycles for the starting size: if each cycle holds very few marks, the cut and discard costs can erase the whole family. [Controls](cycle_promotion_check.py) and [receipt](cycle_promotion_check.txt) check the operations and budget.
