# Pair routing, and a physical consequence of a small Hall obstruction

## 1. True lists and exact deficiency

Fix a physical separator S with grouped shores A,B. We use ordered requests \((a,b)\) with \(a\in A,b\in B\). A request can name designated markers in private networks. In the adjustable version a witness has to be a genuine simple cycle with all prescribed independent changes at their actual positions, and every allowed variation within the stated price. At each request e keep the list
\[
                  P(e)=\bigcup_{C\ \text{eligible for }e}
                               \binom{V(C)\cap S}{2}.                  \tag{1}
\]
For a network read the contacts on the common exterior of its variants, using bodies inside the shores. With endpoints only, all contacts of a single qualifying cycle can be used. Two first hits from a yield the more restrictive A list. A pair in (1) need not delimit an A excursion. Taking pairs from the union of the individual contact sets would add false witnesses. We may optimize over separators and groupings **before** fixing these lists, retaining a single underlying cut for a count of h.

Let \(\mathcal D\) be D distinct requests with nonempty lists. For integer \(K\ge0\) the maximum number served at load K per pair is
\[
 Z(K)=\min_{F\subseteq\binom S2}
       \left(K|F|+|\{e:P(e)\not\subseteq F\}|\right).
\]
Apply the bipartite matching and cover theorem after cloning pair vertices K times. Failure to serve L requests gives \(r=|F|\), \(Kr\le L-1\), and at most
\[
                          L-1-Kr                                      \tag{2}
\]
exceptions to **all witnesses confined to F**. Thus at least \(D-L+1+Kr\) demands are confined. Some member of F receives at least \((D-L+1)/r+K\) of them on choosing any one charge apiece. The family requiring that particular pair alone can be empty. A full failure with \(L=D\) need not produce any positive fraction on a small list. With \(L=\lceil cD\rceil,\ 0<c<1\), the confined fraction exceeds \(1-c\). The formulas apply unchanged to separate lists on a physical subcut.

