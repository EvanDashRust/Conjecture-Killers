# Separated deleted sites in the moving metric estimate

2 January 2027 UTC. This strengthens [the connected-support charge](radial_moving_hubs.md). At each test, the extra deleted sites can lie arbitrarily far from the two measuring sites. The dependence on the number of **pieces** carrying the deletion and on the deletion size is polynomial. We first show that a long detour about a compact original part cannot use a remote puncture. Only the final accounting needs the metric repair theorem.

## 1. Statement

Use the setup of [the moving charge §1](radial_moving_hubs.md#1-the-count), in particular the protected interval at distance r, the [joint metric cost](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component) at exponent \(\beta\) and \(q=1/(1-\beta)\). For each of j tests take at most k nonempty connected subgraphs
\[
                             A_{i1},\ldots,A_{ik_i}
\]
of intrinsic diameter at most t. They are pairwise disjoint, both within and across tests. Write \(A_i\) for the union of their sites. Let \(Y_i\subseteq A_i\) have at most k sites. Use any positive integer k. Suppose two sites of \(A_{i1}-Y_i\) are still connected in \(X-Y_i\) at distance at least d. Then for \(d\ge C k^3(r+t+1)\ln(2n)\),
\[
                  \boxed{\displaystyle
                      j\ll z\ln(2n)/d+k^{2(q-1)} n(\ln(2n)/d)^q .}        \tag{1}
\]
The coefficients depend only on the uniform input constants.

For instance, at each test one can take the two sites to be surviving neighbors of a deleted a and allow a second arbitrary site b to be deleted with it. Use the two-edge path through a as the first piece and b as a singleton. There is no restriction on the original distance from a to b.

## 2. The detour stays near the first piece

Work in one test, dropping i. Let P be a geodesic in \(X-Y\) between the two sites of the first piece. We prove
\[
                 d_X(x,A_1)\le C'k(r+t+1)
                                  \qquad(x\in P).                \tag{2}
\]
Here and below \(A_1\) in this section is the **first piece** of this test. Use the slopes \(\mu,\epsilon\) of [the one-scale premise](radial_jump_gap.md#1-statement), with \(r\ge20/\mu\).

Call a P time near when the site has X distance at most \(3r\) from the union of the pieces. Assign it a closest piece as label and choose one shortest approach to that piece. Both ends have label 1. Give consecutive near times one transition, of length l equal to their gap on P, including consecutive sites. Thus the list of labels traces a closed walk on at most k names. No physical inference will be made on this list alone.

Decompose its **edge occurrences** into simple cycles on labels, including loops and two-step cycles on parallel edges. For one such cycle with b transitions we claim
\[
                           \sum l\le C_0 b(r+t+1).                \tag{3}
\]
Use each indicated P gap once in the orientation required. Join the two near times assigned to each of the b labels by their shortest approaches and an intrinsic path inside that piece. Each join costs at most \(6r+t\). Keep the entire join even if there is a repeated vertex. We have a closed physical walk. In particular every join site is near the pieces, so **every open gap misses all the joins**. The open gaps are disjoint on the original P. Equality between a gap endpoint and another gap endpoint or a join site is allowed.

Now split the physical walk into simple cycles of edge occurrences, allowing a pair of opposite traversals as a two-step backtrack. Every gap of length \(l\ge30r\) occurs wholly on a single simple cycle. Its open sites have degree two in the graph of edge occurrences, the gap has distinct ends, and it is too long for a backtrack. This gives an actual simple cycle of X. Only these actual cycles will be varied.

On any one such cycle tile all its long gaps with r-windows at least \(10r\) from their respective ends, losing at most \(23r\) steps per gap. Each window is an X geodesic, since a shorter path could not reach Y. Use the protected intervals. Every interior replacement site has paths of length less than r to both window endpoints avoiding Y, since those endpoints are farther than \(3r\) from Y. Hence all these windows are independent on P by geodesicity in the deletion, even when the traversal reverses some of the gaps. In particular no variable open part can hit a retained P site outside its own window.

The replacements also miss every join. The portions in the pieces are out of reach. On a shortest approach of length at most \(3r\), a point within X distance \(2r\) of the pieces is equally excluded. Any other point on the approach lies fewer than r steps from its initial near time, by an initial portion avoiding Y. Indeed the suffix from this point to the landing piece costs more than \(2r\). A replacement touching such a point could reach that near time at distance less than \(2r\) in \(X-Y\), despite separation of at least \(10r\) along P. This is impossible. Thus on the tested simple cycle all substitutions used on it coexist.

Every window contributes upper price minus twice lower price at least \(\mu r/2\), including the rounding loss. Their total contribution on this cycle is strictly below its fixed cost, since otherwise the interval on the simple cycle contains a power of two. Sum these **individual inequalities** over the tested cycles. Each long gap lost at most \(23r\) uncovered steps. Short gaps cost below \(30r\) each, and all join edges together cost at most \(b(6r+t)\), counting copies. Consequently
\[
         (\mu/2)\Big(\sum l-53br\Big)\le 53br+b(6r+t) .
\]
This proves (3), without ever adding adjustments on different cycles to produce one length.

The intersection graph on the cycles of label transitions, adjacent at a shared label, is connected. Indeed the original list was a single walk. To reach any P site take a shortest chain starting on a transition cycle containing label 1 and ending at the one carrying the desired gap. Nonconsecutive members have no shared label. Each cycle used b distinct labels, so the b values sum to at most \(2k\). Each physical **walk** used to prove (3) reaches every label piece on its cycle. At a common piece one can connect the walks by an intrinsic path of cost at most t. These walks suffice for an X-distance upper bound. Their total length including all the connections proves (2). In particular the argument did not need disjoint neighborhoods of the deleted sites.

## 3. Arrows between individual pieces

Set \(A=C'k(r+t+1)\), increasing it to at least t. Use
\[
      f=40k^2,\qquad g=\lceil20\log_2(2n)\rceil,\qquad
                        b=\lfloor d/(100f g)\rfloor .
\]
Take the coefficient in §1 large enough that \(A\le b/100\). On each geodesic take f sites at least \(d/5\) steps from the two ends and at pairwise separations at least \(d/(3f)\). A chosen site x of i is close if in \(X-Y_i\) it reaches some \(A_j\), \(j\ne i\), at cost at most b.

At each close site make one directed edge from a piece of i to a piece of some other j, with the following two properties.

1. A real path of length at most \(A+b\) joins the two pieces and misses all pieces internally.
2. The site x reaches the indicated target piece in \(X-Y_i\) at cost at most b.

As in [the single-piece proof](radial_moving_hubs.md#3-removing-interference-between-owners), first take a shortest X approach from x to the union \(A_i\), at cost at most A by (2). If it hits another test, take its **last** such hit on the way into \(A_i\). Up to that hit from x no \(Y_i\) was met. Otherwise join the approach to a shortest route to a different test in \(X-Y_i\) and trim between the last site of \(A_i\) and first different test, erasing loops. This chooses actual pieces in both properties, not just test indices.

Two sites from the same test i cannot target the same piece. Indeed the two approaches of item 2 and an intrinsic connection in it give a walk off \(Y_i\) of cost at most \(2b+t<d/(3f)\). Now color the **tests** red or blue at fair independent odds. At each red test retain just one uniformly chosen source piece. Use only edges from retained red pieces to any blue piece. This gives a simple graph of girth greater than g. Otherwise at one red source piece on a short cycle use item 2 for its two different chosen sites. Join their targets by following the rest of the cycle by item 1 with intervening connections inside the visited pieces. No other piece of the same red test occurs, so the walk avoids \(Y_i\). It costs at most \(2b+g(A+b+t)<d/(3f)\), a contradiction. Avoidance of the **other** pieces of this test is why the selection used one source piece per red test.

The graph has at most kj vertices, and also at most n by disjointness. By breadth-first growth at girth greater than g it has fewer than \(2kj\) edges. Each of the original arrows was retained with probability at least \(1/(4k)\), so at most \(8k^2 j\) chosen sites were close.

## 4. One repair

Use every nonclose site as a center with \(R=\lfloor b/4\rfloor\). Its closed ball in its own deletion misses all other tests' pieces and lies in the graph with \(B=\bigcup_i Y_i\) deleted. These balls are disjoint, even across tests. Indeed a meeting would let a center reach a piece of the other test at cost at most \(2R+A\) in its own deletion. Use the two ball paths and the other center's X route to the first hit of its own test. This last route misses the first test since otherwise the second center would be close.

From each center use R steps on its geodesic. The segment survives in \(X-B\), with distance exactly R. The X distance of its endpoints is at most \(2A+t\) by (2) and the intrinsic diameter of the **first** piece. Apply [the shared cost (3)](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component) to these disjoint balls, with \(|B|\le kj\). There are \(\Theta(k^2j)\) centers. Thus
\[
                            k^2 jR\ll z+n^{1-\beta}(k^2j)^\beta .
\]
Since \(R\asymp d/(k^2\ln(2n))\), the two terms give (1).

## 5. A two-site test on a 2-connected part

Suppose a 2-connected physical subgraph H contains sites a,b such that distinct components of \(H-\{a,b\}\) must be reconnected. Each has a neighbor of each deleted site. It suffices for connectivity to use paths in \(X-\{a,b\}\) joining the neighbors of a in different components. If such a path has to be long, this is exactly the test of §1, independent of the size of H or of the original distance between a and b.

For the [logical application](radial_affordable_ears.md#5-actual-returns-on-the-exposed-skeleton), use the same test between logical neighbors of a in two different components of \(H-\{a,b\}\) inside T. Suppose the distance in \(T-\{a,b\}\) exceeds \(\Lambda\). Use the two actual **first neighbors** on the lifts of the two links at a. As in that application these are still connected after deletion in X, since T is 3-connected and all required honest bypasses exist. A short connection there would restore a walk between the surviving logical neighbors by appending the remainders of the two links, each at its minimum of at most R in the slot notation. Thus the new distance exceeds \(\Lambda-2R\). There is no subtraction for the size of H. Pairwise disjoint H give disjoint two-edge supports and singleton second deletions. Consequently (1) applies as soon as \(\Lambda\ge C(r+R+1)\ln(2n)\) with a sufficiently large coefficient. An assertion about arbitrary surviving H sites a long distance apart, without the separate neighbor test, would not suffice for this conclusion.

## Finite controls

[The signed and geometric checks](radial_signed_geometry_check.py) and their [receipt](radial_signed_geometry_check.txt) cover label-cycle chains, repeated physical walk vertices, the allocation of private gaps to individual simple cycles, common signed baselines and chord colors. The generated fixtures check those operations without assuming that the sample graphs are dyadic-free.
