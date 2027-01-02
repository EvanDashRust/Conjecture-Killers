# Charging changes to the last large protected segment

2 January 2027 UTC. We describe a price budget on the tree of [separated active intervals](restart_spacing.md). In particular an earlier ear can be longer than the amount that can be spent in a later test. The fix is to stop tracing toward the root at an earlier geodesic on which **all intervening additions** have small total length. A test there uses that single earlier geodesic, including its real end portions. No arbitrary signature of an unused exterior is charged to the short price list.

## 1. Geodesic bands

Fix \(1/2<\theta<1\) and powers
\[
           1-\theta<\gamma<2(1-\theta),\qquad
                \gamma+\theta-1<\beta<1-\theta .
\]
Set \(S=\lfloor r^\gamma\rfloor,\ t=\lfloor r^\beta\rfloor\) for large integer r. Fix a depth h independently of r. Use [the displacement schedule](restart_spacing.md#1-a-tree-of-choices) and work in one initial geodesic P of length \((200(h+1)+1)r\), with central r steps. In this note a permitted root price is that of a simple path with P's ends, using at most \(100(h+1)r\) edges outside P, changing P only within the \(20(h+1)r\)-neighborhood of the central steps. It must keep the two exterior portions unchanged and use no site of an indicated longer geodesic off P. For a section of such a longer geodesic the unchanged buffers imply the exterior restriction for all constructions below. Suppose this set has at most \(k=\lfloor r^\theta\rfloor\) different differences.

A band G means either P itself, at scale \(H=r\), or the subpath of one long ear, at its own scale H, of coordinates from \(\lceil 7H/5\rceil\) to \(\lfloor 29H/20\rfloor\). In the latter case G is geodesic in X by [the displacement test](restart_spacing.md#2-initial-displacements-on-a-long-ear), since its length is at most \(H/20\).

Call the central third of a noninitial G eligible and use the central r steps for the initial P. From any eligible site on a noninitial G, the ball of radius \(H/1000\) meets the **base at that step** only on G. Indeed it avoids the entire preceding base and pays all coordinate differences at returns to this ear. The ball also misses both ends of G by the two margins. At P it meets only P among the initial base sites, far from the two original ends.

Choose a small fixed \(\epsilon>0\) with
\[
                     \omega=\gamma+\theta-1+ (h+3)\epsilon<\min(\beta,\gamma-\beta) .
\]
Eventually each band at depth j will have the following properties. The initial band is at depth zero. There is no band at a short step.

1. Among simple paths between the ends of G using at most \(4H\) edges and staying in the \(H/1000\)-neighborhood of G, the number of price differences is at most \(r^{\theta-1+j\epsilon}H\). At the initial P use the permitted root list instead of this size test. All prices of the noninitial band test are eligible for simultaneous extension with its ear flanks. In fact for the statement as used we impose the additional restriction that the paths meet the base at step j only on G. This ensures that a price can be substituted without revisiting either flank. We include G itself.
2. At each scale m a power of two in \([S,H/10^4]\), cut the eligible positions into successive blocks of m sites, allowing one final short block. For a block J test simple paths obtained by changing G only within distance m in X of J, with at most m newly used edges. Keep the exterior G portions fixed, and require these paths to avoid the old base off G. At P use the same changes. Write \(V_J\) for their increments from G. A regular position lies in a block satisfying
\[
                     |V_J-V_J|\le 1+r^{\theta-1+(j+1/2)\epsilon}m        \tag{1}
\]
at every indicated scale. We use only regular starts at the root and require a regular site in the interval I of each long step.

### Regular positions

Given property 1, only \(o(H)\) eligible sites are irregular. Color the successive blocks at m by their index modulo six. In each color the neighborhoods are disjoint by geodesicity and the changed G portions are in disjoint intervals. All choices in a color add to the original price with total added cost at most \(H+2m+2\), since the eligible range has at most \(H+1\) sites. At the root they meet the global test. Otherwise they meet property 1 including the avoidance of the old base. The sum of the individual difference sets is contained in the differences of that test. Thus by integer addition the failed blocks cover \(O(Hr^{-\epsilon/2})\) positions per scale. There are \(O(\ln r)\) scales. On a long step \(H/t\to\infty\), so one can choose \(t-1\) consecutive sites I in the eligible range with one of them regular. We only need **one**, since all the others are within t steps. On a root we retain all but \(o(r)\) starting positions after this test.

## 2. Which earlier band pays

We give the accounting rule before the induction. On a chain of ears \(E_1,\ldots,E_j\) let \(l_i\) be their lengths. Assume each was adjoined starting in the designated interval of its predecessor or at a regular position on P. Include all the earlier bands with their two established properties, even if there have been many intervening short choices.

There are two kinds of requests.

* To install a new band on a long \(E_j\) of length \(l_j\), start with allowance \(U=S+l_j\). Examine earlier indices from \(j-1\) down to zero. The new price alternatives to be tested are precisely those of property 1 on the new G.
* To count short configurations near I at a current positive depth j, start with \(U=S\). Examine indices from j down to zero. The new configurations involve only edges of the current base and local additions near I specified in §4.

Stop at the first band i encountered with \(H_i\ge10^7 U\). Here \(H_0=r\). If a positive index is skipped add \(l_i\) to U and continue. If even the initial band fails this test, use P and the whole permitted root list. For a short index \(l_i<S\). For a skipped long index \(l_i\le 2H_i/c_h\le(2\cdot10^7/c_h)U\) by the displacement schedule. Thus with h fixed,
\[
                       U_{\rm final}\le C(h)U_{\rm initial}.       \tag{2}
\]
In the fallback using all of P we also have \(r<10^7 U_{\rm final}\).

At a stop i, work with the **local base** consisting of \(G_i\) and every subsequent ear on the chain through the new or current one being tested. Denote \(U_{\rm final}\) just by U. These subsequent ears really are successive additions to \(G_i\) alone. Indeed they start with a site within t of a regular site on \(G_i\), using a regular site itself at the initial P, and have summed length at most U. Every new ear lies within \(2U\) of that regular site. Any end returning to the earlier base at i therefore lies in \(G_i\) by its clearance. For a count at \(i=j\) there are no intervening ears and all I sites are within t of the regular site. In a fallback at the initial P use all subsequent ears. In every case the local base is an actual path with ears, so the [one-marker argument](cheap_tree_count.md#1-a-fixed-amount-of-paid-material) applies, with its own terminals.

Any terminal price test on that local base using only its edges and at most U additional edges within \(5U\) of the regular site fits (1) at the first power of two \(m\ge 8U\). Indeed \(m<16U\le H_i/10^4\). All affected sites of \(G_i\) are within \(5U\) in its own coordinates by geodesicity. Outside that interval no change is possible.

In particular untouched flanks are traversed in their original direction. The site changes avoid the earlier base off \(G_i\), again by clearance. In a fallback all queries below meet the root cap directly. The total length of any h ears is at most \(4hr\); all sites of these ears are within that distance of the initial central steps. The additional material used below costs at most \(4r+o(r)\) and stays within that extra distance.

Thus for any **one** such test family, whose paths have the same local ends throughout, all its differences number at most
\[
             1+C'(h)r^{\theta-1+(i+1/2)\epsilon}U_{\rm initial} ,    \tag{3}
\]
using (1) and (2), or using the bound k and (2) in a fallback, with \(i=0\) there. The stop depends only on the chain and type of request, never on the individual alternatives in the test.

## 3. Installing a new band

Use the first request. The local base contains the last added ear \(E_j\). A path between the two local ends can be chosen through that whole ear. Substitute any one of the price paths of property 1 on its new band \(G_j\). This works since every site used off \(G_j\) in the alternative avoids the base through step j. The substitution uses at most \(4H_j\le U\) extra edges, within \(5U\) of the older regular site at a stop. Each resulting length equals the tested length on \(G_j\) plus one **fixed** exterior price. Hence the difference count in (3) applies unchanged to property 1 on \(G_j\).

Here \(i\le j-1\) and \(U_{\rm initial}=S+l_j\le 4H_j/c_h\). Hence the slack of \(\epsilon/2\) in (3) gives the count required in property 1 for large r, since \(r^{\theta-1}H_j\to\infty\). By §1 install a regular I. This is an inductive proof over the assignments, starting from the assumed root budget. If several children can be made, each one receives this argument independently.

## 4. The ordinary tests at a current interval

Use the second request. Take \(K=\lfloor r^\omega\rfloor\) with \(Kt=o(S)\) by \(\omega+\beta<\gamma\). Then (3) bounds differences by K. We verify that this covers every price comparison required for [the difference forest count](price_difference_seed.md#1-count-differences-on-each-window) at a positive-depth node. The actual B used in the four cases and first-neighbor separation is always the whole ancestral base. Only the **pricing** uses the selected local base.

* Each first-neighbor tree for sites of I has turn lengths at most \(1000(h+1)t\), with sites within \(O_h(t)\) of I. The full case-4 trees have diameter at most \(4t+2\) by [the low-component proof](cheap_branches.md#low-crossing-component-at-x). Each meets the local base only at its designated leaves on the latest ear or on \(G_i\) itself if \(i=j\). These leaves are on a single simple path between the local ends, through the latest ear when present. Every query using at most \(2K\) turns uses \(O_h(Kt)=o(S)\) extra edges.

* The case-2 edges and full case-4 power records use only endpoints on B within \(O(t)\) of I. For case 4 use its attachment to the requesting x and its ordinary radius \(2t\), even if **neither** power tip equals x. At a stop all these B sites are in the local base by clearance and \(t=o(S)\). Record interiors miss this base. The [short record proof](shared_cheap_full.md#1-a-bounded-expenditure-on-short-records) at K uses only \(O(K)\) extra paths of price at most \(2t\). This too costs \(o(S)\). Its decomposition into elementary paths uses at most h successive ears; the initial length of the local base is at most \((200(h+1)+1)r\), affecting the number of cut levels only by \(O_h(\ln(2r))\).

All these queries use edges of the same local base plus the stated extra material. At a stop those additions lie within \(5U\) of the regular site on \(G_i\) since each is within \(O_h(t)\) of I and \(t=o(S)\). At a fallback they fit the whole-root test. These checks give the following single price budget usable at **every** positive depth. Each separated first-neighbor selection accounts for \(O_b(K^{1/b})\) starts at any fixed \(b<1\) close enough to one, by [the difference forest lemma](price_difference_forest.md#1-statement). At a node the direct edges cost \(O_h(K\ln^2(2r))\) starts and the full case-4 components cost \(O_{b,h}((K\ln^2(2r))^{1/b})\) starts, exactly as in [the full-owner proof](shared_cheap_forest.md#5-the-low-components-occupying-all-ordinary-stars). The latter uses all assigned starts grouped by their actual off-B component. The possible orders at least N after one fold count at most four per node before applying the forest lemma. The price proof makes no assumption that the current ear is short or that successive large ears are nested by length.
