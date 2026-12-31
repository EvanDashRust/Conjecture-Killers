# Counting repeated arms at a separator of their surviving tails

31 December 2026 UTC. A further finite consequence of [the terminal access cut](terminal_access_separator.md). The charge here is per individual arm. The price paid is only the part reaching a distinct site before its occupied endpoint. No second arm at a label is needed.

## 1. A path of incidence lists

Let C be a simple logical circuit in an ordinary opening, S the complete set of receiving sites on C of any chosen bank of private C-ears starting at distinct C sites. Different ears can share a last site and have no other intersection. On each ear choose one actual logical route and a **strictly internal** logical site \(t_i\). Let \(u_i\) be the true sum of the maxima from its start up to \(t_i\), including the edge entering \(t_i\). If several proposed positions are possible we may make all choices before taking the decomposition. We use no artificial length from a branching point inside a slot.

Remove C's vertices and the internal vertices of the chosen initial portions, stopping just before the selected \(t_i\)'s. Let W be the entire remaining logical graph. It retains every \(t_i\), all the ear tails up to but not including their final C endpoints, and all other edges between retained sites. The \(t_i\)'s are distinct even within a label.

In **one** width-optimal tree decomposition of W, every bag B satisfies
\[
                   \sum_{i:\ t_i\in B}\min(u_i,M)=O(M).       \tag{1}
\]
Equivalently the sum of actual initial bills there is \(O(M)\) after omitting at most a fixed number of the largest. In fact for every \(D>0\) the left side with D instead of M is \(O(M+D)\). In a width failure where the [nonbare path budget](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root) holds with width w, one has also, on this same decomposition,
\[
    \sum_{i:\ t_i\in B}
       \sum_{\substack{e\ {\rm on\ initial\ portion\ } i\\e\ {\rm nonbare}}}
                              \min(p_e,w)=O(w).                 \tag{2}
\]
For (2) even the omitted constant number of large terms can be restored, since each individual initial portion already has this \(O(w)\) bound.

Indeed open C at one edge to make a single base path. All initial portions are disjoint up to their distinct selected \(t_i\)'s, and have exactly those first hits on W. Apply [the all-price lemma §5](terminal_access_separator.md#5-all-prices-at-once-in-each-bag) with the [ordinary clipped circuit estimate](clipped_routes.md#1-scope) and with the separate path budget. Nothing about the number of times an omitted C vertex was used in the original list affects this argument.

## 2. A tail fragmentation

Suppose \(u_i\ge D\), \(1\le D\le M\), on m chosen arms. For any \(1\le b\le m\) one can take a cut in W of order
\[
                     O\big((1+M/D)m/b\big)                   \tag{3}
\]
leaving at most b designated sites in any component. Apply the direct [terminal estimate §4](terminal_access_separator.md#4-fragments-and-the-logical-application). For a simultaneous small-order and price calculation one can instead take successive centroid bags with (1) to split the demand on the \(t_i\)'s. At a single split the whole bag has size at most \(1+\operatorname{tw}(W)=o(M)\) by [opening treewidth](unqualified_treewidth.md), and the price of **designated sites in the bag** is bounded as in (1) and (2).

The cut in (3) hits at most its own number of complete residual ear tails. Thus when \(D\to\infty,\ m=\Theta(M)\), setting \(b=\lceil M/\sqrt D\rceil\) allows \(o(M)\) losses and ensures that **at most \(O(M/\sqrt D)\) intact tails** can be joined within one component of the surviving W. They may still form new connections through the initial parts that were removed. The same statement works without an ordinary-root assumption when the three budgets are separately available.

A special case has no initial deletion beyond C itself. If the **first actual logical slot** of each arm already has maximum at least D and its other end is not the receiver, use that end for \(t_i\). The cut then acts on all of \(G-V(C)\), with no part of any off-rim support removed first.

## 3. The residual long-logical case

At uniformly diverging arm maxima, suppose on the chosen linear list every arm has logical length at least a fixed positive fraction of its maximum clipped at M. Taking the site at half that number of steps makes \(u_i\) at least a fixed fraction of the same clipped price, since each step costs at least one. Thus the all-scale inequality (1) charges the clipped maxima themselves, with their repeated multiplicities, whenever their midpoints lie in one bag of the indicated graph. The fragmentation applies also if none of the individual prices offers a long interval and all the logical steps in the initial parts are bare.

If all these midpoints lie at unbounded *intrinsic* distance from C in a chosen available graph, it is also possible to take W as a whole distant region of that graph rather than deleting prescribed initial portions. Use the first hits of the region with the charged distance and adjoin the intervening tails for the linkage argument of [the original cut](terminal_access_separator.md). This test gives connectivity inside that region only. An arm may have large actual length and yet arbitrarily small first-hit cost on that choice of region. Formulae (1) and (3) by themselves do not exclude a branch of large price concentrated solely on the final slot into a repeated receiver.
