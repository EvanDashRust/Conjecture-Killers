# Pass 530 — Local signed counts export large private restorations to the same short-cycle bank

30 December 2026 UTC. Written deduction from Mabel's new [joint failed-arm estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a30e9d441fa4678b069b00effcad86ac8f34b51/Research/Erdos64/work/astra63/joint_failed_arms.md) at 2a30e9d4, the [private-side trimming](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a30e9d441fa4678b069b00effcad86ac8f34b51/Research/Erdos64/work/astra63/unsupported_bases.md), and the [shared boundary estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a30e9d441fa4678b069b00effcad86ac8f34b51/Research/Erdos64/work/astra63/shared_boundary.md). No W or V hypothesis. The result is for faithful chambers in a 3-connected host; it is not an unrestricted ceiling or an end-to-end Lean proof.

## 1. Setup and main bounds

Let G be a finite simple 3-vertex-connected dyadic-free graph of order at most N, the least one-defect order. Let H be a set of h actual labels. Let U_i be vertex-disjoint connected subgraphs of G-H with two distinct prescribed terminals in each. Let D_i be d_i marked sites including the terminals; at each unmarked vertex of U_i require that **all** real incident edges of G are present either as ordinary edges in U_i or as the specified additional edges to H. Edges to labels cannot be used in a terminal path. Mark deficiencies if applicable. This strong full-star condition is automatic at the nonexceptional sites of a cubic host when three distinct edges have been retained. It is not automatic in a general high-degree extracted subgraph.

Let m_i be the maximum actual terminal length in U_i, K_i its set of savings from m_i including zero, and q_i=|3K_i-K_i|-1. Disjointness means physical vertex disjointness, not a set of independently unfolded copies.

For T>=2 put
\[
  J_i=J_0+\lceil\log_2(16(5+4m_i^2+8T^2))\rceil ,
  \qquad A_T=\sum_i \frac{m_i}{J_i^{261}},
\]
with a sufficiently large absolute integer J_0. Define b as follows. In each actual terminal core choose all still unmarked internal bivalents with a hanging component whose longest simple internal path exceeds 4T². Only one such component per base is counted; the choice and trimming are detailed below. These b components are pairwise vertex-disjoint, and each admits an actual H-to-H path of price greater than T, with distinct *true* endpoints and nonempty open interior in that component. In particular none uses its own base. The count obeys
\[
                  A_T\le C\big(h+\sum_i(q_i+d_i)+b\big).             \tag{1}
\]
No dependence on the largest hanging component or on the largest path in a different chamber appears in J_i. All constants in this note are absolute but unevaluated unless specified.

Moreover fix a length threshold ell>=4. Choose one maximum-cardinality packing of cycles of length >=ell in G-X, for a fixed X subset of H (possibly empty). Use the short-member cutoff R(ell) of the shared boundary theorem, and denote its error function by B(ell). Let u count short members of this **one packing** entirely within the b selected components above. If T>=C_1 B(ell), then
\[
                  b\le C_2\left(h+\frac{B(\ell)u}{T}\right),       \tag{2}
\]
hence
\[
 \boxed{\displaystyle A_T\le C_3\left(h+\sum_i(q_i+d_i)+
                                      \frac{B(\ell)u}{T}\right).}   \tag{3}
\]
Thus the new long-side cost forces genuine distinct short packing members in the original chamber geometry. The label set is paid once, not once per chamber, scale, or side.

There is also a bounded-degree form with *no size bound at all on the restorations*. Set J_i^*=J_0+ceil(log2(16(5+4m_i²))). Then
\[
 \sum_i m_i/(J_i^*)^{261}\le
 C\left(h+\sum_i(q_i+d_i)+\frac12\sum_{y\in H}\deg_G(y)\right).      \tag{4}
\]
In particular in the actual no-defect minimum, which is 3-connected cubic, the degree sum costs at most 3h. This branch does not have the newly isolated unsupported two-lead-arm exception in a faithful chamber. This does not address the genuine block-ring case, or the lifting of the required narrow menus from every possible large counterexample.

## 2. The actual cut condition and trimming

