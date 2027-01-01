# A simultaneous activated-length charge over every set of centers

1 January 2027 UTC. This uses [the two return selections](shared_activation.md#4-a-transversal-with-prescribed-starting-terminals) and [the large-girth rank estimate](basis_moment.md#1-uniform-conclusions). The power saving is applied to one actual subgraph with many specified incidences, even if different high sites share large parts of the ambient graph. The cycle charges below are on genuine simple cycles. They can carry arbitrarily many independent choices at each prescribed fixed price threshold.

## 1. Result

At either order minimum G, of order n, fix \(J,r\ge1\). For any edge e let \(a_e\) be the least order of a support for a simple cycle through e admitting r pairwise vertex-disjoint ordinary two-terminal bodies of maximum true price at least J, each avoiding **both ends** of e, with all terminal passages independently replaceable on this same cycle. Count the whole support of the alternatives. Use infinity if none exists. No edge tie-break or maximum-degree assumption is required here.

Write \(F_L=\{e:a_e>L\}\), and \(d_L(v)\) for its degree at v. With \(s=1/(1-\delta)>1\) from [the physical high-girth proof](basis_moment.md#1-uniform-conclusions), there is a constant C depending on J,r such that for every \(L\ge3\) and every set H of h sites,
\[
       \boxed{\quad
          \sum_{v\in H}d_L(v)
               \le C h+C n\left(\frac{\ln(2L)}{L}\right)^s .
             \quad}                                             \tag{1}
\]
In particular remove the \(\lceil C\rceil\) largest \(a_e\)'s **at each site** from its incidence list, breaking ties arbitrarily. The remaining lists satisfy
\[
          \boxed{\quad
                \sum_v\sum_{e\text{ remaining at }v} a_e^w
                                    \ll_{J,r,w} n,\quad 0<w<s .
                 \quad}                                         \tag{2}
\]
No \(O(n)\) unit of error is added at each center in (2). The omitted incidences can include all the incidences at a vertex of small degree. For a vanishing fraction of sites carrying \(\alpha n\) true incidences, at least \(\alpha n/2\) have such returns on bounded supports, for a sufficiently large order and a bound depending on \(\alpha,J,r\). A simultaneous packing statement is in §3.

## 2. The two physical subgraphs

Work first in a 2-connected minimum. There are at most \(2h\) edges inside H by ordinary minimality. Among sites outside H those seeing at least two H sites number at most \(2h\) by projecting one two-edge path through each. The projection has no double edge by square exclusion, and any simple dyadic lifts, so a nonempty projection has order strictly below the ordinary minimum and is 2-degenerate. All incidences between these sites and H number at most \(6h\), by the ordinary edge bound on their union. The same edge bound at the whole minimum follows by first deleting a site of degree at most three.

Use the set R of ordinary sites with **just one** neighbor in H and with that edge in \(F_L\). The desired sum in (1) is at most \(10h+|R|\). Use [the activation construction](shared_activation.md#2-the-bound-needed-only-at-neighbors-of-the-labels) at \(J,r+2\). If necessary fix the choices of at most two of its bodies at the ends of e. Write D for the order bound on each usable W. Its estimates give
\[
             |R|\le C_0(2+h+3p+k),\qquad |S|\le 3p,              \tag{3}
\]
with two physical selections as follows. Use the statements also for arbitrary R chosen from these unique-neighbor sites, with no color requirement on their spokes when using §3 below.

* There are p paths from distinct R sites to other ordinary sites seeing H, with pairwise vertex-disjoint physical supports. Append the H edge at each start and one actual H edge at each end. This gives paths between labels or simple cycles at one label.
* In the second selection use k paths from distinct R sites to S labels and append just their H edges at their starts. The resulting paths are now between labels of \(H\cup S\). Their open supports are again pairwise vertex-disjoint and avoid **all** these labels.

Each passage in either selection has its own usable W, avoiding all the labels of that selection. The disjointness includes all the W alternatives. Use just one selection at a time.

Keep the baseline paths with their appended edges in G. This is a genuine subgraph, with every ordinary interior site of a selected passage bivalent in it. Hence any simple cycle in this subgraph takes whole passages, including their prescribed first edges. It gives the desired activation at **any one** such first edge by changing just the W traversal in that passage. This lifts simply with all its alternatives since the other passages avoid the support. The new full support has order at most the baseline cycle length plus D. No physical cycle sum is taken over separate components.

Therefore, for \(L\ge2D+6\), each selected subgraph has girth greater than \(L-D\). Its cycle rank is at least the number of passages minus the number of label vertices, by counting actual edges and open sites. This includes passages returning to one label. Apply the [large-girth rank bound](basis_moment.md#1-uniform-conclusions) to G with each subgraph separately. With \(E=n(\ln(2L)/L)^s\) this gives
\[
                       p\le h+O(E),\qquad
                       k\le h+3p+O(E).
\]
Equation (3) proves (1) since \(h\ge1\) can be assumed. The remaining bounded L use the ordinary edge bound. At an ordinary cutvertex apply this on the [two genuine lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex) separately and add. A local support remains physical in G. A possible original low site of either lobe can be excluded from every usable W. The count h doubles at most at the common site. The extra two choices reserved above satisfy the endpoint condition independently for each tested edge.

For (2), use (1) on \(H=\{v:d_L(v)>C\}\) at that L. The remaining incidence count above L is at most \(C E\). Letting L increase also shows that none of those remaining prices is infinite. Sum on dyadic L to obtain the asserted moment. Equivalently, after deleting \(O(E)\) edges of \(F_L\) its maximum degree is at most \(\lceil C\rceil\), by deleting enough of the excess incidences at each site.

## 3. Many prescribed spokes on a simultaneous family

Let R now prescribe any m unique-neighbor incidences at H. In either of the two baseline subgraphs of §2 when \(L\ge2D+6\), repeatedly take a simple cycle of length at most \(L-D\) and remove its whole edges. Keep the cycles with the **whole** W supports for all their passages. The passages belong to unique cycles in that family because all their interior vertices were bivalent. Thus the closed supports are disjoint outside H for the first selection and outside \(H\cup S\) for the second. Every prescribed first edge so used is fixed under the substitutions in its own W, and all other passages' adjustments can also be used independently on that same simple cycle. For just one chosen passage its full support amid fixed choices on the others costs at most L. Including every W costs at most \((D+1)L\).

If \(u_1,u_2\) count the **numbers of prescribed incidences used** in the two selections, the remaining girth test gives
\[
                p\le u_1+h+O(E),\qquad
                k\le u_2+h+3p+O(E).
\]
Thus
\[
                   m\le C_1\big(h+E+\max(u_1,u_2)\big).
\]
There is no division by L in the covered-incidence count, though counting just the cycles can cost that factor. The second exceptional set of sites can be kept sparse relative to the selected incidences whenever the first packing is sparse. The result does not assert that the two displayed families can be realized together, nor that passages at two increasing price thresholds have compatible supports.

These estimates concern access to switches. They do not compare the width of the available interval on a cycle to the charge for the remaining edges of that cycle. In particular the exponents do not by themselves prove a vertex ceiling.

The [physical projection controls](shared_transfer_check.py) and [receipt](shared_transfer_check.txt) test the complete traversal of all cycles of 180 sample subgraphs. They check the rank calculation without assuming those examples are minima.
