# A full integer interval on a chain of independent open regions

2 January 2027 UTC. A fixed number of adjustments in each [label-cut band](shared_anchor_cut.md) suffices to remove **all** intermediate price holes on certain long routes. Only one of the regions changes its chosen band at a time. The actual contact labels may change too. The connectors are charged at their own lengths, with an additional bound on how much their lengths can vary.

## 1. Finite lifting and overlap

Use a chain of \(q\ge2\) different open sets \(U_1,\ldots,U_q\), and vertex sets \(B_0,B_1,\ldots,B_q\) for the connectors. Require all the indicated sets to be pairwise disjoint. In the cycle version identify \(B_q=B_0\) and keep all other disjointness. In each \(U_i\) give two options \(s=0,1\), each a proper passage from \(B_{i-1}\) to \(B_i\), with nonempty open part contained in \(U_i\), at prices
\[
                           p_i^s+[0,k]_{\mathbb Z},
\]
with its own two **actual** endpoints, fixed throughout that option. The two options need not meet the same sites and may use overlapping paths in \(U_i\).

For every connector j fix a rule that, given the two required labels in \(B_j\), joins them by a simple path in \(B_j\) priced in \([b_j^-,b_j^+]\). A coincident pair uses the trivial join. This rule depends only on those two labels. For a chain include the two connectors at the extremes, using fixed different global endpoints in \(B_0,B_q\) as the other required labels. Use the notation
\[
                v_j=b_j^+-b_j^-,\qquad B^\pm=\sum_j b_j^\pm .
\]
Suppose for all i that
\[
                |p_i^1-p_i^0|+v_{i-1}+v_i\le qk+1.             \tag{1}
\]
Use cyclic indices for the cycle.

Then the physical prices of the indicated routes contain an integer interval \([l,u]\) with
\[
             l\le B^++\sum_i p_i^0,\qquad
             u\ge B^-+\sum_i p_i^1+qk .                       \tag{2}
\]
In fact all prices between the least and greatest supplied by these options and the rule are realized.

For a fixed binary assignment the passages and actual connectors concatenate to a simple path, or one simple cycle in the cyclic version. At a trivial join the common endpoint occurs once. Every other site belongs to one open passage or one connector only. In particular even the two-region cycle has two different nonempty open parts. Each assignment gives one full interval of width qk by independence. Changing one option changes only its own base price and at most the two neighboring connectors. Equation (1) makes the two integer intervals overlap or be consecutive. The graph of assignments under single changes is connected, proving the claim. Realizations on different assignments need never be combined.

## 2. Uniform scale test in X

