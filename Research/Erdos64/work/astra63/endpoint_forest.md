# A majority of outside sites from endpoint parity

Use [the induced-forest formula](induced_forest.md) with A empty on a cubic or cubic-except-one-bivalent graph G with a cycle and no dyadic. Choose I and a fixed path system in U outside I for which the number of permitted link choices is odd. Such a system exists because their total count is odd. There is no assumption of maximum order of I in this argument.

## The endpoint forest and the size bound

Let \(i=|I|\), \(c=c(G[I])\). Let x be the number of sites of U with no neighbor in I and h the number with two such neighbors. There are no more than two since each site in U has a neighbor on its path. Every two-neighbor site must be a path end. Write \(\epsilon=1\) if a bivalent of G lies in I, zero otherwise.

For the chosen paths retain every edge in \(G[I]\) and all links from their endpoints to I, including **both** at two-choice endpoints. Do not retain path edges in this test. The enlarged graph on I and the endpoints is a forest and each component has an even number of endpoints. Indeed contracting \(G[I]\), removing the forced endpoint leaves and suppressing the two-choice endpoints gives exactly the auxiliary forest in the [link count](induced_forest.md#reassemble-the-unused-sites). The component condition says that the total required even arrivals can be distributed there. Each forced endpoint contributes one, and each auxiliary edge contributes one. Conversely, with at least one I neighbor at every endpoint these two conditions give oddness, with precisely one choice of links.

In particular \(h\le c-1\), since I is nonempty. Counting the actual boundary edges from the two sides gives
\[
                  |U|-x+h=i+2c-\epsilon,\qquad
                  |U|\ge i+c+1+x-\epsilon .                      \tag{1}
\]
This uses \(i-c\) tree edges in I, and the original degree sum \(3i-\epsilon\). Thus a **strict majority** of the physical vertices can be required to be on the paths of orders \(2,6,14,\ldots\). More strongly, if W denotes the sites of U with exactly one neighbor in I, then
\[
                         |W|=i+2(c-h)-\epsilon .
\]
In particular even the one-neighbor sites outnumber I. This is a parity-selected family, not an assertion for every configuration with some admissible links.

## A separate parity at every enlarged tree

Let K be a component of the enlarged forest. Within K write \(i_K\) for the number of I sites, \(h_K\) for its two-choice ends, \(w_K\) for its forced ends and \(e_K\) for the number of original I-to-I edges. Let \(t_K\) be the number of arrivals into its I sites from **internal** sites of the long outside paths, including all such edges whether or not a comparison uses them. Let \(\epsilon_K\) record a bivalent among the I sites of K. Tree size and degree counting give
\[
             e_K=i_K-h_K-1,\qquad
             w_K=i_K+2-t_K-\epsilon_K .
\]
Indeed the edge count in K is \(e_K+2h_K+w_K=i_K+h_K+w_K-1\), and the sum of degrees at its I sites is \(3i_K-\epsilon_K-t_K\). Since \(w_K+h_K\) is even,
\[
                      e_K+t_K+\epsilon_K\ \text{is odd}.         \tag{2}
\]
Thus every enlarged component needs an original I edge or an arrival from a long-path interior unless it contains the defect in I. These units are disjointly charged across the components. Neither endpoint incidence of a two-choice end counts as an arrival from a long-path interior.

## Short remnants in a cubic graph

Now suppose G is cubic. On U use the two-site paths as selected edges. If a component of \(G[U]\) is a cycle covered entirely by such edges, every site of that component has exactly one neighbor in I. The two perfect matchings on the cycle give identical link conditions, with no choice at the sites concerned. Toggle the first such component, ordering by vertex names. This cancels all these cases and leaves (1) valid on a remaining system. More generally let S be the union of the two-site paths only. Then \(G[S]\) has degree one or two at each site. Any cycle component of it is already a component in \(G[U]\), because every short-path site needs an I neighbor. Thus \(G[S]\) is a linear forest with each path of even order. Each end of a component in \(G[S]\) either has two neighbors in I or sends its remaining edge to a long-path site. Hence with q the number of short components and L the set of long-path sites,
\[
                      2q \le h + |E(S,L)| \le c-1+|L|.            \tag{3}
\]
The last inequality uses the two path edges at internal long-path sites and a path edge and an I link at long-path ends.

If **all** the paths in the system have order two, \(U=S\), \(h=2q\) and \(x=0\). Every component of \(G[U]\) is an even path with its two-choice endpoints exactly at the ends. Then
\[
               q\le(c-1)/2,\quad |U|=i+2c-2q,\quad
          |U|-2q=i+2(c-2q)\ge i+2 .                             \tag{4}
\]
In particular there are strictly more internal sites on these paths than the entire order of I. The case of an induced matching has disappeared.

Put \(f=c-2q\), the number of enlarged components. Each contains an **odd** number of original I edges by (2), hence
\[
           i\ge c+f=2(q+f),\qquad |V(G)|=2(i+q+f)\ge6(q+f).
\]
Equality requires exactly one I edge in every enlarged component. In particular an independent I cannot support this all-short case. Every component contains an even number of the \(2q\) endpoints of \(G[U]\) together with any attached forced endpoints of the selected two-site paths. Equivalently, ignoring the forced leaves in the enlarged forest and keeping just I and the \(2q\) optional endpoints, each component has even **order**. To check the latter claim in the cubic case, in one such component let \(i'\) be its count of I sites, h' its count of optional endpoints and w' its incident forced leaves. In the tree with the forced leaves restored the I sites all have degree three, the optional sites degree two and the forced leaves degree one. Thus \(w'=i'+2\). The endpoint parity \(w'+h'\) is therefore also the order parity \(i'+h'\) after stripping the forced leaves.

These bounds do not exclude arbitrarily many long even remnants by themselves. In (3) and (4), the number of components, the lengths of the selected two-site paths and the lengths of the paths they induce collectively are different data. No upper bound on the last lengths is asserted.

The [endpoint replay](check_marked_distances.py) in the [marked-distance controls](check_marked_distances.txt) verifies the all-short identities on the test systems. Their graphs may have dyadics.
