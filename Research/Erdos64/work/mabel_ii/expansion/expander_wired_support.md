# Keeping the actual paths of a short matching support

2 January 2027 UTC. For a union of short path matchings, its abstract endpoint edges supply two operations at once. They give short walks from a small tree to a distributed terminal even when the whole support is large. They also let us build the next tree away from the **paths of high hitting probability** of earlier walks. We use one common rank for every held tree. The time and volume budgets are applied in [the terminal argument](expander_wired_fan.md).

## 1. A connected physical graph with specified paths

Start with a set A of h growing terminals. Put \(L=\lceil\log_2(2h)\rceil\). Suppose at most \(O(L^2)\) matchings on A have been realized, each by vertex-disjoint paths in a host X. Require that every partition of A into two parts of size at least \(h/4\) is crossed by at least \(3h/16\) matching pairs, counting occurrences. All chosen paths have price at most d. These are exactly the outputs of [the balanced construction](expander_balanced_paths.md#1-statement) with matching size at least a fixed fraction of h and **individual** price cap d. Different matchings can use the same sites and edges. All edges of the endpoint multigraph have their own chosen physical lifts.

Write \(\Lambda=O(L^2)\), at least one, bounding both the maximum endpoint degree and the number of lifted paths through any physical site, including ends. These follow from disjointness within a matching. First extract an induced endpoint subgraph on \(A_0\), with
\[
       a=|A_0|\ge3h/4,\qquad
       |\partial_{\rm edge} B|\ge c|B|\quad (|B|\le a/2) ,
                  \qquad c=1/16 .                               \tag{1}
\]
Delete a nonempty smaller side violating (1) at its current order until there is none. The union of deleted sites cannot first reach \(h/4\), since at that time it has at most \(3h/4\) sites and its edge boundary is below \(3h/16\). Here the cut and the deleted sites are in the endpoint graph. This is an ordinary **edge** expansion test with multiplicities.

Take U induced on all the physical paths retained for (1), of order \(O(hdL^2)\). Throughout, the working graph J consists of a current endpoint graph together with its physical realization, induced in U on the union of the currently retained lifts. In applications to a physical assertion J denotes this last graph. Terminals of J are its **active** endpoint names \(A_J\). An old terminal still present internally on another lift after its endpoint name was removed is now an ordinary site with no terminal weight. No original vertex is split.

## 2. Losses in a history

On listing a physical site as lost, delete every remaining endpoint edge using it. In particular a lost terminal cannot keep an incidence. We also permit removal of individual endpoint edges. While there is a nonempty set of at most half the current endpoint count with exterior edge count less than \(c|B|/16\), delete that set in the endpoint graph, discarding its incident lifts. Restore the induced physical graph on the union of survivors. An explicitly lost physical site is absent, even if another route would have used it internally.

For cumulative physical list size u and additional edge deletions b with \(C=\Lambda u+b=o(h)\), this maintains
\[
             |A_0-A_J|=O(C),\qquad
                     |\partial_{\rm edge} B|\ge c|B|/16
                                 \quad( |B|\le |A_J|/2).         \tag{2}
\]
Indeed the original boundary of all deleted endpoint names together is at most C plus \(c/16\) times their number. All isolated endpoint names are to be discarded by the same rule. Until the deleted count first exceeds \(a/2\), (1) proves the loss estimate. At a first crossing it is at most \(3a/4\) and the original boundary is at least \(ca/4\), impossible. This permits any number of intermediate prunings. Both the active terminal sets and the physical realizations are nested.

The retained graph is connected. After any further j physical site deletions with \(j\le c' h/\Lambda\) for a sufficiently small fixed \(c'\), one actual component of the remaining graph contains all but \(O(\Lambda j)\) current terminals, **without an error from the earlier losses**. Indeed at most \(\Lambda j\) current endpoint edges are affected. In the endpoint graph with these edges removed there must be one component above half the current order, by (2) on a component union of between one quarter and one half otherwise. The complement of that component has size \(O(\Lambda j)\). Every lift of an unaffected edge is still present, and explicitly deleted terminals cannot belong to the large component.

Thus for any physical subset containing at most \(a/2\) active terminals, its terminal mass is at most \(C_0\Lambda\) times its physical vertex boundary in J. Apply the preceding giant argument at small boundary, when the giant has more than \(a/2\) terminals and must miss this subset, and use the trivial bound otherwise. All these statements concern actual paths in the graph being tested. They require no bound on the number of routes through a site beyond the declared initial congestion.

## 3. An inexpensive suffix law at any K terminals

Choose a tree containing K active terminals in a graph satisfying (2). There is a distribution on paths from the tree to a terminal such that
\[
    \text{length}\le O(d L^5),\qquad
    \Pr(v\text{ used})=O(L^5/K),\qquad
                           \Pr(\text{end}=v)\le 3/a .             \tag{3}
\]
The first hit in reverse order is used to start the path at the tree, so the open part misses it.

Here are the details. From a uniformly chosen one of the K terminals run the chain on the current endpoint graph with a move of probability \(1/(2\Lambda)\) along each incident edge and otherwise stay. Each oriented edge traversal uses its original lift. Write \(\mathcal L\) for the endpoint Laplacian. The transition matrix \(I-\mathcal L/(2\Lambda)\) is symmetric and positive semidefinite since \((x-y)^2\le2(x^2+y^2)\).

For any nonnegative g supported on at most half these sites, integrate the boundary of the level sets of \(g^2\). Using (2) and Cauchy–Schwarz gives
\[
       (c/16)\sum g_i^2
       \le\sum_{ij\ \mathrm{edge}}|g_i^2-g_j^2|
       \le\left(\sum_{ij\ \mathrm{edge}}(g_i-g_j)^2\right)^{1/2}
                              (2\Lambda\sum g_i^2)^{1/2}.
\]
For a vector of mean zero subtract a median and use this on its two sign parts. The energies on edges for the two parts sum to at most the original energy, and the squared norms sum to at least the original squared norm. Therefore the transition operator on mean-zero vectors has norm at most \(1-(c/16)^2/(4\Lambda^2)\). After \(O(\Lambda^2 L)=O(L^5)\) steps each endpoint probability differs from uniform on \(A_J\) by at most \(h^{-2}\), giving (3).

At any step the maximum mass per endpoint is still at most \(1/K\) by double stochasticity. Thus an unoriented edge has probability at most \(1/(K\Lambda)\) of being used. At most \(\Lambda\) lifts pass through any specified physical site, and a stationary contribution is at most \(1/K\). The union bound over steps gives the middle estimate of (3). Erase loops and retain only the suffix after the last visit to the tree, including that visit. This keeps the last terminal, possibly giving a path of length zero, and cannot increase any visit probability.

## 4. Choosing a later tree off the earlier suffixes

Take common rank K satisfying
\[
               Kd\le h^{1-\sigma},\qquad K\ge h^\sigma           \tag{4}
\]
for some fixed \(\sigma>0\). A tree is held with its whole physical site list and its law (3). Suppose a fixed number of earlier trees are still held with these laws. We can require a new tree and its law to avoid those trees and any specified off-tree reservations of order \(o(h/\Lambda)\) in the available history. We will also ensure each old law hits the new tree with probability \(o(1)\).

Add the old trees and reserved sites as physical losses in §2. For each earlier law and each original endpoint edge e of (1) compute
\[
              p_e=\Pr(\text{the sampled suffix meets the lift of e}).
\]
Since at most \(\Lambda\) lifts use any site, we have
\[
                \sum_e p_e\le \Lambda\,O(dL^5).
\]
Temporarily forbid the edges with \(p_e>1/(K L^9)\) for any earlier law. This costs \(O(K d L^{16})=o(h)\) **endpoint edges**. Apply §2, so the current graph still has \(a-o(h)\) active terminals. Use these additional restrictions only in making this tree and its law.

In the remaining endpoint graph every two terminals are connected by a path of \(O(L^3)\) edges. Indeed each ball of at most half the order grows by a factor at least \(1+c/(16\Lambda)\) by (2). Take any K current terminals and connect them to one of them by such paths. Their union uses \(O(K L^3)\) **endpoint edges**. On the union of their physical lifts take a breadth-first tree from the chosen root. Its physical order is \(O(KdL^3)\) and its diameter \(O(dL^3)\). Each site in it can be reached along one of the lifted paths. This whole tree uses sites covered by the indicated endpoint edges. Consequently for each earlier law,
\[
                    \Pr(\text{suffix hits this tree})
                    \le O(KL^3)/(K L^9)=o(1).                  \tag{5}
\]
The new tree's law is obtained in this same restricted graph. It misses the older trees entirely. The earlier whole trees used as physical losses had order \(O(KdL^3)\) each, so these losses indeed fit §2. This proof does not estimate hits by multiplying the order of the new tree by a uniform site bound. Such an estimate would lose a factor d.
## 5. Sampling after later choices

For a fixed number of simultaneously held trees, sample independently from their own laws **after** choosing the whole stage, including the desired current witnesses. By (3)–(5) we can simultaneously require the following for any constant number of samples.

* A suffix misses all other held trees and every further specified set of \(o(K/L^5)\) sites.
* Its endpoint belongs to any specified set missing \(o(h)\) members of \(A_0\), even a set of active names of an independently chosen later witness.
* Different sampled suffixes are disjoint with probability \(1-o(1)\) if \(dL^{10}=o(K)\), by conditioning on one of them.

In particular two trees can be joined privately: take their two suffixes ending in a common current graph obtained by (2) off the whole held trees and the other reservations. Join the endpoints in that graph by the same endpoint diameter bound, lift, and simplify. This costs \(O(dL^5)\), avoiding all other trees and off-tree reservations of order \(o(K/L^5)\). Its only contacts with the two trees are at the chosen ends. For prescribed sites on the trees use the internal tree paths as well. The whole construction may be repeated with fresh independent samples, with later arrivals determined using previous outcomes. Only the conditional existence of the next pair of paths is needed. No sets of small conditional probability are used as new laws.
