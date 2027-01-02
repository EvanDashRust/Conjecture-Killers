# Packing at a circumference scale using short external returns

2 January 2027 UTC. **Conditional geometric price bound.** Remove the root-to-mark maximum assumption from the unlabeled [RemoteBlock](RemoteBlock.md) test when actual short exterior paths are available. This uses [LongPathSurplus](LongPathSurplus.md), the unlabeled case of RemoteBlock, and the geometric torso argument below. The proof tolerates an arbitrary number of other damaged sites.

## 1. Theorem

Let B be a finite simple 2-connected graph of order strictly below N in a common dyadic-free host. Fix \(K\ge1\), \(\lambda>0\), and take D sufficiently large depending on these parameters and the named inputs. Assume

* the circumference of B is at most \(KD\) and z sites have degree below three in B,
* a set Y has pairwise B distances at least \(\lambda D\),
* there is a fixed \(r\in Y\) and from each other \(y\in Y\) a genuine y,r path of length at most \(KD\) internally disjoint from B using no B edge.

Then
\[
                         \boxed{ |Y|\ll_{K,\lambda}1+z/D. }      \tag{1}
\]
The returns need not be disjoint from one another. The same r works throughout. The first and last portions of a long path can be hidden deep inside different sides of a separating pair. We bound the **ending** portion using the actual return to r.

## 2. A minimal side carrying many losses

Keep a current 2-connected subgraph Q of B, initially B, with a fixed actual root edge incident to r, and the marks not yet set aside. The old returns still work. Distances have not decreased. In this step use the current low count \(z_Q\) and the threshold
\[
                             L=\lceil(4K+10)D\rceil .
\]
A side means one component after deleting a separating pair, with another component remaining. Both terminals of the pair see the side by 2-connectivity. Use only sides whose open vertices miss both endpoints of the fixed root edge. If there is such a side containing at least L low sites **of Q**, choose an inclusion-minimal one. Write U for its actual graph with contacts a,b, retaining edges touching the open side. Adjoin the formal edge ab only for topology. If no such side exists, use the entire Q as U, with a,b the ends of its root edge, \(a=r\). In either case call the resulting 2-connected graph J. For a proper side, 2-connectivity follows by projecting connections after one deletion. Every J cycle lifts to Q, replacing a formal edge by an actual outside transit. Its length is at most \(KD\).

In a proper U all ordinary sites lie on simple a,b paths, since in J each lies on a common cycle with ab. The same through property holds in the whole case. The a,b maximum in actual U is at most \(KD\) by closing through another side, or by the root edge for the whole case. Only the two contacts of a proper U can lose ordinary incidences. Put \(z_U\) equal to its full low count.

We prove that all simple a-to-y paths in U for internal marks y have price \(O_K(D)\). A mark at a or b can be counted separately.

## 3. Bound the terminal tail in every smaller side

Let W be any side of Q contained in the open chosen side and strictly smaller, avoiding a,b, or in the whole case any side missing the two roots. It contains fewer than L current low sites. Let f,g be its contacts and suppose \(y\in W\) is marked. They may include r among the contacts, but r is not internal. Give W its real incident edges and its two contacts, dropping any edge between them. Its circumference is at most \(KD\), its low count at most \(L+2\).

From r take a Q path to W stopped at its first contact f, interchanging the contact names if needed. It costs at most \(KD\), since any two Q sites lie on a common cycle. It misses the open W, and no edge of the W test has been used. The original y,r return followed by that path gives a true exterior of cost at most \(2KD\) to f. The return's open sites are outside the whole B. When r is a contact the Q path is trivial. Applying LongPathSurplus (2) gives
\[
                          P_W(y,f)\ll_K D .
\]
For the other contact, \(P_W(f,g)\le KD\) by closure through the outside. In a connected physical graph the maximum simple path lengths satisfy the triangle inequality by a first approach to any path from a third site, followed separately by its two directions. Thus \(P_W(y,g)\ll_K D\) too. These are bounds on **all** paths in the two-contact test, allowing a visit to the opposite contact.

## 4. Price cap to an internal mark

Fix any simple a,y path P in U. Starting with J, at a separation of order two remove any component avoiding all of a,b,y, adding its missing pair edge if necessary. Keep the graph simple and keep the real portion of P as the expansion at a used link even when a parallel link was already present. The a,b edge remains available. Each removed component has both contacts. Its removal preserves 2-connectivity by projection, and P projects simply since both ends are retained. The order decreases strictly.

