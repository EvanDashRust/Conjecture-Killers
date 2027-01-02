# From a long prescribed turn in an open region to a connected puncture

2 January 2027 UTC. The [restart](angle_restart.md) uses geodesics in the deletion of a **connected** set. The omitted contact sites of a physical passage can be scattered in different components. A metric reduction loses at most a factor proportional to the number of labels times the bisection cost. It does not assert a comparison forest gives simultaneous disjoint replacements.

## 1. One cluster of a disconnected deletion suffices

Let X have bisection at \(T\ge1\), as in [the projection lemma](shared_power_cut.md#1-a-projection-lemma). Take any nonempty set Z of b vertices, not necessarily connected. Let \(u,v\) see the **same** \(z\in Z\) and have finite distance L in \(X-Z\). Write \(T_1=\lceil10(T+1)\rceil\). Then either
\[
                         L=O(bT_1)
\]
or there is a connected \(Y\subseteq V(X)\) with
\[
      |Y|\le 1+2T_1(b-1)
\]
and a geodesic in \(X-Y\), both ends adjacent to Y, of length at least \(cL/(bT_1)\). The geodesic can be required to lie in the original component of \(X-Z\) at u,v.

Join pairs of Z sites within X-distance \(2T_1\), and let \(Z_0\) be the component of z in this auxiliary graph. Every shortest u,v path in \(X-Z_0\) stays within X-distance \(T_1\) of \(Z_0\). Indeed at a farther point take the arc of \(2\lceil T\rceil\) steps each way. It exists since the ends see z. It is geodesic in X, since a shorter route could not meet \(Z_0\). The two remaining flanks joined through z form a competing route farther than T from the center by geodesicity in the deletion, impossible. **This proof uses just z for the return**, so does not need \(Z_0\) connected in X. No such path can meet any other site of Z. It follows that its length is L and any original geodesic P of length L in \(X-Z\) is geodesic also in \(X-Z_0\).

Take a spanning tree on \(Z_0\) using the stated pairs and keep its sites and one shortest X route per edge. Its vertex set Y has the indicated order and is connected. Every point of Y is within \(T_1\) of \(Z_0\), since the chosen edges had distance at most \(2T_1\). Delete the Y sites from P. There are at most \(|Y|\) hits. A longest surviving segment has length \(\gtrsim L/(bT_1)\) when \(L/(bT_1)\) is sufficiently large. It is geodesic even in \(X-Y\) since \(Z_0\subseteq Y\). Both ends are adjacent to removed sites of Y along P, or are original P ends seeing z in Y. Thus **every** surviving segment already has the requested endpoint contacts. They stay in the original component. No projection of a path back through a deleted site is required.

## 2. Where to apply the estimate

Let X be a 2-connected dyadic-free host with the order comparisons and inputs of [the connected-label proof](angle_cluster.md#1-hypotheses-and-the-first-hit-test), with at most one low site. Let U be any connected induced open region, \(Z=\partial_X U\), \(b=|Z|=n^{o(1)}\). For distinct labels x,y in Z with a true connection outside U, consider the minimum d of the proper x,y prices through U. If \(d\ge n^a\) with fixed \(a>0\), we obtain a geodesic as in §1 of length at least \(d n^{-o(1)}\) **inside the original open U**, in a block with subpower damage.

Indeed the graph on Z joining pairs with a proper price through \(s=n^{o(1)}\) has x,y in one component, by [incidence parity](shared_cell_diameter.md#2-what-a-large-value-of-l-requires). Choose a simple path of at most \(b-1\) edges there. Concatenate the true short passages by joining their consecutive feet at each intermediate label **inside U**, omitting that label. A walk suffices, since it can be simplified. Thus
\[
                      d\le (b-1)s+\sum_{z}\ell_z ,
\]
where the sum runs over just the intermediate labels and \(\ell_z\) is the distance in U between the two chosen feet at z. Some such label has \(\ell_z\ge d/(2b)\). These two sites see the same actual z. Take a geodesic of this length in U. With the two incidences to z it gives one simple physical cycle.

Work in \(X[U\cup Z]\) and take its actual 2-connected block K containing that cycle. Every connected component off K has just one attachment to K and contains a label in \(Z-K\). Otherwise its attachment would separate X because all sites in U have their entire stars in \(X[U\cup Z]\). Hence the labels of K and all its occupied joints together number at most b. Mark them and any original low site. All unmarked stars in K are true X stars. In particular **the block itself** has at most \(b+1\) low sites and order at most \(2N\). Short span and ambient bisection are subpower in the original n on this block by the same fixed-power inputs. It is large since it contains the chosen geodesic.

Take §1 in K with \(Z\cap K\). The original geodesic stays shortest after deleting these labels in K because every remaining site lies in U. The selected connected set and all further operations of [the restart](angle_restart.md) can therefore be taken **entirely in K**. The initial subgeodesic from §1 remains in U. One need not assume that all the original b labels are close together, nor that the entire graph after deleting them is 2-connected.

## 3. A necessary concentration and an alternative for the incidence test

For any fixed \(0<\eta<1\), in §2 at sufficiently large n some actual vertex of \(U\cup Z\) sees at least \(d^{1-\eta}\) different sites **in U**. In fact for each fixed k, one such vertex is the end of at least \(d^{1-\eta}\) different k-adjustable approaches through different hanging components in the final connected-label test, with disjoint supports off the vertex and with the open hanging parts wholly in U. It is possible to require these components to have full X stars counting their actual contacts, and at most two different final labels besides their own joint. The contacts used by distinct tests can be specified separately.

To see this, use the restart with fixed \(\epsilon<\eta/10\), say \(\rho=1/2\), and \(\theta<\epsilon/100\). Include every mark of K in the original low list if needed. The wave inequalities are unchanged with this subpower number of extra marks. The count of separate approaches in [the last step](angle_restart.md#5-where-the-activated-material-is-and-the-true-endpoint-tests) is at least \(d^{1-\epsilon-o(1)}\). Discard components and approaches using an original mark off the final label set. This costs \(O(b+1)\) by disjointness. The asserted fold test is per component and each actual endpoint stays specified in the original graph. There are at most \(n^{o(1)}d^{2\theta}\) possible final labels, so one works for the required number of **different** components. The final incident sites in the components are distinct. Only one of these arms at a time was used to obtain its price constraint. In particular the conclusion does not assert that the high vertex lies in Z.

In a family of disjoint U, charges to the vertices **inside** U add even when the same old high label outside the family serves many different tests. Thus (for example) if the maximum number of neighbors **into an individual** U at any site of \(U\cup Z\) is subpower, then every proper minimum at labels connected outside U is subpower. This does not require the private interiors to be 2-connected. A single large number of contacts across all U need not violate that sufficient condition.

See [the finite geometric checks](angle_puncture_check.py) and [receipt](angle_puncture_check.txt). They test the cluster calculation and the distinction between K and U. The local hypotheses on through-core size and prices in [the incidence theorem](shared_cell_transition.md#1-setup-and-finite-price-data) are separate. A bound on minima alone does not imply that a given label pair has a unit step.
