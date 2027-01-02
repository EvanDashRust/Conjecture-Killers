# Four light branches improve the logical volume bound

2 January 2027 UTC. This is a bound in terms of logical path length, independent of maximum degree and imposing **no fixed maximum** on private slot prices. The new input is a simultaneous use of at most four light sides at one block, paying in a longest path rather than a cycle. This leads to an iteration with just one length threshold per scale. At strict order this is the **same asymptotic bound** as [the earlier side detour](../side_detour.md), which already improves [unrestricted logarithmic volume](../../astra63/unrestricted_log_volume.md). The changes here are an explicit extension to physical order through \(2N\) by bounded grouping, and a different four-side proof that only polynomially many light sides at a block can retain nearly the entire free path budget. The earlier side detour uses one rooted path and supplies explicit constants.

## 1. Statement

Use the assumptions of [logical volume §1](../../astra63/bounded_interior_growth.md#1-statement) except for the cap J. In detail G is a connected logical subgraph of a finite simple 3-connected R. The marks Z include every missing incidence of R in G. Each edge of G has a genuine private physical expansion with full interior stars. The entire physical realization is simple, dyadic-free and of order strictly below the numerical one-defect comparison N. Allow every slot maximum through B, and every simple logical path of G through L edges, with \(B,L\ge2\). Put \(s=\max(1,|Z|)\). Then with an absolute constant,
\[
          \boxed{\quad
              \ln(2+|V(G)|)
                 \ll \ln K + \sqrt{L\ln K},
                  \qquad K=2+s+L+\ln(2+B).\quad}               \tag{1}
\]
We use the finite [component, heavy-block and treedepth tests](../../astra63/bounded_interior_growth.md#2-a-component-count-and-a-block-count) and [Locke's covering theorem as in the path count](shared_mark_scores.md#2-a-recurrence-using-the-whole-graph-path-bound). In particular the estimates count physical crossings of individual slots at their true prices. No extra edge used below for connectivity will be lifted. One may replace the strict host by a host of order through \(2N\) with the allowances in §5.

## 2. Rooting after an arbitrary payment

Consider any \(S\supseteq Z\) with \(s'=|S|\ge3\), and a component H of \(G-S\) with chosen entrance x. Count bridges as blocks and root the block tree at x. For a block D its entrance v is the unique site towards x, using v=x if appropriate. Its open side W consists of the other vertices in D and the descendants at these vertices, a component of \(H-v\). A heavy D has at least three logical edges from W into S. Otherwise it is light.

We use the following bounds.
* There are \(O(s')\) components and at most \(O((s')^2 L\ln(2+LB))\) heavy blocks per component by the [block charge](../../astra63/bounded_interior_growth.md#2-a-component-count-and-a-block-count). For that charge, restoring one open side to the entrance and its actual S sites and identifying the latter forces a power passage through that side, allowing a duplicate to give two. The path costs at most \(O(LB)\). Private such passages at a fixed power have simple dyadic-free projection on S, since a common-multiplier cycle would lift simply. One applies this only at minimal heavy blocks after separating equal entrances. Each root branch has at most L blocks.
* At any given site at most \(O(s'+1)\) maximal light sides are attached, by adding that site to S in the component count. Every light side U with entrance v has **exactly two** neighbors in S, say y,z, with one edge apiece. Otherwise U has at most two exterior neighbors in R contrary to 3-connectivity, as at least three sites of S are outside U and all sites of U have full stars. Its block tree is a chain of at most L blocks, since two disjoint descendant sides would already need four edges to S.
* A block of H with circumference below r has at most \(s' C^r\) vertices for an absolute C. This is [the treedepth calculation](../../astra63/bounded_interior_growth.md#4-small-circumference-at-the-last-block), using the component bound also after deleting arbitrary further sites.

## 3. A small list of light sides retaining almost all the length budget

At a maximal light side U form the true logical subgraph \(G_U\) on \(U,v,y,z\), retaining the edges meeting U, omitting all edges between its three contacts. Let l be the greatest number of edges in a simple path there. This is a legitimate graph for restarting (1), marking just \(v,y,z\). Let L be large and call a side large in length if \(l>0.95L\).

First, some path through U between **two different contacts** has length at least \(2l/15\). To see this complete the three contacts to a clique, obtaining a simple 3-connected auxiliary graph. After any two losses there is a surviving connected part of the clique. Each remaining interior site can reach that part, by following a surviving route in R to its first contact. The auxiliary graph has at least four sites. Use Locke's cover on a longest path of \(G_U\), giving a simple cycle retaining at least \(4l/10\) of those path edges.

If the cycle contains at least two contacts, one of the at most three consecutive portions retains at least \(2l/15\) path edges. A direct artificial clique edge retains none, and no original edge between contacts was used. If just one contact lies on the cycle, join another to the cycle away from this contact, avoiding it, stopping on first hit and starting at the last contact along the approach. Follow the better of the two arcs to the first contact. If there is no contact, approach from two contacts disjointly to different first hits by 2-connectivity. Trim each approach to its own last contact before entry and take the better arc. These paths retain at least \(2l/10\) of the old path edges, avoid every artificial step and use no contact internally.

Also, from either y or z one can enter \(U\cup\{v\}\) on a path of length at least \((l-2)/2\) missing the other one. Indeed deleting y,z from the longest path removes at most its two leaf steps. Reach what remains by a first approach from the specified site and take the longer remaining portion.

Now fix a heavy block D. There are \(O((1+s')^3)\) maximal light sides large in length attached at sites of this block. Indeed it suffices to rule out four such sides with the same pair \(y,z\) and different entrances in D, by the per-site bound of §2. All four open sides are disjoint and off D. Choose two as middle sides, with entrances joined in D by a path missing the other two entrances. For example take a closest pair in D. Number the middle sides 3,4 and the others 1,2.

Use the two-contact path of side 3. If it has ends y,z, it serves as a long middle passage between y and z. Otherwise it joins one of y,z to the entrance of side 3. Follow the chosen D path to the entrance of side 4 and use side 4 to get to the remaining one of y,z. This last connection exists inside its open part with the two indicated ends, since the open part is connected and has genuine incidences at both ends. Reverse as needed. Extend from y through side 1 to a free end and from z through side 2 to another free end as above. The two extensions can use their own entrances, but the D path misses both of them. Thus the result is a **single simple path in G**, of length at least
\[
              (l_1-2)/2 + 2l_3/15 +(l_2-2)/2
                               >0.95(1+2/15)L-2>L
\]
for large L. This proves the bound. The estimate uses only the length cap of the graph at the start of this scale. It may revisit sites already in S in proving a contradiction to L. The actual diagnostic path does not repeat a vertex. We will not require these extensions of a saved path at the next step.

## 4. One threshold, then a smaller length cap

For fixed B and s use \(F(L)\) for the supremum of \(2+|G|\) on these hypotheses at logical path cap L, with at most \(s+3\) original marks. It is finite already by the component count and a depth-first tree of height at most \(L+1\), by the same deletion-round argument as the last bound of §2. All estimates may use \(K=5+s+L+\ln(2+B)\) with this padding. If \(\ln K\ge L\), the deletion rounds give \(\ln F(L)=O(\ln K)\) immediately.

Otherwise let \(r=\lceil\sqrt{L\ln K}\rceil+3\). Start with S the original marks padded to three and choose one largest H with any entrance x. Keep a simple path ending at x with all earlier sites in S. Initially it is a singleton. At the current H and x, partition its mass into the single site x, the maximal light sides at x, and groups for each heavy D consisting of its nonentrance sites and all maximal light sides attached to them. Shared vertices of heavy blocks are counted where they first occur towards x. The number of groups is polynomial in \(s'+L+\ln(2+B)\).

At a heavy D with circumference at least r use the paid step below for its entire group. At one of smaller circumference its own size is at most \(s' C^r\). Each nonentrance site can have \(O(1+s')\) maximal light sides. All the attached sides with \(l\le0.95L\) contribute at most
\[
                         O(s'(1+s') C^r)\,F(0.95L)
\]
sites to its group. The sides with l above that threshold number only \(O((1+s')^3)\) by §3. Count these separately, and the sides at x as well. Each is covered by at most L individual blocks by §2. An individual block below threshold has size at most \(s'C^r\). For each remaining one use the paid step on that block alone, with no hanging sides assigned. This is where we avoid paying a factor \(C^r\) on a continuing step.

**Paid step.** In the given block go from x to its entrance v, meeting the block only there. Take a cycle of length at least r. Include it with two disjoint first-hit approaches from v, trivial attachment when v itself is on the cycle. This uses \(O(L)\) sites. Every one of the selected block sites other than v can be reached by a path in the selected block material from v of length at least \(r/2\): enter the cycle from a different side, take the longer arc, and return along part of the other approach when needed. Add the x,v path and the selected material to S.

Every component of the remaining block has two contacts in the selected material, thus one different from v. The same holds with a single required nonentrance contact for each assigned light side at a deleted nonentrance vertex. Each assigned light side at a surviving block site stays connected to that site. The approach to v did not visit any assigned light side. All charged sites except the \(O(L)\) sites deleted in the block therefore belong to new components that one can enter at the end of a **simple extension** of the saved path gaining at least \(r/2\) edges. Use the first site of the corresponding component as its next entrance. The earlier sites of the extended path belong to the enlarged S, so this can continue. See also [the path construction](../../astra63/bounded_interior_growth.md#3-a-long-cycle-pays-at-a-single-entrance).

There are at most \(2L/r\) successive steps, hence \(s'\le s+3+O(L^2)\) throughout. By §2 the number of new components from each step is polynomial in K. In particular at each level the old order is at most a fixed polynomial in K times
\[
               C^r F(0.95L)+\max(1,\text{size of a continuing component}).
\]
Use only the largest such component in that formula. The initial count of components is \(O(s+3)\) too. Iterating and taking logarithms gives
\[
                 \ln F(L)\le\ln F(0.95L)
                      + O\big((1+L/r)\ln K+r\big).
\]

In these continuing scales \(\ln K<L\), so the error is \(O(\sqrt{L\ln K})\). The errors at successive caps \(0.95^iL\) sum geometrically. At bounded L, or when the logarithm dominates L, the deletion-round bound costs \(O(\ln K)\). This proves (1).

## 5. Allowances

The same proof works when the total physical order is at most \(2N\), with comparisons only strictly below N. In the component count for a current S, if \(s'\ge N/4\) the assertion is immediate. Otherwise group components with their restored open material, including slots to S, in boundedly many sublists of total open physical size below \(N/2\), leaving aside the at most eight with size at least \(N/4\). Greedy grouping up to the first sum reaching \(N/4\) suffices. Keep S in each sublist but no edges within it. The 2-degeneracy comparison on the logical graph of each such sublist is strict, since a minimum-degree-three subgraph would expand to a genuine one at physical order below N. Counting the first vertex of each component in a degeneracy order charges at most two to any site of S. This gives the same component estimate, also for larger S at later rounds.

In the minimal-heavy-block calculation the tested physical interiors, including slots from those open sides to the entrance and S, are disjoint. Only boundedly many have physical order at least \(N/4\) openly. Each remaining closed test has strict order, as does each projection on S if \(s'<N/4\). For \(s'\ge N/4\) count all block centers just by order. This proves all required costs. None of the other steps change a physical order guard. The small cases of bounded N are absorbed by increasing the absolute constant.

Consequently on a genuine logical node with bounded marks, \(B\le L^{O(1)}\) and growing order u, we get
\[
                         L\gg (\ln u)^2/\ln\ln u .
\]
This applies to the full skeleton with a genuine marker realization, or its unrooted version. The conclusion does not force a fixed polynomial lower bound in u.

[Finite controls](expander_light_check.py) and [receipt](expander_light_check.txt) enumerate small completed three-contact examples, check the four-side splice with different entrance choices, and test rounding. They do not verify the cited quantitative inputs.
