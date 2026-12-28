# A return-core cut linear in the packing of exceptional passages

This note isolates the geometric bottleneck in applying [Pass 385](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-385.md) to [persistent linkage](persistent_linkage.md). The cut survives a bounded **packing** of exceptions, even when there is no bound on the lengths of those exceptions. A long exception costs one unit of packing. The proof extracts genuinely vertex-disjoint exceptional subpaths.

## Finite statement

Let F be a finite simple graph, A the union of q disjoint simple paths (singletons allowed), and T any set of sites. Let \(\mathcal E\) be any family of simple paths in F with maximum vertex-disjoint packing b, counting all sites including both ends. Suppose that each simple path containing at least \(t+1\) vertices of T has a member of \(\mathcal E\) as a subpath, where \(t\ge1\) is an integer. Then for \(C=2^{27}\) a set X of size at most
\[
     qt+(t+1)b+4Ct^2 q+16Ct^2(t+2)b                          \tag{1}
\]
suffices so that the return core on \(A-X\) in \(F-X\) misses T. Here the core includes the starts and every site of every simple path between different starts. No degree bound or order-minimum hypothesis is needed.

In particular, with no exceptions, the cost is \(O(qt^2)\). The quadratic dependence on t is necessary even at \(q=1\) in this purely topological problem. See [the ladder construction](ladder_cut_obstruction.md) for a sharp obstruction, even with a 3-connected completion and arbitrary fixed short-cycle exclusions.

## A weighted count on disjoint base paths

An ear is a simple path joining two different sites on the bases, with open interior off their union. Consider pairwise vertex-disjoint ears, each carrying a designated interior vertex. Suppose no simple path made from these ears and base intervals visits more than t designated vertices. We show that the number of ears is at most \(Cqt^2\). Only logical paths in the given graph are used.

Within one base path the bound \(4t^2\) follows from [Pass 400, Section 1](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-400.md). Briefly, order the ears by increasing left tip. A decreasing right-tip subsequence gives a nested ladder whose rungs can all be traversed in one alternating path. For an increasing right-tip subsequence group consecutive intervals meeting the earliest remaining right tip, and repeat. The hulls of every other group are disjoint. In each group use an odd number of rungs, keeping at least half, to traverse from the first left tip to the last retained right tip. Joining these traversals on the more numerous parity (by retained ear count) uses at least a quarter of the increasing subsequence. The rank-pair inequality gives the asserted bound.

For different bases let \(w_{uv}\) denote the number of ears between u and v, where each base is treated as a vertex only in this auxiliary counting graph. As in [the earlier lemma](bank_return_cut.md), a monotone subsequence of s ears in their two tip orders can be traversed as one simple ladder path. Thus \(w_{uv}\le t^2\). For \(s\ge8\), let \(J_s\) be the simple graph of pairs with \(w_{uv}\ge s^2\). For each such pair fix s ears in monotone order on the two rails. For either direction \(u\to v\), number the chosen tips \(1,\ldots,s\) in the original order on u and in the matching order on v, reversing v's coordinate convention for this comparison if necessary.

We claim that in **every** subgraph of \(J_s\) of minimum degree d,
\[
                           d\le 2^{23}t/s                      \tag{2}
\]
whenever it has an edge. If \(d<2^{20}\) use \(s\le t\). Otherwise take a stationary simple random walk in this subgraph, initially weighting vertices by degree and making \(3r\) steps with \(r=\lfloor d/4096\rfloor\). Here “simple random walk” means the ordinary uniformly chosen neighbor process, with repetitions allowed at this stage. Its reversal has the same law by detailed balance.

**The central step of a triple.** At u order incident bundles by the position of their \(\lfloor s/4\rfloor\)-th tip on u, and separately by their \(\lceil3s/4\rceil\)-th tip. Call \(u\to v\) eligible if its position in the first order has at least \(\lfloor\deg(u)/4\rfloor\) earlier entries and in the second order at least that many later entries. At least half the choices are eligible. There are no ties by disjointness.

In three successive steps \(x,u,v,y\), the central edge e is \(u\to v\). Preassign an arbitrary single connector ear to each possible outgoing step \(v\to y\). When \(y\ne u\), its tip on v has some rank j among e's ladder, meaning exactly j ladder tips precede it in matching order. If \(j\ge s/2\), choose an incoming step \(x\to u\) among the earlier entries in the first order at u. Its lower quartile tip is strictly before e's lower quartile tip. If \(j<s/2\), choose among the later entries in the second order and use its upper quartile tip. Either way the incoming tip rank i on u and j differ by at least \(s/4\). For probability calculations when \(y=u\), assign an arbitrary dummy rank, say zero. These walks will not be used in the path construction.