Replace each U_i by its terminal component, and form its return core R_i consisting of all vertices and edges on simple terminal paths. The core is the chain of the blocks between the terminals, with no off-chain component having more than one joint (a second joint would lie on an actual terminal path). Thus R_i is induced in U_i. Charge the joint of each discarded component containing an original mark, and keep original marks in R_i; the number of distinct marks allocated this way is at most d_i. Components not meeting the core are immaterial. At a marked site or a site with three ordinary core directions we may discard its hanging components and label incidences. At every remaining internal bivalent retain its label edges and entire unmarked hanging components, unless it has a long one as in the definition of b. For each such long base keep no hanging components and mark that base. Choose one long component there for the bank. The new mark count is at most d_i+b_i, with sum b_i=b, and the terminal menu is unchanged.

Every retained off-core part F at an unmarked site r has no omitted host incidences, so its actual outside neighbors in G lie in {r} union H. F is connected, nonempty, misses all marks, and meets the core only at r. The sole-arm case of the joint estimate would require exactly one edge to r and exactly one to H. Those two actual edges would disconnect G. This is impossible in the 3-connected host. In fact there must be at least two *distinct* label neighbors in H: unless the complement has only the outside neighbors themselves, deleting r and at most one label would separate F from another core site. The distinct terminals guarantee that other site. This argument also applies to each of the chosen long components, with no premise about its price menu. At an unmarked core bivalent with a direct label edge the restoration is supported. Thus the charge t_i of the joint theorem is zero for the trimmed chambers, even if some discarded degree-three-or-higher core sites lost unused incidences. A retained hanging component has its entire real star, which is the part needed to exclude its two-edge failure. No new ordinary terminal paths are created by trimming, and every old one remains.

For the ordinary path bound in the trimmed chamber, the core itself has every simple path of length <=4m_i². To see the block estimate, use the [vine construction](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a30e9d441fa4678b069b00effcad86ac8f34b51/Research/Erdos64/work/astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits) on an arbitrary path in a nonbridge block: if the longest cycle length is c, the path length is <=c². In a 2-connected block, two disjoint approaches from the block's distinct terminal pair to such a cycle, followed by the longer arc, give a terminal path of length >=c/2. The maxima of terminal paths of the blocks sum to m_i with the bridge costs. Summing the individual bounds 4 times the squared maxima gives <=4m_i², including the bridges. A simple path can visit a hanging component only at its beginning or end, since entering and leaving through the same joint would repeat a vertex. There are at most two such portions and two base edges. Each retained component has all simple internal paths of length <=4T² by construction. Thus we may use
\[
                         \mu_i=4m_i^2+8T^2+2
\]
as an ordinary path bound in the joint theorem.

## 3. Pay the shared boundary at heterogeneous scales

The stated joint estimate uses one L bounding all ordinary path lengths in the subfamily. Divide the trimmed chambers by the dyadic magnitude of J_i: class k has 2^k<=J_i<2^{k+1}. Use L=2^{k+1} on that whole class. If Q_k is the sum of q_i+d_i+b_i in it, the joint theorem with t_i=0 gives
\[
             \sum_{i\in k}m_i\le C\,2^{260(k+1)}(h+Q_k).
\]
Therefore the contribution to A_T of that class is at most C 2^{260} 2^{-k}(h+Q_k). The geometric series costs at most a constant times h, while each Q_k is paid only once. This proves (1). One can use exponent 260+epsilon at any fixed positive epsilon in place of 261 by summing 2^{-epsilon k}; the constant then depends on epsilon. We keep 261 for clarity. This step is not an assumption that individual folds at different scales succeed.

If instead all hanging components at bivalent bases are dropped and the affected bases marked, the same argument has mu_i=4m_i² and counts the bases in b. Every selected component has at least two distinct labels and therefore at least two distinct incident H edges. These edges are private to the components even if the receiver labels repeat. Hence b<=sum(deg_G(y):y in H)/2. This proves (4); no private side has to be bounded in order or path length.

## 4. A long path inside one side gives a genuine long route between true labels

Fix one selected F with joint r. Let P be a simple internal path of length p>4T². Put Z=N_G(F) intersect H. We have |Z|>=2. The graph G-r is 2-connected. In it the only outside neighbors of F are Z. Form the auxiliary simple graph on F with a new vertex z joined to each vertex of F incident with Z. This is solely a connectivity construction, not a dyadic-free fold. It is 2-connected: F itself is connected; after deletion of any v in F, each remaining component reaches Z in G-r-v because that graph is connected and no other exit exists. The graph has at least three sites as p is large.

Apply the vine construction from §2 to P in this 2-connected graph. It gives a simple cycle C of length c>=sqrt(p). We transfer a path of length >=c/2 to distinct true labels as follows.

