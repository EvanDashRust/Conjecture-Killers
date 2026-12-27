# Whole-turn prices at any cubic three-edge shore

**Theorem.** Let K be a finite simple graph with three bivalent ports and all other sites cubic. Assume adding a new vertex adjacent to the three ports gives a 3-connected graph. Suppose K has no cycle of length 4, 8 or 16. For any prescribed port pair s,t let d and B be the minimum and maximum lengths of simple s,t paths, allowing the third port w internally. Write \(q=B-2d\).

* One has \(q=0\) or \(q\ge2\), and \(d\le5q+9\).
* Zero occurs just in a triangle and at the distance-three turn of the seven-site graph of mask 439472. These respective menus are \([1,2]\) and \([3,6]\).
* For every other turn, counting a unit seam, one has
  \[
             B+1\ge 2(d+1)+1,\qquad B+1\ge(41/20)(d+1).
  \]

The argument uses the [classification through terminal maximum 19](extended_terminals.md#statements) and the [four-port chart lemma](chart_ports.md). It sharpens the [cubic three-pole comparison](cubic_three_margin.md) under the stated connectivity assumption. There is no comparison minimum or bound on the order of K. In a 3-edge-connected cubic host the hypotheses on degrees and cuts hold on any nonsingleton three-edge shore with distinct boundary incidences.

### A separate exact power at the real comparison

If K is dyadic-free and has order strictly below the [one-defect minimum](terminal_comparison.md#exact-reduction), each prescribed whole-turn menu contains a power of two, allowing two here. For nonadjacent ports add their edge. The remaining port is the sole bivalent, so a dyadic cycle is forced. It uses the new edge and gives the required old path. For adjacent ports take the edge itself as the old path. The triangle shows why the charge two cannot be excluded in general. There need be no single common power for different pieces. Even when choices are independent, a ring consisting only of distance-three seven-site turns can miss all dyadics, as in the [prism control](three_bank_width.md#finite-descent-and-limitations). The strict margin above, the exceptional turns and the whole-cycle argument in [the assembly proof](three_bank_loss.md) address a different part of this difficulty.

## Reducing the spare port to one marked edge

For a nonempty set S of sites in K put \(c(S)=3|S|-2|E(K[S])|\). This is its actual edge boundary in the augmented graph, so \(c(S)\ge3\). Conversely a three-pole with this bound has a 3-edge-connected cubic completion, hence a 3-vertex-connected one. Indeed after one deleted vertex two components would require six incidences. For a separating pair equality at six would be forced, with the two deleted sites nonadjacent and each component having boundary three. Adding to one component a deleted vertex sending it at least two edges would produce a cut of size at most two. Any set of cost three is connected. If nonsingleton it has minimum induced degree two, since deleting a leaf would give cost two. Its three bivalents have distinct exits. Its induced graph cannot have a bridge since the resulting two sides would have combined cost five. It is 2-connected, as a vertex separating a bridgeless subcubic graph would need four incidences. Thus an induced nonsingleton set of cost three again satisfies the hypotheses. For a singleton with three attachment slots use lengths and excess zero for every transit.

Induct on the order of K. At \(B\le19\) the only possible graphs are the four subcubic types of the cited classification. Their three pairs of distance and excess are

| Order | Distance and excess |
|---:|---|
| 3 | \((1,0),(1,0),(1,0)\) |
| 7 | \((2,2),(2,2),(2,2)\) |
| 7 | \((2,2),(2,2),(3,0)\) |
| 15 | \((3,8),(3,8),(5,4)\) |

All four have full integer ranges from distance through order minus one at each turn. This proves the statements there. Henceforth \(B\ge20\). We may assume \(d\ge3\) since otherwise all claims are immediate.

Let W be the largest set containing w, avoiding s,t and having edge boundary two **in K**. It exists since the singleton qualifies, and unions preserve the condition by submodularity and bridgelessness. Its cost is three. Its two attachments lead to different sites u,v outside W by 2-connectivity of K. Replace W and those two edges by a marked link f from u to v. Call the resulting graph D and add a virtual edge st temporarily, forming T. The marked link has physical minimum price \(a=d_W+2\) and maximum \(F=B_W+2\), using the turn between the two cut edges in W. Thus
\[
              F-2a+1=q_W-1\ge-1.
\]
The singleton convention includes W consisting of w alone.

The graph D is bridgeless. Every cut lifts without increase by putting W at one of the ends of f. Every cut of size two in D separates s and t. Indeed consider a side avoiding both. If neither end of f is there, this would be a set of cost two in K. Otherwise adjoin W to it, giving a larger choice for W. Thus T is a cubic 3-edge-connected multigraph. Parallel edges would leave a cut of at most two at their ends except on two vertices. On two vertices, one of the two nonvirtual edges is a genuine st, contradicting \(d\ge3\). Thus T is simple.

## Layers and charges

Order the two-edge cuts of D by inclusion of the s-side, including the cuts at the two roots. They are nested. In a crossing, the two nonempty differences have total boundary at most four, so each would have boundary two while containing neither root. Between consecutive cuts the layer has four incident edges, two entering and two leaving. Indeed a skipping edge would give a cut of at most two around that layer, which contains neither root. The layer is connected since its different components would each need boundary at least three. Each incoming pair and each outgoing pair of tips is distinct, since moving a repeated tip across the cut would give boundary one. The root ends themselves are singletons.

Expand f inside its layer if it is internal. Otherwise it is on a seam, the pair of links between successive layers or at an end. At every layer we use two numbers m and M. For the short comparison, m is an available sum of lengths for two passages connecting the entering tips to the exiting tips in one matching. For the long comparison, M is the larger of the two matching sums of unrestricted maximum lengths. The passages on the two tracks are chosen **separately**. When a tip coincides with its matched exit only the trivial transit is counted. Put
\[
                           E=M-2m-2 .
\]
The following local conclusions are proved below.

1. A bare rung consists of two sites joined by one ordinary edge, both sites used by both seams. It has \(m=0,M=2,E=0\). Every other layer has \(E\ge2\), \(m\le E+2\). At any nonbare layer each specified crossing has a route of price at most \(E+1\).
2. A layer without an internal mark and with \(E=2\) has \(m\le3\).
3. Two bare rungs cannot be consecutive across an unmarked seam, by square exclusion.

Let k count nonbare layers and r bare rungs. There are \(k+r+1\) seams. Write \(\epsilon=1\) if f is on a seam and zero otherwise. The two short tracks go through the whole chain, as do two independently chosen long tracks. A track uses each layer only once, and expands f at most once. Thus
\[
\begin{aligned}
 2d&\le\sum m_i+2(k+r+1)+\epsilon(a-1),\\
 2B&\ge\sum M_i+2(k+r+1)+\epsilon(F-1),\\
 \sum E_i+\epsilon(q_W-1)&\le 2q+2.                               \tag{1}
\end{aligned}
\]
The last line follows by subtraction.

## An internal mark

Now \(k\le q+1\), \(r\le k+1\) and \(k\ge1\) since the marked layer is nonbare. Hence \(q\ge0\) and
\[
                  2d\le(2q+2)+2k+4k+4\le8q+12 .
\]
For \(q\le1\) this gives \(d\le10\). Equality at 10 would require \(q=1\), two nonbare layers each with \(E=2,m=4\). At least one has no internal mark, impossible by the second local conclusion. So \(d\le9\), contrary to \(B\ge20\).

## A marked seam

Here \(\sum E_i\le 2q+3\), so \(q\ge-1\), \(k\le q+1\), \(r\le k+2\). Force the unmarked member of the marked seam and go toward each root. A rung can always be taken at cost zero and the nonbare crossings cost at most \(E_i+1\). Therefore
\[
             d\le k+r+1+\sum E_i+k\le 5q+9 .
\]
Again \(q\le0\) contradicts \(B\ge20\). Suppose \(q=1\).

Cut the marked seam. The two rooted sides A and Z are induced three-shores in K of cost three, allowing a singleton. Number the exposed tips by 0 on the unmarked member and 1 on f. Use \(d_{Ai},q_{Ai}\) for the root-to-tip distances and excesses, and similarly on Z. Set
\[
         D_0=d_{A0}+d_{Z0}+1,\qquad D_1=d_{A1}+d_{Z1}+a.
\]
Both are at least d. The two corresponding long paths, choosing each side and W independently, give
\[
\begin{aligned}
 2(D_0-d)+q_{A0}+q_{Z0}&\le2,\\
 2(D_1-d)+q_{A1}+q_{Z1}+q_W&\le3.                              \tag{2}
\end{aligned}
\]
All excesses on the left are nonnegative by induction.

On either side with at most one nonbare layer the two root-to-tip distances sum to at most 13. Indeed, on that side the short matching sums cost at most seven since \(\sum E_i\le5\). There are at most two bare rungs and at most three seams before the exposed tips. Hence one turn has distance at most six and maximum at most fifteen by (2). By the short classification the side has order at most 15, and order 15 is excluded by \(q_{A0}\le2\) or its reflection. Thus the side has order at most seven and both distances are at most three.

If both sides are of this kind we obtain \(d\le D_0\le7\), impossible. The only other possibility is two nonbare layers on one side A and none on Z. On Z the distances are equal, since this is a singleton or one bare terminal triangle. On A the two nonbare m values sum to at most eight. Their E values have sum at most five and each is at least two. One therefore has \(E=2\) and \(m\le3\), and the other has \(m\le5\). At most three rungs occur there. The same track count now yields
\[
                              d_{A0}+d_{A1}\le8+10=18.
\]
If either maximum is at most 19 the classification again gives order at most seven. Otherwise both distances are at least nine by (2), and hence both are nine. Then \(D_1\ge D_0+1\) as \(a\ge2\). The second row of (2) implies \(q_{A1}\le1\), impossible by induction and the two small equality types. This proves the claimed exclusion at q = 1.

Finally \(d+1\le5q+10\le20(q-1)\) for \(q\ge2\). This gives the whole-turn margin in the theorem.

## Checking the layer conclusions

We include the local details to separate the present reduction from any use of a two-defect or one-defect minimum. The matching calculation follows the approach in [the earlier cubic margin](cubic_three_margin.md#the-cells).

**Four different tips.** Take the two entering against the two exiting tips. In the skeletal layer a separator of size at most two other than a whole side would give a two-edge cut strictly between the consecutive cuts. Put the earlier and later regions on opposite sides, assign surviving components on their required sides and any neutral ones arbitrarily. Move each separator vertex to a majority of its incident neighbors. For two adjacent vertices assign both together by the remaining incidences. At most two edges cross in D. Each side contains a surviving tip of the current layer, a contradiction.

By [the chart lemma](chart_ports.md) there are two systems of three proper crossing paths of different types, with disjoint interiors and no tip internal. The two omitted types form a matching. The paths expand physically, including when a channel uses f. For each of the four crossing types take the length of a shortest proper physical crossing. Let \(m\le p\) be the two matching sums of these minima. Joining the three channels in each chart gives the path between the omitted tips, so that
\[
                         M\ge2m+p .
\]
The two long paths use at least the total of all minima plus one matching sum. Thus \(E\ge p-2\), \(m\le E+2\) and each minimum is at most \(E+1\).

If \(p\ge4\) this already gives \(E\ge2\). For \(p\le3\) each matching has a unit edge, and four edges would make a square. With three edges a two-edge route for the fourth type closes a pentagon. The matching of two edges therefore has both maxima at least four, so \(M\ge8,m=2\). With two edges they share a tip, say \(x\) joined to \(u,v\). The other tip y reaches u,v by two-edge routes through distinct sites h,j by square exclusion. These form a hexagon. At least one of h,j is cubic. The four tips are saturated within the layer, so there must be a further h,j path off this hexagon. Otherwise any remaining attachment at one of them would make it a cut vertex of K. The path from y through h, this extra path, j, v, x to u costs at least five, as does the other arc from x to v. Thus \(M\ge10,m=3\).

**The tight unmarked case.** Suppose \(E=2,m=4\). This forces \(p=4,M=12\). Every channel in both charts attains its stated proper minimum by equality in the matching comparison. Those four minima sum to eight. Any unit channel at an omitted type would close that chart to an octagon. Therefore any unit types must belong to the common matching. At most one can be a unit since the common matching costs four. If none is a unit, the four images of the two-edge routes give an octagon. Indeed each such route is unique by square exclusion. The two omitted routes cannot meet in their interiors either, since meeting there would require degree four.

It remains that the tips x,y on the left and u,v on the right have minima \(1,2,2,3\) in order \(xu,xv,yu,yv\). The length-two routes are \(xhv,yju\), with distinct h,j by the degree bound. The chart using \(yju\) must have its three-edge y,v path meet h or the four routes give an octagon. That path cannot reach h on its first edge since then \(yhv\) shortens it. Thus it is \(yrhv\). Likewise the other chart has \(yjsv\) for some s, where here the letter s denotes a local site. These two extra sites r,s are fresh and different. The respective other two-edge channel is avoided by its chart, tips cannot be internal, and a common extra site would have degree at least four. Now all sites except r,s are saturated, counting the four seams at the tips. There is no internal mark, so both r,s require one further incidence. Any remaining sites in the layer would be behind a cut of size at most two in K, with no original port there. The edge rs itself would give the square \(r,y,j,s,r\). This rules out the tight case.

**One common tip v.** Write x,y for the other two tips. In the skeleton v has one edge to the rest, with other end u. Removing v leaves a set with three exits in T. It is connected and 2-connected by the cost-three argument, with x,y,u distinct. The singleton alternative would give two common tips. Put \(m=d(x,y)\) and \(p=d(v,x)+d(v,y)\) within the expanded layer. Then \(p\ge m+2\) and \(p\ge4\), since all paths from v go through u by a private arm of length at least one. In the rest take paths from u to each of x,y through the other by fans. Expand and prepend the arm from v. These two paths give \(M\ge2m+p\). Thus \(E\ge2\), \(m\le E\), and each shortest crossing is at most \(E+1\).

**Two common tips.** The skeleton consists of one edge between those sites. Any further sites would be behind a two-edge cut in T. Thus \(m=0\), and if the link has physical maximum F then \(E=2F-2\). This is zero just for the bare edge. In the marked case its minimum a is at most \(2F-1\). Finally two bare rungs on either side of an unmarked seam give a physical square.

## Reproduction and scope

Use the earlier [maximum-19 search and its checks](extended_terminals.md#certificates). Run `python -B check_three_bank_margin.py` with assertions on for the [additional controls](check_three_bank_margin.txt). These verify the masks, the two tight chart overlaps before the final incidences are supplied, and the relaxed arithmetic at low charges. The induction and choice of layers are written arguments. There is no new graph-order census or Lean certification. In particular the positive margin does not locate an individual prescribed dyadic.
