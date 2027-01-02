# Actual powered arms at unblocked hanging joints

2 January 2027 UTC. This records the exact consequences of the blocker argument at a joint. It distinguishes a pole set used **only** for the power comparison from the final labels at which the prices can be used. All arms below are in physical edges.

## 1. Absorbing all incident branches at one site

Take the original 2-connected one-defect minimum H, a set S of s exterior sites, and a connected induced subgraph F off S. Assume every omitted incidence of F goes to S except possibly at sites in a declared set Z. Fix p,q in F with a through path containing a third site. In \(F+pq\) take the block Y containing the closing edge, dropping the edge again if formal. The components off this through block have only one attachment each in F. For a joint \(v\in Y\) let \(D_v\) be the **union** of all components attached just at v. We use only joints with nonempty \(D_v\). These sets are disjoint for different v.

Take the maximal packing of [PowerBlockers §2](PowerBlockers.md#2-one-simultaneous-packing) using F as the permitted interior. Ignore joints with \(D_v\cup\{v\}\) meeting J, Z or the original possible defect. This costs at most \(|J|+|Z|+1\) joints. Suppose \(|D_v|+2<|H|\), as holds, for example, when \(|Y|\ge3\) and \(s\ge1\). A remaining component of \(D_v\) sees S, since its only other joint in H is v.

Form a graph on \(D_v\cup\{v,h\}\) with h new. Keep all edges meeting \(D_v\), merging S to h on these edges only. There is no edge vh in the test. Each site of \(D_v\) has at most one S neighbor since price two was packed, and hence retains degree at least three. A dyadic using h in this graph either lifts at one real S site or gives an unblocked S-to-S path between different sites. The latter can pass through v, which is why v must also be unblocked. Both are impossible. A dyadic avoiding h was already in H.

Both terminal degrees in this graph are one or two. If one were at least three, the other would be the only possible deficient vertex. If a leaf, prune it, leaving only its neighbor possibly bivalent and the former high terminal unchanged. This would give a smaller admissible graph. Consequently there are at most two components in \(D_v\), and at most **two actual labels** among the S incidences of the entire union. All simple v,h paths open to real paths from v to one of those labels, with no internal S or Y visit. Use \(A_v\) for their complete price set. Different components or choices are not paid as separate simultaneous passages at v.

Identifying v and h in this test produces either a duplicate, hence an actual arm of price two, or a smaller simple graph with only one possible bivalent. In the second case a dyadic must use the new site. Its two incidences cannot both belong to the same former terminal, so it gives a real arm of that power price. Thus
\[
                         A_v\cap\{2,4,8,\ldots\}\ne\varnothing.      \tag{1}
\]
All these conclusions are simultaneous at the remaining joints. In particular choices made at different joints use disjoint open supports. Their actual S ends can agree.

## 2. Price alternatives

If \(b_v=\max A_v\), the [linear terminal input of Astra](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/linear_terminal_unbounded.md#1-statement) gives
\[
                         b_v\ll |A_v|+2
\]
at the strict order just proved. At least half the distinct prices occur at **one fixed actual** S label, by §1. The same label need not receive the power in (1). This step is conditional on that linear input. The two-label conclusion and (1) are finite.

There is also an elementary fallback. Each open component of the merged two-terminal test is on the through core, since in its block chain any hanging side not seeing either terminal would have a single joint already in H. More directly every remaining piece of that component after an internal deletion reaches v or S by 2-connectivity of H. Thus completing by vh makes the test 2-connected. It has no internal bivalent, and so the count of Vivian 833 in [ComponentPrices §2](ComponentPrices.md#2-a-bound-on-the-maximum-with-a-charge-for-every-additional-label) gives \(b_v\le40 |A_v|^3\). One may apply its powered-ear proof directly in the folded test, since it is dyadic-free of strict order and all its open stars are full. No route through two restored S contacts is counted.

For instance in the actual K construction of [CoreProduct](CoreProduct.md), take F induced on one side's selected entire components and its K portion, with S the unused K sites and Z covering the retained K sites. At any surviving joint v in a selected component C the entire hanging union lies in C. A p,q passage through v gives a proper subpassage between two used K sites through v, consecutive visits to K on that path. Fix either part from v to one of these two sites. It extends every arm toward a fixed S label by the same amount, with disjoint open sites. Thus C has a true pair carrying at least \(|A_v|/2\) prices. One endpoint was a used K site and the other was omitted. This is an explicit alternative to asserting such prices in the **previous** p,q family.

## 3. Every path sees a separated price list

For each remaining joint v fix a power \(b(v)\in A_v\). On any simple path P in \(Y-J\) write i for its edge coordinates. No two different such joints on P can have equal values of \(i+b(v_i)\). For equality at \(i<j\) gives \(j-i=b(v_i)-b(v_j)\), and the two arms together with their intervening P part have price \(2b(v_i)\). Equal S labels give a dyadic cycle; different ones violate maximality of the packing. The same argument from the other end gives injectivity of \(i-b(v_i)\). There is no restriction on the orientation of the corresponding P section relative to the actual p,q orders.

In fact at **every** bound L the sites on an M-edge section with \(b(v)\le L\) number at most \((M+4L+1)/2\), using the [two-placement argument of Astra](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/arm_complements.md#the-two-placements). At the least power \(D>2L\) use \(i+b(v_i),i+D-b(v_i)\) with coordinates from zero. Each list is injective by the preceding argument, and a cross collision gives exactly a price-D conflict. Both placements are between 0 and \(M+4L\). These positions are only accounting records.

If t joints on P use the **same physical label h**, split at a median of their positions w. The left and right lists each give at least \(\lfloor(t-1)/2\rfloor\) different w,h prices on opposite supports. Indeed they have respective prices \(w-i+b(v_i)\) and \(j-w+b(v_j)\). Each list is injective, the corresponding P portions are separated at w, and the arms are private off h. Every left-right pairing gives a genuine simple cycle. A large number of joints somewhere in a connected support need not give this many on one path.

## 4. Simultaneous implication and gap

In the low-count alternative at the end of PowerBlockers, take the pre-trim induced side F, and pay retained K sites in Z and the other K sites in S. The joint count is \(n^{1-o(1)}\), and the discarded list in §1 is \(O(n^{1-\epsilon})\) at some fixed positive \(\epsilon\) by the packing estimate. Thus \(n^{1-o(1)}\) different joints admit this test. By disjointness of the actual hanging sets, for any fixed \(\gamma>0\) all but \(O(n^{1-\gamma})\) of them have arms of maximum below \(2n^\gamma\). The actual landing labels may repeat, and their number is bounded by \(|K|\).

There is no conclusion here that a joint behaves like a clean bivalent. Formula (1) supplies an arm of length **at least two**, whereas the shifted distance \(2^j-2\) uses a single edge at each end. The arithmetic condition for two arbitrary joints is the absence of an actual path price \(2^j-b(v)-b(w)\) off J. The change of target depends on both joints.