With \(m_{xy}\) the chosen integer loads the proof of [CongestionMoments §2](CongestionMoments.md#2-exact-load-moments-from-the-hall-obstructions) gives simultaneously
\[
 \max\sum_{xy}\min(m_{xy},K)=Z(K),\qquad
 \min\sum_{xy}m_{xy}^2=D+2\sum_{j=1}^{D-1}(D-Z(j)).
\]
In the first equality one common assignment works at all K. The positive-fraction condition at one fixed K requires only the corresponding one value of Z. For any D served demands,
\[
              {h\choose2}\ge \frac{D^2}{\sum m_{xy}^2}.
\]
This gives \(\xi-\nu/2\) when \(D\gtrsim n^{2\xi}\) and the square cost is \(O(Dn^\nu)\). Discarding all demands at pairs above \(2Cn^\nu\) loses at most half under the bound with constant C. Conversely a maximum bound on a positive fraction gives the moment bound on that fraction. With fractional assignment probabilities \(p_{e,f}\), independently rounding each row costs in expectation \(\sum_f(\sum_e p_{e,f})^2+D-\sum_{e,f}p_{e,f}^2\). These arguments count repeated demands only once.

## 2. What large counts imply at one pair

For one actual pair f let \(D_f\) be any set of m assigned requests on two disjoint lists of sizes \(u,v\). With \(a,b\) the numbers of their active ports one has \(ab\ge m\), hence \(\max(a,b)\ge\sqrt m\). Its bipartite matching number is at least \(\lceil m/\max(a,b)\rceil\) by a minimum vertex cover. Distinct endpoints do not supply mutually disjoint physical completions. A cycle of price at most R can carry at most \(\lfloor R^2/4\rfloor\) ordered pairs across the cut. Thus one needs at least \(m/\lfloor R^2/4\rfloor\) different cycles. These bounds give no similar number of prices.

If each of these cycles visits just f on S, all the corresponding A passages and all the B passages may be recombined. For adjustable witnesses record the largest cost of a prescribed collection of variants of each passage. At a common cap R, split the witnessed requests at a median of the A costs. The lower half supplies A passages no dearer than the median, and the upper half supplies B passages no dearer than its complement in R. They give a genuine complete product at the same cap, even if the original incidence graph had holes. There are at least \(m/(2b)\) different A markers in the first list and \(m/(2a)\) B markers in the second. At the unrestricted price all a and b work. The bound from a median makes no statement about enormous products at a star of the demand graph.

There is also a count of **different routes** for each one side without any independence between requests. Group the indicated accessible networks by picking one real witness per network and collecting the distinct sets J of marked networks visited by those passages. For each J retain one such passage. When dropping the cap, all the members of J can be replaced simultaneously on that passage. Open sets are disjoint and nonadjacent, exterior contacts can repeat at an actual joint. None of the replacements changes the visited set. This gives \(2^{k|J|}\) different passages at each J, with a full interval of width \(k|J|\) there. Summing gives at least \(2^k a\) passages for a accessible markers since \(2^{k j}\ge 2^k j\) for \(j\ge1\). This uses private supports with k independent binary changes, no extra mark inside the supports and the two passage ends outside. With a price cap one must pay the changed price for **all** the replaced positions. In particular the count cannot be put back at the old cap for free.

**Extra contacts.** Under (1) the S sites on any cycle of a confined request span a clique in F. Triangle-free F, including one pair, a star, and any bipartite set of partners, forces exactly two contacts on every such cycle. More generally the number of S visits is at most \(\omega(F)\le(1+\sqrt{1+8r})/2\). Every edge outside the triangles of F can be charged only by two-contact cycles of confined requests. Within triangles one has genuine additional excursions. Splitting a cycle at all its S visits gives an ordered list of internally disjoint open portions in whole components, allowing consecutive S sites. Changes within one portion must avoid the other portions **of that cycle**. The complete-products argument in the preceding paragraph needs two-contact cycles or a separate disjointness certificate. The clique assertion would fail for first exits alone.

## 3. Concentrated pairs isolate actual one-joint regions

The next reduction is physical and uses **all prices**, with a controlled extension to some short lists below. Take a physical label set T of t sites with two different full components U,V of \(H-T\), as in [SaturatedPairGeometry](SaturatedPairGeometry.md). Choose nonempty lists of markers on each side, of sizes \(a,b\). A marker is one site, or a private network admitting the required changes on visiting it. In the latter case its exterior contacts may belong to T. Use disjoint nonadjacent open supports. Use any demand lists containing **all** common proper pairs for each request, one passage on each side, including the variants at the two markers. Broad lists at a larger separator \(S\supseteq T\) work too, if the requests are across that cut. The markers need not be all sites.

Suppose at least \(\eta ab\) requests have their common proper pairs confined to a graph F on T of r edges, where \(0<\eta\le1\). When using an old Hall certificate intersect its pair set with \(\binom T2\) and check the density on this **particular** rectangle. There is at least one common pair per request by the two partitions argument. For any positive integer k put
\[
               H_k=\{x:\deg_F x>k\},\qquad |H_k|\le 2r/(k+1).
\]
If \(t-|H_k|>2k\), at least one of the following holds.

* On U at least \(\eta a/2\) markers have **no passage** through them with both ends in \(T-H_k\).
* On V at least \(\eta b/2\) markers have no passage through them with both ends in \(T-C\), for **one common set** \(C\) of at most \(2k\) labels.

Indeed if the first conclusion fails, some U marker with a nontrivial partition on \(T-H_k\) has at least \(\eta b/2\) confined partners. Use [the through-site partitions](SaturatedPairGeometry.md#2-the-actual-pair-that-carries-mass-on-both-sides). The complete multipartite graph of the U marker on \(T-H_k\) has a site of degree at least \((t-|H_k|)/2>k\). Choose one of its edges ij outside F. Every confined partner has i,j in the same part of its partition, since otherwise ij would work on both sides. For **every** label \(w\notin C=N_F(i)\cup N_F(j)\), w is separated from i or j in the U partition. Hence w belongs to that same V part, as the separating pair is outside F. This proves the second assertion. With \(k=\lceil\sqrt r\rceil\), either \(t\le4\lceil\sqrt r\rceil\) or one common set of at most \(2\lceil\sqrt r\rceil\) labels suffices on a positive fraction. This handles dense pair graphs, sparse high-degree graphs and overlapping lists by the same argument. The asymmetric parameter k can be chosen after seeing F.

**Physical meaning.** On the resulting side W let C be the exceptional labels and \(I=T-C\), with \(|I|\ge2\). In W take the union K of all simple proper passages between different I labels, omitting the labels themselves. Every ordinary foot of every I label belongs to K. The union is connected. Indeed the route between any two feet of different labels is included, and every foot can be linked to a foot of another label. Every component Z of \(W-K\) has exactly one neighbor \(z_Z\) in K. If it had two, those two would have disjoint approaches inside K to distinct I labels. To check the latter assertion, add the incidence edges to the labels and use a two-source Menger test. No one vertex kills all approaches from both sites, since either surviving site has two different directions to the labels. Reversing the approaches and joining across Z would enlarge K. Connectivity of W gives the other inequality. Thus
\[
                  N_H(Z)\subseteq C\cup\{z_Z\},\qquad
                  z_Z\in N_H(Z),\quad N_H(Z)\cap C\ne\varnothing .       \tag{3}
\]
The last condition uses 2-connectivity. All the indicated markers lie off K. For a network, one may use as marker an open site and count it as one physical site. A through passage meeting another site in the same support can be rerouted through the marker if the chosen marker is on a real traversal. This keeps the whole open support off K. Distinct components Z are disjoint and are true full tests with all incidences retained. Each augmented test has strict order since another full side is missing. At most one open component can contain q.

For one label \(C=\{x\}\), (3) is a genuine two-contact pocket at \(x,z_Z\). For more labels it is a receiver with a single further joint. At bounded maximum degree \(\Delta\) there are at most \(\Delta |C|\) such pieces. With no degree restriction there are at most \(3(|C|+\#\{z_Z\})\) by the deletion weight. The joint names may all be different. In particular no arbitrary-degree volume estimate follows by treating them as one joint.

## 4. The single-edge and star extremes

For a *single* confined pair xy and \(t\ge3\), the two nontrivial partitions at a request must isolate opposite singletons x and y. Indeed on deleting x the two restrictions cannot both be nontrivial since their cuts would share another pair. The one that becomes trivial is exactly the split isolating x. Apply the same argument to y. A partition cannot isolate both x and y when \(t\ge3\). Thus one orientation occurs for at least half the confined requests, yielding actual pockets behind x on one side and y on the other as in (3). If F is any star at x, one of the partitions at every confined request isolates x, by the same restriction. At least one side has at least \(\eta/2\) of its list in true x pockets. At \(t=2\) the original two full components already have just that pair. None of these conclusions needs a bound on the degree of the common hub.

For the extension to price caps it suffices that every nonedge ij used in §3, when attainable at both markers, admits **one** pair of compatible realizations at the cap. In particular this holds if the sum of the two worst required prices over all proper common pairs in question is within R, or if all cycles qualify. The guarded path input gives the latter at \(r_{\rm radius}>1-\delta\), and the unguarded choice \(R=n\) always works. At smaller radii the cap may exclude ij even though the through-site partitions separate it. The clique and two-contact tests of §2 still apply.

## 5. The missing magnitude

The reduction can force a small set of actual labels and private pockets **from failures of routing on a full rectangle**. There need not be such a rectangle of the required density at every original split. Furthermore if essentially all \(\binom t2\) pairs are saturated, the small-label alternative merely recognizes \(t=O(\sqrt r)\). It would be circular to use smallness of r relative to \(n^{2\xi-\nu}\) as smallness relative to \(t^2\). The quantitative target still requires an independent cost for traffic at the allowed labels. See the [ceiling calculation](CeilingImplication.md).
