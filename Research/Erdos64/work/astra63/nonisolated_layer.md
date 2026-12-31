# Paying repeated large slots in a price class

31 December 2026 UTC. The first lemma is about finite two-connected graphs with any choice of designated edges. Its application is to **incomplete** through intervals on a marked three-neighbor system of real slots. A circuit containing just one designated slot is insufficient. We obtain a constant fraction of designated edges on circuits containing at least two such edges, with no repeated payment for low-price edges.

## 1. A forest chosen for a set of edges

Let G be a finite simple two-connected graph. Designate any \(F\subseteq E(G)\) of at least two edges. There is a forest \(A\subseteq E(G)-F\) such that **each** edge of F lies on a simple cycle of \(A\cup F\) containing a second edge of F.

Choose a forest A maximizing the number of such covered edges. Call B the union of **all** the qualifying cycles and discard every edge of A not in B. In a connected component of B any two distinct vertices have a simple connecting path in B using an F edge. Indeed take the chain of blocks between the vertices. Every block contains a full qualifying cycle since every edge of B belongs to one, hence contains an F edge. In a two-connected block one can prescribe an edge on a simple path between any two different sites, by adding a temporary edge between the sites and using a circuit through the two edges. The standard two-edge circuit assertion also follows by subdividing both and taking two disjoint connections. Use this on one block and concatenate with arbitrary portions in the rest.

Suppose \(f\in F\) is not covered. If its endpoints are in the same B component, adjoining f to the preceding path covers it, impossible. Regard all vertices not yet in B as singleton components. Take a simple cycle in G through f and a second edge of F. Contract each B component and read this cycle as a closed walk, ignoring edges internal to a contracted component. It uses the image of f exactly once. There is a simple circuit through that edge using just a subset of the projected edges of the walk, allowing parallel pairs. For instance cut immediately after f and simplify the remainder to a return between its two ends.

Use the original physical edges of this selected circuit. Add its edges outside F to A; this preserves the forest property since these additions form a forest even on contracting all B components, by omission of f. At each contracted component join the two used endpoints by a path in B, trivial if equal. This makes a single simple cycle using f in the enlarged system. If even one join is nontrivial, it can use an F edge by the first paragraph. If all are trivial, the selected physical edges are already a simple cycle contained in the original simple cycle. Thus it is the whole original cycle and also contains a second F edge. In either case all earlier covered edges remain covered and f is newly covered, a contradiction.

## 2. Disjoint accounting

There is a family of edge-disjoint simple cycles each containing at least two F edges and together containing at least \(|F|/4\) F edges. These cycles can meet at vertices.

Take the uniform even edge set on \(A\cup F\). Any f in F occurs with probability one half by §1. A simple cycle through f containing no other F edge would consist of f and the **unique** path \(P_f\) in A between its ends. If that path does not exist then any decomposition of the even set into simple cycles already pays for f whenever it occurs. Otherwise the cycle on \(P_f\) and f misses at least one edge g of \(P_f\) when replaced by a qualifying cycle through f. More precisely a qualifying cycle cannot contain all of \(P_f\) together with f, since it is simple. The two indicated cycles have patterns \((1,1)\) and \((1,0)\) on f,g. Toggling them shows that \((1,0)\) occurs with probability one quarter. In this event any cycle paying for f uses another F edge.

Decompose each even set into edge-disjoint simple cycles in any way, discarding those with fewer than two F edges. Expectation proves the assertion. This is a lower bound on coverage by one actual family of cycles. For its use in a slot graph the transfers of individual cycles are separate and require no physical compatibility at shared vertices.

## 3. A consequence for incomplete menus

Take a finite simple logical X on n anchors with z marks, in which every nonempty unmarked set leaving at least three anchors outside has at least three different external neighbors. Use genuine physical slots private off their logical endpoints, with simple dyadic-free expansion. We assume each independent traversal on a simple logical cycle lifts as usual. There is no order premise until additional estimates on the low toll are requested.

Choose any family H of its edges with integer scales \(l_f\ge1\). For each of these require an interval \([l_f,u_f]\) with
\[
     u_f\ge(2+\gamma)l_f,\qquad
       |[l_f,u_f]_{\mathbb Z}\setminus A_f|\le\epsilon l_f ,     \tag{1}
\]
where \(0<\gamma\le1\) is fixed and \(A_f\) is its actual menu. Other prices outside the interval are unrestricted. For the other edges e fix any nonempty true interval \([a_e,b_e]\) of prices, allowing a singleton, and use the nonnegative toll
\[
                    q_e=(2a_e-b_e)_+,\qquad Q=\sum_{e\notin H} q_e .
\]
Positive excess on untouched slots costs nothing here.

For every fixed \(0<\eta<1\), if \(\epsilon\) is sufficiently small in terms of \(\gamma,\eta\), the following holds at every \(1\le T\le P=\max_{e\in H} l_e\):
\[
       \boxed{\displaystyle
          |\{e\in H:l_e\ge T\}|
                      \ll_{\gamma,\eta} Q/T+(1+z)(P/T)^\eta .}   \tag{2}
\]
The empty case is automatic.