Every final simple cycle lifts back with all its used P sections retained. At each step in reverse, a suppressed link can use the designated section through the deleted component without meeting any other open support. For a formal ab link use a genuine outside transit unless a designated P section was chosen instead. Thus assigning the physical section length to each projected P edge and zero to other edges, every cycle has weight at most \(KD\). Each projected edge individually has weight at most \(KD\).

Here are details of the small-side qualification for this suppression, as in [Archimedes EntranceDetour §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f5e579e5c853e8058be723631390a83ea6793ed/Research/Erdos64/work/archimedes/EntranceDetour.md). At a separating pair in the final graph, a component missing a,b belongs to a component of the original Q minus that pair with precisely the same **surviving** sites. Indeed paths avoiding the pair project to walks avoiding the pair, including the initial outside projection to ab, and surviving links have lifts avoiding every other surviving site. Another component remains. For a proper U the indicated open component cannot leave the original side without visiting a or b. It is strictly smaller since equality would require the deleted pair to be a,b, and the original open side was connected, hence projects connected after deleting a,b. In the whole case it misses the original roots. Thus every such expanded side satisfies §3. By termination it contains y.

In the original P consider the suffix from the contact just before its first open hit of such a side. This suffix stays in the **closed** side with its two contacts. Indeed to visit another open component and return would require a third contact or repetition. The suffix can run from the open side to the other contact and immediately back inside, visiting that contact just once. In particular the open hits need not be consecutive. Every suffix edge touches the open side, since an edge between the two contacts after entry would repeat the first one. By §3 the entire suffix has price at most \(C_KD\) with a fixed coefficient. Hence the surviving vertices of P with original coordinates strictly less than \(|P|-C_KD\) cannot be separated from one another by deleting two sites of the final graph. Here \(|P|\) counts edges. Any separating pair would leave a component missing the surviving root clique and containing such a vertex. If both roots were deleted, all remaining components would have to contain y, which is impossible at a separation.

The consecutive projected path on that initial list has cost at most \(5KD/2\) when it has at least four vertices. Indeed suppress sides missing the surviving list until the torso is 3-connected. At most two vertices of the list can be deleted in testing a separation, all others remain together, and a side missing the whole list can be suppressed without replacing a list edge. Projection preserves this property. Apply [Locke's path-cover theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) as in the cited torso proof. Ten simple cycles cover every listed edge at least four times, and each lifts with weight at most \(KD\). For at most three vertices use the individual edge bound twice. At most one more projected edge crosses the cutoff and costs at most \(KD\). The rest costs at most \(C_KD\) by original coordinates. This proves the promised \(O_K(D)\) bound, also if the initial list was empty.

## 5. Pay for the marks in U and shorten one actual side

Within U use the single bounded-height test of [MarkedSpread §§3–4](MarkedSpread.md#3-near-the-entries-of-the-blocks), with root a. For clarity, all marks are \(\lambda D\)-separated in U, and §4 gives the full price cap from a. Its block tree is a single chain from a to b, by through coverage. Marks within \(\lambda D/4\) of their block entries are bounded in number by putting the entries in order on an a,b geodesic of length at most \(KD\). For the others in one block add the entry as one more separated point. Each simple entry-to-mark path extends back to a. RemoteBlock with no labels therefore pays their number times D by the low count in that block. Over used blocks the extra low count is at most two per block for its two ends, absorbed since each used block has a far mark. This gives
\[
                     |Y_{\rm current}\cap V(U)|
                                       \ll_{K,\lambda} 1+z_U/D. \tag{2}
\]
The only analytic input of the single-test argument itself is RemoteBlock. No use of MarkedSpread's coarse cuts is necessary in this theorem.

If U is Q stop. Otherwise set aside only the marks in its open side. Let j be the number of current low sites there. Replace that side by one of its actual simple a,b paths retaining just those edges in place of the side. This remains a subgraph of Q, with the original root edge. Another outside a,b path remains. The graph stays 2-connected by the projection to the pair link and its genuine subdivision, also if a direct edge was already present. With j at least L, the new low count is at most
\[
                         z_Q-j+KD+2\le z_Q-j/2 .
\]
Indeed the path costs at most \(KD\), and a,b can lose at most two additional low **sites**. The entire open-side mark charge was \(O_{K,\lambda}(1+(j+2)/D)=O_{K,\lambda}(j/D)\), even if some marked sites lie on the kept path. No marked site set aside is counted a second time. Repeat with current degrees. The summed j values are at most \(2z\); the final whole-graph charge proves (1).

## Scope

The external paths are essential to the use of LongPathSurplus on a small side. A path to r inside another part of the **original** B could run through that side and would not have the same guarantee. The retained replacements only delete edges and vertices from B. No formal edge is used in a signed interval or an original-minimum comparison.