* If C avoids z, it lies in F. In G-r obtain two vertex-disjoint approaches from C to distinct sites of Z, by vertex Menger between C and Z, allowing deletion of endpoints. Both sets have at least two vertices and the graph is 2-connected. Trim at the last C site and first Z site. No nonlabel vertex outside F can be visited before a label, by the actual boundary condition. The two distinct C contacts can be joined by the longer arc, producing an actual simple Z-to-Z route of price >=c/2.
* If C uses z, its two neighbors in C are distinct physical F sites. Choose actual label neighbors for them. If two distinct labels can be chosen, lift the cycle to a simple true-label route of the same price c. Otherwise their only possible labels are the same y. The lift is then a real cycle in F+y. In G-r-y, which is connected, take a path from that cycle minus y to Z-{y}; trim it at the first other label and last cycle contact. It has interior in F and misses the lifted cycle before joining its contact when read in reverse. Concatenate with the longer of the two arcs from y to that contact. Again the price is >=c/2.

In each case the path avoids r, has interior only in F, and has price >=sqrt(p)/2>T. Different selected components give private paths simultaneously, and the original H labels are used without identification. In particular neither an arbitrary fold's possible cycle nor an invented weighted projection is used as a physical dyadic.

## 5. Charge every exported route to the same global short-cycle packing

Let S consist of the b selected base sites, and H'=H union S. Each selected F is an entire component of G-H': all its real external edges went to H or to its own r, and it contains no other base. The chosen path lies in F except for its ends in H. Apply the shared boundary estimate §2 simultaneously to their union, with the one optimum packing in G-X fixed above. The input path family consists of b paths with disjoint interiors, distinct ends within each path but arbitrary repeated ends across paths. Its returned actual intervals [l_j,u_j], each inside its F with the same endpoints, have
\[
              2l_j-u_j\le-\eta p_j+e_j,\qquad
              \sum e_j\le B(\ell)(h+b+u+b).
\]
Here p_j>T are the *exported* actual prices, and eta>0 is the absolute margin from the shared boundary result. The additional b sites are paid once even though arbitrary incidences meet them. Discard those with e_j>eta T/2; there are at most 2B(ell)(h+2b+u)/(eta T) such paths.

Project the other paths to edges of a multigraph on H alone; the bases in S are not used. There are no loops. A circuit, including two parallel edges, uses each interval independently inside its own component, has distinct true joining labels, and has total upper endpoint at least twice its positive lower endpoint. The lower endpoint is at least four since each of at least two routes has nonempty interior. The sum interval contains a dyadic and physically lifts to one simple cycle. Contradiction. Hence the projection is a forest and has at most h edges (also valid when b=0). We get
\[
              b\le h+\frac{2B(\ell)}{\eta T}(h+2b+u).
\]
For T>=C_1 B(ell), absorb the coefficient of b to obtain (2), and substitute it into (1) to obtain (3). If A_T exceeds twice the constant times h+sum(q_i+d_i), this forces u>=c T A_T/B(ell) genuine distinct short packing members. A large raw-arm parameter cannot now be hidden merely by choosing different restorations in each small comparison.

## 6. Application and remaining gap

The bound is especially relevant to banks extracted from a physical packing in the no-defect branch, where unmarked cubic stars are automatically faithful. It also applies in the stated arbitrary-degree 3-connected comparison with actual full stars. For a fixed short-cycle bank, a family of narrow or highly restricted terminal menus can pay for very long hidden branches only by occupying many different actual short members, not by increasing an ambient logarithm. This complements the nearly-linear price theorem rather than asserting an absolute bound on logical circumference. The signs in (3) count signed sets, not interval width (although q_i<=4(m_i-min_i) is always available).

What is still needed: a universal extraction of enough faithful chambers with small aggregate signed count and small mark/packing budget, or a contradiction to this many short-cycle members under the *same* original optimum. The genuine block ring with its actual 2-edge cuts is not covered. The new Mabel raw-failure charge has not been declared impossible in that case. No unrestricted proof, counterexample, vertex ceiling or fresh Lean closure follows.

The companion controls independently enumerate small 3-connected geometric examples and verify the long-side route construction and dyadic grouping ledger. Synthetic examples may contain dyadic cycles; they test only the connectivity/length claims, not the comparison hypotheses or the full dependent theorem.