To prove this let \(A>1\) be a sufficiently large fixed ratio and take
\[
             \epsilon\le\min\{\gamma/6,\ 1/(4A+4)\}.
\]
Call a simple cycle balanced at scale s when no H edge of the cycle has scale at least As and at least two have scales in \([s,As)\). On this cycle write \(U=\sum_{f\in H\cap C} l_f\), \(h=\sum_{f\in H\cap C}|[l_f,u_f]_{\mathbb Z}\setminus A_f|\). The sum of the corresponding menus includes the full integer interval
\[
                  [\,U+h,\ \sum_{f\in H\cap C}u_f-h\,].        \tag{3}
\]
For \(h>0\) the scales apart from the largest have sum at least \(U/(1+A)\), hence at least h. Thus we may split into two groups of summed scales at least h. If the largest is below h, greedily reach h in one group using less than \(2h\) in total. In either group the summed interval has at most the sum of the missing counts as holes by \(|S+T|\ge |S|+|T|-1\). Every integer in (3) allows at least \(h+1\) representations across the two nominal full intervals, beating the total missing count. When \(h=0\) this is immediate.

Consequently
\[
                         \frac\gamma2 U
                          <\sum_{e\in C-H} q_e .               \tag{4}
\]
Indeed (3) has excess at least \(\gamma U-3h\). If (4) fails, adding the true other intervals gives cycle lengths forming a full interval whose upper endpoint is at least twice the lower. Its lower end is at least three. This violates dyadic exclusion.

## 4. The block count in a prefix

For \(h(s)=|\{e\in H:l_e\ge s\}|\), delete the \(h(As)\) edges of scale at least As from X and mark their ends. Pad the original marks to three anchors where possible. The resulting graph has the same three-neighbor condition at unmarked sets, now with at most \(z'=z+2h(As)+3\) marked sites.

We recall a deterministic count. Such a graph has \(O(z')\) blocks, counting bridges too. Use the block and site incidence forest, with a center for every block joined to its actual sites. In each component keep the smallest subtree spanning its marks. There is no component missing marks, since its external neighborhood is empty. A component with just one mark can contain only that site, since the unmarked remainder would have boundary at most one. Every block center lies in the selected trees. Otherwise there would be an entire open side without marks attached through just one site. In detail, at an omitted center nearest to a kept subtree, take the attachment site towards that subtree and all branches under the center. The set of other actual sites is nonempty, unmarked, and could exit only through that site. The same argument applies if the first step off the tree is from a center to an attachment site and then to an omitted center.

A degree-two block center in a retained tree must represent just one edge. Any further site of its block would be unmarked, lie outside the retained tree and belong to no other block. The set of all such sites would have only the two retained neighbors of the center as possible outside sites, impossible. Further, any unmarked actual site of degree two in the retained tree cannot have two degree-two centers as neighbors; its whole graph degree would be two. The leaf count, hence the branching degree sum, is \(O(z')\). Splitting the trees at marked and branching nodes now leaves \(O(z')\) paths with all open vertices of degree two, each containing at most one degree-two center away from the split sites. This proves the count, also when an original mark is itself an articulation. Graphs with fewer than three sites obey it directly.

In every block with at least two edges of scales \([s,As)\), use those edges as F in §2. Each produced cycle is balanced, so (4) applies. The cycles across all blocks are edge-disjoint. The total number of such F edges in these blocks is at most \(8Q/(\gamma s)\). Every other block pays for at most one edge of the class. Thus for an absolute \(C_*>1\)
\[
                 h(s)\le \frac{8Q}{\gamma s}
                       +C_*(1+z+h(As)).
\]
Take \(A\ge2 C_*\) and \(A^\eta\ge2C_*\). The toll terms at the successive scales \(T,AT,\ldots\) sum geometrically to \(O(Q/(\gamma T))\) even after the recursive factors. The other terms cost \(O((1+z)(P/T)^\eta)\), proving (2).

## 5. Consequences and limitations

* On an actual rigid opening, mark its two ends. If outside H all slots are bare, of bounded maximum or have a true interval of nonnegative excess, then \(Q=O_J(n)\). For bounded maxima J use one genuine power per slot by its real order license. At each power there are \(O(n)\) such edges by simple dyadic-free projection. Bare edges are already of this type. One can also use \(Q=O_J(n)\) from linear sparsity of the logical graph if available.
* If \(P\le n^q\) for a fixed q, choose \(\eta\le1/(2q)\). Then \(h(T)=O_{\gamma,q,J}(n/T+\sqrt n)\) with two marks. In particular the number with scales above any diverging threshold is \(o(n)\). In the [proper ordinary pricing setting](cardinality_prices.md#1-statement), an opening of order \(n\gtrsim M\) has \(P\le n^{O(1)}\) by the [near-linear upper bound](nearly_linear_prices.md). Here use \(l_e\le p_e\), which follows from (1) for \(\epsilon<1\) since the interval still has a surviving price.
* A sharper common-threshold statement for two marks is \(h(T)=O(n/T)\) when \(P=O(n)\) and the toll is linear. With \(P\le n^{1+o(1)}\), for example, this gives the same bound through \(T\le n^{1-\xi}\) at any fixed \(\xi>0\).
* In particular (1) permits a vanishing proportion of missing prices instead of fully available intervals. This is a count of scales. It does **not** transfer an arbitrary cycle through one dominant edge or give the order bound in [relative interval slots](relative_interval_slots.md) without further hypotheses. The constant in a fixed-parameter marked theorem could still grow faster than T. No actual menu correction is inferred at an isolated single edge.

[Finite controls](check_nonisolated_layer.py) and the [receipt](check_nonisolated_layer.txt) check the augmenting forests, the \(1/4\) expectation under a decomposition favoring singleton cycles, and incomplete interval sums. For the simultaneous application with fixed tolerance chosen last see [relative interval slots §5](relative_interval_slots.md#5-no-alternate-path-assumption-with-polynomial-price-bounds).
