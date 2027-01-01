# Short disjoint paths by charging the two distance orders

1 January 2027 UTC. Here is a finite form of the linkages used in [the switching proof](short_routing.md#6-a-switch-at-each-fresh-step). At full vertex rank we remove a factor of inverse expansion from the cost of an individual switch. A path can end at any allowed terminal. The argument makes no prescription of the pairing.

## 1. The rank bound

Let G be an n-site graph of vertex expansion at least \(1/t\), \(t\ge1\), for sets of size at most half. Form a directed network on all but f of those ordinary sites, with q further exceptional sites. Both directions of every edge between surviving ordinary sites are retained. One may add arbitrary arcs, including arcs incident with the exceptional sites. There are also two external nodes s and z, with only outgoing and incoming arcs respectively and no direct arc. Every other site has unit capacity. Suppose there are k disjoint s,z paths, allowing just their common ends, \(k\ge1\). Then one can choose k of total internal vertex count at most
\[
 \boxed{\qquad q+4tf+2k+
                   2\sum_{j=1}^n\min(1,k(2t+1)/j).\qquad}        \tag{1}
\]
At \(f=0\) one may replace \(2t+1\) by \(t+1\). In particular for fixed k with \(f=0\) and \(q=O(t\log(2n))\) the whole family has cost \(O_k(t\log(2n))\). Source or sink **sites** in this assertion count against unit capacity in the ordinary way. The two external nodes just select the lists of admissible starts and ends.

### An integer distance certificate

Take k disjoint paths minimizing their total internal vertex count C. Split each site into an in-node and out-node with a cost-one arc of capacity one. The original arcs use out to in, with cost zero and capacity \(k+1\). Use the obvious convention at s,z. In the residual network there is no negative cycle. Augmenting around such a cycle and dropping flow cycles would give an integral solution of lower cost, which decomposes into k paths. Therefore there are integral potentials \(\pi\) with potential increase at most the cost on every residual arc, by shortest distances from a fresh source joined to every node at cost zero.

For site v put \(y_v=\max(0,\pi(v_{\rm out})-\pi(v_{\rm in})-1)\). This vanishes on unused sites. On a used site the potential increase is exactly \(1+y_v\), by the reverse residual inequality. Used original arcs have zero increase since both directions are residual. Thus with vertex durations \(l_v=1+y_v\) the shortest s,z distance h satisfies
\[
                     h=\pi(z)-\pi(s),\qquad kh=C+\sum_v y_v.
\]
Every path costs at least the potential difference and the chosen paths attain it. For the next argument one may take **any** nonnegative integral y and the corresponding duration distance h. We prove that \(kh-\sum y_v\) is bounded by (1).

### Forward and backward levels

For each site v let \(a_v\) be the minimum forward duration to its entrance before paying for v. Similarly let \(b_v\) be the backward entrance time in the reversed network from z, before paying for v. Infinite times are allowed. Thus \(a_v+l_v+b_v\ge h\). A site finishes forward at \(a_v+l_v\).

Use h levels \(i=0,\ldots,h-1\). Choose c to be the first forward time in \([0,h-1]\) with more than \(n/2\) ordinary sites finished, or h if there is none. At \(i<c\) use forward time i. For \(i\ge c\) use backward time \(h-1-i\). At every level at most \(n/2\) ordinary sites have finished in the direction used. Indeed otherwise the forward set at c and the backward set at time at most \(h-1-c\) meet, giving an s,z walk shorter than h.

At a forward level i take as active all sites with \(a_v\le i<a_v+l_v\), and analogously backward. There are at least k active sites. Along each of the given disjoint paths use the first site not yet finished in that direction. Such a site exists since finishing the last would reach the target before h, and its entrance is accessible from the preceding finished site or from the external source. When r ordinary sites have finished, there are also at least \(r/t-f\) active sites, by applying expansion to those r sites in G and using the two directed arcs.

At each level distribute k units equally over its active sites. Each site receives at most one. The **combined** number of levels at which a site receives anything is at most \(l_v\). In just one direction this is immediate. If both directions contribute, the forward levels start no earlier than \(a_v\) and the backward levels in the global ordering end no later than \(h-1-b_v\). Their total is at most \(h-a_v-b_v\le l_v\).

Consequently the payments at v beyond \(y_v=l_v-1\) are at most the amount at any one of its active levels, or zero when it was never active. Each exceptional site thus costs at most one, **once over both orders**. For the ordinary sites we can upper bound by summing their last payments in each of the two directions separately, with last measured in that direction's own time.

### Summing the last payments

In either order, payments cut off before a site finishes can be charged at the last time in that order. This contributes at most k in each direction. For all others sort the ordinary sites by finishing time, breaking ties arbitrarily. At a final payment at time i, let m ordinary sites finish at \(i+1\), and r have already finished by time i. The active set contains at least m sites, since \(l_v\ge1\). For any of the m sites at position j in the order, \(j\le r+m\). The active count a satisfies
\[
                  m\le a,\qquad r\le t(a+f),\qquad
                              j\le (t+1)a+tf .
\]
One can charge at most \(2tf\) early positions by one. More precisely, for \(r<2tf\) use \(j-2tf\le m\le a\), and for \(r\ge2tf\) use \(r\le2ta\), hence \(j-2tf\le(2t+1)a\). Using \(\lfloor 2tf\rfloor\) as the early count also works, since r is an integer in the first case. Thus after the early positions the sum is at most the sum in (1) by reindexing. With \(f=0\) simply use \(j\le(t+1)a\). This proves the estimate, including arbitrary ties and sources that are themselves sites of the expander.

## 2. Using the correct ordinary graph

In [short routing §6](short_routing.md#6-a-switch-at-each-fresh-step) keep the entire induced central expander I, including the tested simple circuit C, as the ordinary graph. Use all C sites as possible starts. Take the selected buffer tails as extra paths ending in three distinct sinks. Outside I these cost \(q=O(t\ln(2n))\) sites. The vertex test there gives rank three. Do not remove the C sites from the ordinary graph. After extracting the three disjoint paths **trim each at its last C visit**. This preserves distinct starts and distinct sinks and now the interiors miss C. Hence the whole system, including the tested short cycle, costs \(O(t\ln(2n))\) vertices.

With an arbitrary omitted set W of \(O(t\ln(2n))\) sites the first contact pair may instead cost \(O(t^2\ln(2n))\) by (1). That is paid once. When W consists of the open parts of one or two entire links, the remainder itself still has expansion \(\Omega(1/t)\), by the boundary estimate after [suppressing whole links](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor) and its connectivity. Indeed above \(Ct\) sites the four lost boundary contacts are absorbed, and below that size a nonempty boundary suffices. This gives the smaller cost for the first pair too.

The graph hypotheses refer to the ordinary subgraph actually used. In a deleted or directed graph missing arbitrary incidences among the ordinary sites the expansion count in §1 may fail.

## 3. A short distribution out of one buffer

In a graph of order n and expansion \(1/t\), take \(S\) with \(b\le |S|\le n/2\) and \(b/t\) sufficiently large. There is a probability distribution on simple paths starting in S, allowing zero length, with
\[
  \text{length}\le C t\ln(2n),\qquad
  \Pr(v\text{ is visited})\le Ct/b,\qquad
  \Pr(v\text{ is the last site})\le 2/n                              \tag{2}
\]
for every v. The first constant is absolute, as is the second. No common prescribed starting site is used here.

For any target set T of at least half the sites let \(k=\lfloor b/(8t)\rfloor\). The vertex rank between S and T, including terminals, is at least k. After fewer than k deletions a connected component has more than half the original sites, since otherwise a union of order between a quarter and half has too small a boundary. The union of all other components has at most tk sites by expansion, so the large component meets both sets. Apply vertex Menger with zero-length paths permitted. Formula (1) gives at least half of these k disjoint paths of length \(O(t\ln(2n))\), by averaging. Their uniform distribution has the first two properties and ends inside T.

Take equal mixtures of m such distributions, choosing each next T as the \(\lceil n/2\rceil\) sites of least cumulative endpoint mass so far. Before term j, the largest cumulative mass in its T is at most \(2(j-1)/n\), since at least half the sites have at least this largest-in-T mass. After its last increase any coordinate is therefore at most \(2(m-1)/n+1\). Divide by m and take a convergent subsequence on the finite list of paths to obtain (2).

Use (2) after any specified old exclusions have been paid in a large certificate of expansion \(\Omega(1/t)\), with S the surviving part of a buffer. An interior path from its held contact to a sampled start is taken in the original buffer. When excluding further sets by the second bound, count only the sampled path. The held buffer itself must be avoided separately by other connections.

[Network checks](check_short_rank.py) and [receipt](check_short_rank.txt) obtain independent minimum-cost solutions, recover integral residual potentials, reconstruct disjoint paths and compare the two distance orders for both optimal and arbitrary durations. They include directed attachments, deletions and infeasible source sets.