Use the [physical cut assumptions](shared_anchor_cut.md#1-statement), the [label-cut mesh](metric_jump_cut.md) and their polynomial-scale inputs, with original low count \(z=n^{o(1)}\) or bounded. Each \(U_i\) is induced and connected, with every actual exterior label in \(B_{i-1}\cup B_i\) and at least one on either side. Assume the exterior labels of each \(U_i\) lie in one component of \(X-U_i\). This holds, for example, with connected connector sets on a closed chain. Let \(M_i\) be the actual maximum crossing price through \(U_i\) between its two sets of labels, and \(\nu_i\) its matching number of edges to the exterior. Fix \(a>0,\ K\ge1,\ C\ge0\) and suppose
\[
 \begin{split}
     q,\ \min_i M_i&\ge n^a,\qquad \max_j v_j\le Cq,\\
     H_i&=\min(M_i,Kq),\qquad \Sigma=\sum_i H_i,\qquad
                              \max_i \nu_i/H_i\to0 .            \tag{3}
 \end{split}
\]
The connector rules are available at all pairs required on their two neighboring sides. No single connected exterior is required to work for all i simultaneously.

In this setting one true endpoint pair for the chain, or the family of simple cycles for the circuit, has an integer price interval \([l,u]\) with
\[
                 \boxed{2q\le l\le B^++o(\Sigma),\qquad
                               u\ge B^-+(1-o(1))\Sigma .}       \tag{4}
\]
Choose \(k=\lceil K+2C+2\rceil\), fixed. At each i take the targets
\[
                       L_i=\sqrt{(1+\nu_i)H_i},\qquad H_i .
\]
We have \(L_i\ge n^{a/2}\), and \(\nu_i=o(L_i),\ L_i=o(H_i)\) uniformly. The [single-cut conclusion](shared_anchor_cut.md#5-connected-choices-on-the-label-set) supplies k changes between the indicated sides at each of these two target bands, with their upper prices bounded by the targets. Its high-band lower price is at least \((1-\epsilon)H_i\) for any fixed sufficiently small \(\epsilon>0\). This is uniform in i since a sequence of failed choices would violate that conclusion. Let \(\epsilon\) tend to zero sufficiently slowly. Thus \(p_i^0\le L_i,\ (1-o(1))H_i\le p_i^1\le H_i\). The exterior paths used in proving the cut estimate are not part of these choices. Every selected opening has interior entirely in its own \(U_i\).

Equation (1) now follows from (3). The lower estimate \(l\ge2q\) holds since each proper crossing has length at least two. Apply (2), using \(\sum L_i=o(\Sigma)\). This proves (4). It suffices for the passage part of this argument to have the two attained scales and the [cut activation](shared_anchor_cut.md) directly, with the weaker exterior hypothesis there.

## 3. Consequences for the outside edges

For cycles, a dyadic would follow if \(u\ge2l\). Hence
\[
                   \boxed{2B^+-B^-\ \ge\ (1-o(1))\Sigma .}     \tag{5}
\]
At fixed true contacts, a single fixed connector choice gives \(B^-=B^+=F\), its total actual cost. Thus (5) charges just F. In particular on a simple cycle carrying q independent full two-contact passages with q polynomial in n, if \(M_i/q\to\infty\) uniformly then
\[
                                  F/q^2\to\infty              \tag{6}
\]
by applying (5) at each fixed K. The true returns on the rest of the original cycle supply exterior connectedness for the two labels. This assertion uses the disjoint geometry of §1. In particular, a label shared by nonconsecutive attachments on a proposed circuit needs another argument.

For chains, if \(B^+=o(\Sigma)\) then \(u/l\to\infty\). The same claim holds after adding any fixed nonnegative outside cost \(o(\Sigma)\) with a genuine lifting. Thus if one of these chains joins the real ends of a slot in the [donor test](../../astra63/relative_interval_slots.md#1-setting-and-result), and every stated route stays inside the slot, it gives the third acceptable condition there. Indeed \(l\to\infty\) and \(u/l\to\infty\), so \(u\ge\theta l+b+1\) for its fixed donor. This needs all the original comparison and numerical order hypotheses of that test. The interval obtained here need not be a fixed fraction of the most expensive slot price.

## 4. Choosing edges even when an opening has several possible neighbors

Here is a version with many disjoint connected sets of labels \(B_j\), each of internal diameter \(n^{o(1)}\), and with every \(U_i\) disjoint from them all and from the other open sets. Suppose all its exterior labels are in their union, meeting \(t_i\ge2\) different sets. Assume these labels are connected off \(U_i\), and let \(M_i^*\) now be its maximum between **any** two different labels. Assume for a fixed \(a>0\)
\[
                     M_i^*\ge n^a,\qquad \nu_i\le n^{o(1)}
\]
uniformly. At a scale \(n^b\le m\le n^a/2\), \(b>0\) fixed, make a graph on the \(t_i\) sets by joining a pair if some actual passage between them has k changes wholly inside \([3m/4,m]\), for fixed k. This graph is connected by [the label graph](shared_anchor_cut.md#5-connected-choices-on-the-label-set), after contracting the different labels in each single set and dropping loops.

Choose \(0<2b<a\), use \(k=1\), and take the J scales \(m=8^j n^b\) for all integers \(j\ge0\) with \(m\le n^{2b}\). For each i retain a pair of sets as an edge if it occurs for this i on **at least two scales**. Retain all such edges with i as their color. The following two properties hold simultaneously.

1. The retained graph of color i on its own sets is connected if \(J>t_i^2/4\). Indeed if some cut fails, the J separate connected graphs each cross it, but each crossing pair could occur only once. A cut has at most \(t_i^2/4\) different crossing pairs.
2. Every simple cycle of distinct colors in the resulting union has fewer than \(2n^{2b}\) edges, eventually. Otherwise for each edge choose two of its successful scales with higher target \(h_i\). The low choice has price at most \(h_i/8\), and the high one at least \(3h_i/4\). Make the connectors inside the different \(B_j\) of the cycle, which have diameter \(n^{o(1)}\). Each option changes the total base by at most \(n^{2b}+2n^{o(1)}\le q\) when there are \(q\ge2n^{2b}\) edges. Thus (1) applies. By (2), \(l\le\sum_i h_i/8+q n^{o(1)}\) and \(u\ge3\sum_i h_i/4\), giving a dyadic since \(h_i\ge n^b\). This would lift on one simple physical cycle, a contradiction.

In particular when \(\max_i t_i=o(\sqrt{\ln n})\), there exists a choice of a connected graph at **each** region on all its neighboring sets such that every simple cycle using different regions has length \(n^{o(1)}\). Take b tending sufficiently slowly to zero, using the two conclusions first at fixed b. The chosen graphs can depend on that sequence.

At \(t_i=2\), this prohibits any polynomially long simple cycle of the graph with one edge for each such region. At larger arity it is important to keep the edge choices. As a purely combinatorial example, put \(r\ge4\) sites around a circle and one center h. Give region i the three labels consisting of h and the two ends of the ith cyclic edge. The incidence graph has a simple cycle through all r regions. Choosing just the two h-edges for each region gives a connected graph of each color but no simple cycle of length above two in the union. This example only concerns the inference from colored graphs. It neither constructs a dyadic-free physical realization nor excludes additional choices from the physical input.

[Finite controls](shared_anchor_regions_check.py) and [receipt](shared_anchor_regions_check.txt) test true endpoint changes, coincident joins, the integer overlap threshold and the projected edge selection.