When e is eligible, call the triple successful if its actual predecessor x belongs to the specified class for that j. On a walk with all vertices different the incoming ear, the ladder at e and the outgoing ear are distinct. From rank i to rank j traverse the largest odd number at most \(|i-j|\) of the intervening rungs in monotone order, reversing the direction of index travel if \(i>j\). The odd count puts the end on v, and at least \(s/8\) rungs are used. In each rail the moves are monotone, joining disjoint subintervals, so the path is simple. An unsuccessful triple simply uses one ear per step and the intervening base segments.

**A simple walk with many successes exists.** Use the r disjoint triples of steps, sharing only the intermediate walk vertex at the ends of successive triples. Denote the eligibility and success indicators by G and H on each triple, with H zero when G is zero. Revealing forward through the first step of each triple, the next G is one with conditional probability at least \(1/2\). Thus
\[
             \Pr(\textstyle\sum G<r/4)
                 \le [2^{1/4}(3/4)]^r .
\]
Indeed the conditional mean of \(2^{-G}\) is at most \(3/4\). Revealing **backward** through the last and central steps of each triple, we already know G and j, and the previous x is a uniform neighbor of u. Conditional success probability is at least \(G/8\). Consequently the conditional mean of \(2^{-H}(16/15)^G\) is at most one. Iterating from the end gives
\[
       \Pr(\textstyle\sum H\le r/128,\ \sum G\ge r/4)
              \le [2^{1/128}(15/16)^{1/4}]^r .
\]
Both bracketed quantities are below \(127/128\) by integer powers. The probability of no repeated vertex in the walk is at least
\[
         (1-3r/d)^{3r}\ge(4093/4096)^{3r}>2(127/128)^r ,
\]
since \(r\ge256\), with the last inequality checked at 256 and then increasing by the ratio of the bases. This lower bound uses no independence between simplicity and the two indicator counts. A simple walk with more than \(r/128\) successes therefore exists.

At consecutive triple boundaries the arbitrary outgoing ear of one triple and the chosen incoming ear of the next meet the shared base at two different tips. Join by the unique interval there. No other use of this base occurs since the walk is vertex-simple. All used ears are disjoint even across triples. We get a simple path using more than \(rs/1024\ge ds/2^{23}\) ears, proving (2).

Thus \(J_s\) has at most \(2^{23}qt/s\) edges by successive deletion. The support graph \(J_1\) has at most qt edges since every simple projected path lifts using one ear per edge, so its longest path has length at most t. Pairs with fewer than 64 ears cost at most \(63qt\). Group the other pairs at dyadic \(8\le s\le t\) with \(s^2\le w_{uv}<4s^2\). Their total is at most
\[
              \sum_s 4s^2\cdot 2^{23}qt/s \le 2^{26}qt^2.
\]
Adding the one-base counts proves the claimed \(Cqt^2\) bound.

## Extracting independent exceptions

Take a maximum packing of p pairwise vertex-disjoint A-ears each carrying a designated site in \(T-A\). Let \(B=4Ct^2\). Partition the q bases into bins of at most B consecutive ear tips each, with at most \(2p/B+q\) bins altogether. Only cut between tips. Use all sites between the first and last tip of each bin. Forget base connections between bins for the following packing argument.

Search for a simple path using at least \(t+1\) entire surviving ears and successive bin intervals. The preceding counting proof supplies such a path whenever the remaining ear count exceeds its bound, since all of its witnesses use full ears. Keep exactly \(t+1\) successive full ears with the intervals joining them. This uses at most \(t+2\) bins. Set aside its exceptional subpath and remove these bins and all ears incident with them, losing at most \(B(t+2)\) ears. The resulting witnesses have pairwise disjoint vertex sets in the original graph. No cutting cost is charged for the length of a witness. At most b steps occur.

The weighted count on the remaining bins gives
\[
          p\le bB(t+2)+Ct^2(2p/B+q)
              \quad\Longrightarrow\quad
          p\le 8Ct^2(t+2)b+2Ct^2q.
\]
The same disjointness argument inside the original q paths gives \(|A\cap T|\le qt+(t+1)b\) by partitioning consecutive T sites into groups of \(t+1\). By [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) in [the return-core application](bank_return_cut.md), there is a transversal of at most \(2p\) vertices for the A-ears visiting \(T-A\). Delete this transversal and \(A\cap T\). A surviving core path visiting T would include between two consecutive visits to surviving starts an original A-ear through \(T-A\), a contradiction. This proves (1).


## Reproduction

Run `python -B check_weighted_return.py` and compare [the receipt](check_weighted_return.txt). The tests verify the walk constants by exact fractions, construct simple alternating routes under independent tip orders, check a separate 27-state closure for [the mixed contact argument](mixed_aperture.md), and test four-circuit phase arithmetic, trace splitting and a finite three-port cap. These are finite controls. They do not certify the general topology or the problem conjecture.
