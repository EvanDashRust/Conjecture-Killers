# Inverse powers for the number of incidence edges to delete

2 January 2027 UTC. In the setting of [the incidence theorem](radial_incidence.md#1-simultaneous-bound) fix \(R\ge1\), and assume all \(D_i\ge d\) at sufficiently large d depending only on R and the signed inputs. Write \(\lambda\) for the number of private labels, \(z=\sum_i z_i\) and r for the cycle rank of the original bipartite incidence graph. Then
\[
 \boxed{\displaystyle
        r\ll_R \frac{\lambda+z}{d^{1/3}},\qquad
        r\ll_R \frac{\lambda}{\sqrt d}\quad
         \text{if every }z_i\le c_R\sqrt{D_i}.}                       \tag{1}
\]
Here \(c_R>0\) is fixed. Thus when all open stars are full, an incidence cycle costs \(\Omega_R(\sqrt d)\) distinct private labels even at unrestricted arities. The powers in (1) are effective algebraic exponents. The threshold and multiplicative constants still use uniform qualitative comparisons.

## 1. A rail cut with a growing number of mutually separated labels

Keep all the hypotheses and notation of [the short outside path](radial_rail_cut.md#1-a-separation-test), except that now \(k=|L|\le D\) can grow. Suppose any two distinct L labels have F-distance at least D. For any proper Q, ordinary interval J on Q and \(d_F(J,B)\ge\kappa D\) at fixed \(0<\kappa<1/10\), the cut T in U meeting all U paths from J to neighbors of B can be taken to have
\[
                      |T|\le C_{R,\kappa}(1+z+k).                    \tag{2}
\]
Here z is the original open low count of the single test. This bound holds even without \(z=o(D)\).

Indeed call L sites within F-distance \(\kappa D\) of J near, the rest distant. There are boundedly many near sites. Their closest feet along J are at mutual rail separation at least \((1-2\kappa)D\), and Q has length at most \(RD\). Use the [same extraction](radial_rail_cut.md#1-a-separation-test) on a maximum collection of disjoint paths to neighbors of B. It costs a bounded number of initial exceptions for the central-ear transversal, pruning at its separator S and excluding Q contacts, plus at most z branches with an original open loss. These numerical losses follow from [the private branch construction](expander_cut_many.md#2-many-exits-would-give-private-branches). If the disjoint count divided by \(1+z+k\) were unbounded, then \(D\to\infty\), and the remaining count would still have unbounded ratio.

In that proof now take \(S'\) to consist of S and just the near L sites. Treat the distant L labels on the far side together with B, using their distance bound. The child-test minimum is still at least \(\rho D\) for a fixed \(\rho>0\), the maximum at most \(4RD\), the open losses at most one, and each label list has size \(O_R(D)+O_{R,\kappa}(1)\). So [the prescribed-cut inequality](radial_cut_power.md#1-result) still gives the same positive intervals. In the two-real-route contradiction classify a far L end by its individual identity, just as for a far S end. It is outside U and outside P. There are now \(O_{R,\kappa}(1+k)\) classes of the near and far choices in total, since only the far choice can have a growing count. This bounds the number of remaining disjoint paths as required. Menger gives (2).

## 2. An individual request with a possible extra endpoint

We record a version of [the fixed-label forest argument](expander_cut_forest.md#3-keeping-one-actual-geodesic-and-all-of-its-label-visits). Suppose the tested graph consists of a connected ordinary graph with incidences to a set of at most k ordinary exterior labels, each pair at restored distance at least D, and possibly one further exterior label. There is no separation requirement on this further label. There are no edges between labels. Every proper price is at most \(RD\), and the test is simple, dyadic-free and of order strictly below N. If the ordinary low count is w and
\[
                             k+1+w\le aD                              \tag{3}
\]
at sufficiently small fixed \(a=a(R,c)>0\), then any requested pair of labels at restored distance at least \(cD\), for fixed \(0<c<1/3\), admits a route of value at least \(\gamma cD/2\), with all label visits fixed as in [the short-path proof](radial_rail_cut.md#2-serving-every-remote-label-by-disjoint-clusters).

To verify, pass to a denial sequence with \(k+1+w=o(D)\). A shortest path between the requested pair in the restored graph has length at most \(RD\), by the available proper path. The labels within \(D/10\) of the path number \(O_R(1)\) by separation and the single possible extra one. Split at its successive label visits. Each proper part has a cut of size \(o(D)\) from its ordinary sites to ordinary neighbors of the remaining distant labels, by [the distant-label estimate](expander_cut_forest.md#2-separating-distant-labels-when-a-bounded-list-is-nearby). That estimate only needs \(k+1+w=o(D)\), the upper price bound, the bounded number of near labels and the actual distances to the far labels. Restore all these cuts, the components meeting surviving ordinary path sites and all near labels, taking the component containing the whole path. This retains all stars except at \(o(D)\) sites and has boundedly many labels. The [block-chain computation](radial_rail_cut.md#3-the-value-at-any-requested-pair) gives value at least \(\gamma cD-o(D)\) with frozen label visits. This proves (3)'s implication.

## 3. Serving a growing list off one short path

In the test of §1 fix \(0<c<1/3\), calling x in L remote when \(d_F(x,B)\ge cD\). The following replaces the bounded-list result. For sufficiently large D and sufficiently small fixed \(\tau=\tau(R,c)>0\), assume
\[
                             k(1+z+k)\le\tau D .                    \tag{4}
\]
One can partition **all remote labels** into groups with disjoint ordinary supports in U. Each group is assigned a single root which is either in B or a **nonremote** L label. For any two different sites among the assigned labels and root, one can request one route of value at least \(\gamma cD/2\) with frozen label visits. Its only possible site on P is its own root, as a terminal, when this root is in B.

Take \(L_0\) to be the nonremote labels and let \(Y=B\cup L_0\). From each remote x choose a shortest **proper** route \(Q_x\) in F from x to Y. All its internal vertices lie in U. Its length is at least \(cD\) and at most \(RD\). On it take the ordinary prefix J from the first ordinary site up to the site \(\lceil\kappa D\rceil\) steps before the end, at fixed \(0<\kappa<c/10\) to be chosen. Then \(d_F(J,B)\ge\kappa D\). Otherwise a shorter approach to B from J would first encounter either B or some nonremote L site, since a remote site would already need distance \(cD\) to reach B. Stop there and append to the prefix from x, erasing loops. This contradicts the chosen proper minimum to Y.

Take the union T of the cuts from (2) at these at most k prefixes. Hence \(|T|\le C_{R,\kappa}k(1+z+k)\). Retain in \(U-T\) all components meeting surviving prefix sites and restore T. Keep this induced **ordinary** graph W before adding any label. Every site in W outside T has its whole U star there and has no B incidence. Label incidences to L will be restored separately in the requested tests. Each \(Q_x\) has its ordinary prefix in W, including its first ordinary site \(u_x\). Thus the component of W containing \(u_x\) has an ordinary site with a remaining path of length at most \(\lceil\kappa D\rceil\) to Y.

### Paying the short tails just once per request

In the graph on U and Y with their incidences contract each connected component of W to one site. Use this contraction only for choosing approaches. Run a multisource breadth-first search from all Y sites, with unit costs on the uncontracted edges, choosing one preceding neighbor at each positive distance. Retain the chosen edges as a forest, recording the physical incidence for each. Every site reaches Y since U is connected and sees B. The contracted site containing \(u_x\) has depth at most \(\lceil\kappa D\rceil\) by its own short tail, even if that tail visits other components of W.

For each root \(y\in Y\) treat the different subtrees rooted at its children as separate groups. Assign each x to the group containing its contracted \(u_x\), and omit empty groups. The ordinary supports obtained by expanding the contractions in distinct groups are disjoint. For a pair of remote labels in one group take the unique forest path between the contracted sites for their two \(u_x\)'s, allowing a single site. For a request from a remote label to the root take its forest path **stopping before the root**, and remember its final edge. In either case this is a connected path off all Y sites, using at most \(2\lceil\kappa D\rceil\) edges. A common root never needs to join two different child subtrees inside one request.

Expand each visited W component in full. Take the ordinary graph induced by this union and the ordinary path sites outside W, and restore all L label incidences touching it, with their true ends. If the requested root is in B restore only its chosen final edge to that site. If it is in \(L_0\) the required incidence has already been restored. The graph is connected in its ordinary part, is an actual subgraph of F and contains the requested pair. The ordinary low count w is bounded by
\[
                   w\le z+|T|+2\lceil\kappa D\rceil+1 .            \tag{5}
\]
Indeed every visited W component is restored whole with its L incidences. Only T may have paid for a lost star there beyond the original losses. The ordinary sites outside W are charged at full cost. Multiplying the last cost by the total number of terminals is unnecessary. The lifting below will use at most one request in a group.

In this graph all proper prices are still at most \(RD\), the L sites remain mutually separated and the requested distance is at least \(cD\). There is at most one extra B label. Apply §2. To ensure (3), first fix a for those comparisons. Then take \(\kappa<\min(c/10,a/20)\). Choose \(\tau>0\) sufficiently small in terms of \(a,C_{R,\kappa}\), using (4)–(5), and finally D sufficiently large. The assertion of §3 follows. Empty remote lists require no test.

## 4. Projection and rates

Use [the depth-first partition](radial_incidence.md#2-short-pieces-of-a-rooted-depth-first-search) with its \(c=1/5,\ \delta,\ J\), but choose a common integer arity threshold \(M>8J\) with
\[
                                  M\le c'_R\sqrt d                 \tag{6}
\]
for a sufficiently small \(c'_R>0\). At each unretained subtree U, (4) applies with \(R\) there replaced by \(4R\), \(k<M\), and the individual scale \(D_i\), provided the open losses in U are at most \(\sigma_R D_i/M\) for a sufficiently small fixed positive \(\sigma_R\). Indeed the product in (4) is at most \(M+\sigma_R D_i+M^2\). At each small-list test \(k_i<M\) with \(z_i\le\sigma_R D_i/M\), apply §2 directly to every requested pair, with no extra label. Reduce \(\sigma_R\) if needed. None of these constants depends on M.

Issue records for the large-list tests from each remote label as in [the incidence construction](radial_incidence.md#3-one-physical-test-at-each-unretained-subtree). For a group assigned to an ancestor site in B, use the retained piece containing that site, as before. For a group assigned to a **nonremote label** use the label itself as the other end of every record of that group. Thus the projection may now have edges directly between actual labels. There is no loop since the source label is remote and the target is not. The small served tests still have their artificial centers.

This projection is still a forest. On a simple projected circuit any given group contributes at most two records, at its one assigned piece or label. When two records of a group occur, connect their other ends by one request in that group and omit the turn through its assigned site. In the new case of an assigned actual label the two records are the two consecutive edges at that label, so that omission is legitimate. Their other ends are distinct as the group has just one record per remote label. With just one record in a group use its own supplied route between source and assigned site. The ordinary connecting paths needed at a retained piece use just the previous tree joins of length at most \(2\delta D_i\). No such join is needed at a label. The small tests use their one usual request. The [frozen-visit circuit proof](radial_incidence.md#5-a-projected-forest-with-the-extra-pieces) applies unchanged to this collection of actual routes. It allows accidental fixed visits to a label that also occurs elsewhere in the lifting. Every simple circuit would give an actual dyadic cycle.

The large-test record count e, retained piece count s and terminal deficit charge \(b_0\) now obey the same (3) and (5) of [the incidence theorem](radial_incidence.md), with
\[
              b_0=\frac{M^2}{\sigma_R}
                      \sum_{i:\ z_i>\sigma_R D_i/M}\frac{z_i}{D_i}.
                                                                         \tag{7}
\]
Indeed the unretained subtrees of a large test are disjoint and each discarded one loses fewer than M labels while costing more than \(\sigma_R D_i/M\) low sites. The small tests obey the same charge. The leaf estimate there uses all actual remote occurrences. Their assigned targets need not lie on the retained pieces, so the projection still has only the same total of vertices as an upper bound.

To return to the original rank, one change is needed since some records end at a nonremote label. Introduce **one auxiliary vertex per distinct pair (large test, nonremote target label)** used in such records, and move the target ends of those records to that vertex. This is a vertex splitting of a forest, and still a forest. In a given test each such target is near a retained piece, so there are at most s such auxiliary vertices in total by [the near-site count](radial_incidence.md#4-two-counts-on-the-retained-pieces). As before, take one record per represented incidence. There are at most \(s+b_0\) unrepresented incidences. Identifying the retained pieces and auxiliary vertices of each large test to its index now costs at most \(2s\) in cycle rank. Thus by (5) of that proof,
\[
       r\le3s+b_0\le\frac{3J}{M-4J}(\lambda+3b_0)+b_0
            \ll_R \frac{\lambda}{M}
                       +M^2\sum_{i:\ z_i>\sigma_R D_i/M}\frac{z_i}{D_i}.
                                                                         \tag{8}
\]
No charge for a duplicate record ending at one label was used. The underlying forest count includes each such record.

Take \(M=\lfloor c'_R d^{1/3}\rfloor\) in (8) to get the first bound of (1). Take \(M=\lfloor c'_R\sqrt d\rfloor\) to get the second since \(D_i/M\ge\sqrt{D_i}/c'_R\), choosing \(c_R\le\sigma_R/c'_R\). In general one can optimize M in (8) for observed losses. When every \(z_i=O(1)\), a cycle in a particular sublist needs \(\Omega_R(\sqrt d)\) labels private **to that sublist**. This does not prevent a small circuit with high-arity incident regions.

[Finite controls](radial_joint_check.py) and [receipt](radial_joint_check.txt) cover 1,430 rails, 5,456 individual requests in 602 contracted groups, 1,000 traversals in single blocks and 2,000 splits at actual label roots. Run `python -B radial_joint_check.py` with NetworkX. These synthetic controls do not test the signed constants.
