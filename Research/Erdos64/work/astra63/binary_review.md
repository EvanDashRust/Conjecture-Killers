# Binary_poles audit, exact projection clauses and limitations

I found no problem in the written bounded-width proof. In particular the three levels in the all-singleton case do include a split of the opposite grandchild. The descent before the final search for a repeated power uses at most \((T-k)/2+1\le Hn\) steps by first hitting. The one-spare inputs include all coincidences by the indicated pruning.

## Exact cancellations and two-spare tests

Count **one** extra unit on each two-pole terminal menu and each three-pole turn. Thus \(A\) means ordinary lengths plus one, \(S_{ij}\) the turn from i to j plus one. In a singleton gadget every turn is \(\{1\}\). The parent paid menu is
\[
                   A_v=\bigcup_i (A_i+L_{si}+R_{ti}).
\]
The sibling cycle sum is \(A_1+A_2+L_{12}+R_{12}\). Sums of sets mean all independent choices. Assume the two powers on the large-pole scale are P and 2P. Work at fixed depth with every side bounded, so all fixed finite auxiliary constructions below can be compared, and one-large-pole cycles have only these two possible powers.

For any word W consisting of a large pole and some small turns let \(D(W)\) be the subset of \(\{P,2P\}\) attained by its price sum. A serial string G of fixed full ordinary poles may be included, each at its paid price. It can equally be empty.

* \(D(A+S+G)\) is nonempty for every one turn S, by a cyclic join with the indicated port pair. The third port can be bivalent. This also works with a singleton S by using a fresh bivalent. With genuinely distinct ports one can save one or two units by seam identifications where simple.
* If \(p\in D(A_i+L_{si}+G)\) with the gauge cost g used in this witness, then **all** of \(p+R_{ti}-g\) occurs in \(A_v\). Lift with the very L turn used. This is an exact copy of the whole R menu. The analogous assertion holds with left and right exchanged. The use of the side terminal s as a receiving site leaves at most the other contact bivalent.
* For any sibling pair of v, disjoint portions of the physical cycle cannot have equal powers. In particular \(D(A_1+L_{12})\) and \(D(A_2+R_{12})\) are nonempty disjoint sets, likewise interchanging the sides. Each is therefore a single color. The same disjointness applies to arbitrary partitions of all turns in a longer physical cycle, provided each part has one large pole. The partition need not respect cyclic order.
* Combine the last two observations. If u and w are siblings, u has children i, and \(p\in D(A_i+X_{si}+G)\) is witnessed at cost g on the gauge, then
\[
             p\notin D(A_w+L_{12}+R_{12}+Y_{ti}-g).
\]
Here X,Y are the two sides at u and L,R at the parent. In particular for any other serial gauge J, a common color in \(D(A_w+Y_{ti}+J)\) witnessed with cost j would imply \(g+j\notin L_{12}+R_{12}\). Both costs enter with the same sign. In the latter test both sets of colors are nonempty, with unrestricted precision of the copied Y turn.
* Equivalently, fix v above u,w and choose one true descent in u down to a pole Z having a further split. Let U be the full sum of the paid radial turns on that descent up to Z, plus the two parent closure turns \(L_{12}+R_{12}\). For each split branch i at Z and any two full serial gauges G,J, if
\[
                              G+J\subseteq U ,
\]
then \(D(A_{Zi}+X_{si}+G)\) and \(D(A_w+Y_{ti}+J)\) are nonempty and opposite singleton colors. The inclusion forces the orientation for every pair of gauges meeting it. One can include arbitrarily many occurrences of any one fixed full pole in G or J in a fixed-depth test.

Here is a compact formulation of all two-spare clauses without omitting the small alternate cycle. Let X,Y be genuine three-poles. Use \(X_i\) to mean the turn between the other two ports, and likewise Y. Choose any permutation \(\pi\) of their three ports, and use three matching links on the indicated ports. On one link place the long A with two attaching edges, and elsewhere single edges. If A uses port i and \(j,k\) are the two remaining positions, then
\[
     D(A+X_j+Y_{\pi j})\ne\varnothing
     \ \lor\
     D(A+X_k+Y_{\pi k})\ne\varnothing
     \ \lor\
     (X_i+Y_{\pi i})\cap\mathcal D\ne\varnothing .
\]
Indeed a cycle in the comparison either stays in a piece, which is impossible, or uses exactly two links. Each external link is a cut path with private interior. This proves a two-variable clause whenever the last event is false. More generally put short serial full-pole gauges \(J_j,J_k\) on the other links. Add \(J_k\) to the first large word and \(J_j\) to the second, and add both to the tiny test. The long link may be decorated with one further one-spare turn or any full-pole string, which enters both large words. Up to one extra bivalent is allowed in the whole comparison. If a bare short link is instead a direct vertex identification, subtract one from each word using it. For a single identification the simple-graph test is automatic when the other ports are distinct. For two identifications check that no common edge is created. Any new cycle using the identified vertex either lies within a piece or lifts by restoring the zero-cost seam. Any saving at the long-link attachments enters both large words.

An important obstacle to using just these clauses is that the tiny test is often licensed rather than excluded. In particular for two copies of the same three-pole with the same opposite turn the paid tiny sum always contains a dyadic: the bare physical price one suffices for adjacent ports, otherwise add their edge and use T1 with the spare remaining. A common power at cost plus one then doubles. Thus this particular clause need not force either large word.
