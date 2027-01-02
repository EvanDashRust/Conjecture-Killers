# A simultaneous test for expensive links inside one obstructed opening

2 January 2027 UTC. This combines [the low-price rigid reduction](radial_affordable_rigid.md), [marked return packing](radial_affordable_ears.md), [separated moving deletions](radial_moving_hubs.md), [the sparse alternative](radial_affordable_sparse.md), [the two-rail count](radial_affordable_labels.md) and [the two placements at low cost](../../astra63/arm_complements.md). The order descent is through private **physical** open sets. It can restart many times at a prescribed small exponent loss.

## 1. Result

Use the setting of [the rigid reduction §1](radial_affordable_rigid.md#1-statement), at bounded original low count, with \(D\ge n^a\) and \(k=n^{o(1)}\). Its hypothesis is a connected open set of strict order with its two true exterior contacts, full open stars and an actual bypass, of maximum price at least D but having no integer interval of width k through D. Require the inputs of the notes above, in particular the moving deletion bound at some fixed \(q>2\) and \(r,R=n^{o(1)}\), where R includes the cheap slot price and r the protected interval threshold. The conclusion is asymptotic, and the constants depend on these inputs.

Fix \(0<\xi<1/4\). Put
\[
         J=\lceil8/a\rceil+10,\qquad
         0<\eta<\min(1/20,\xi/(4J)),\qquad
                              0<\beta<\eta/10.
\]
All sufficiently large tests have a descendant physical occurrence at a scale
\[
                D^{1-\xi}\le d\le D,\qquad
                 m\asymp d^{1-\beta},\qquad t=\lceil d^\beta\rceil .
\]
Use the exposed rigid skeleton there and its cheap logical path P of length m. At least one of the following holds.

1. **Two-site tests.** There are at least \(m d^{-5\beta-o(1)}\) disjoint connected physical subgraphs, each with at most \(d^{3\beta+o(1)}\) edges. Deleting two of each subgraph's own sites in X leaves two surviving sites on it connected at distance at least \(d^{1-9\beta-o(1)}\). Consequently
\[
                              n\ge m d^{q-(9q+5)\beta-o(1)} .
\]
2. **One-site tests.** There are \(\Omega(m)\) disjoint connected physical subgraphs with at most \(d^{o(1)}\) edges each. Deleting one of its own sites in X at each test leaves two surviving sites on it connected at distance at least \(d^{\beta-o(1)}\). Thus
\[
                              n\ge m d^{q\beta-o(1)} .
\]
3. **Actual private arms.** There are \(\Omega(m)\) different starts on P with arms to a set Q of at most \(m d^{-\beta+o(1)}\) true labels. Each arm uses at most t logical edges and at least one nonbare link. Each is private except for its final label, even with arbitrary independent true through options at all its links. With P expanded at minima all the open arm portions miss it. The entire menu \(A_i\) of the chosen logical route to its label, using genuine options on each link, obeys the following together.

   * It contains two unit-separated prices at most \(tR\). Every one of its nonbare links has maximum below \(d^{1-\eta}\). Consequently \(\max A_i\le t d^{1-\eta}=o(m)\).
   * No integer interval in \(A_i\) has width k. Every price there extends with common fixed flanks to a terminal price in the current physical test at cost below d. This extension is individual to the arm.
   * At most \(O(k\ln(2k))\) of its prices have a partner in the same arm giving a power of two, including two. At most \(O(1)\) of its prices have such a partner with **both** prices at most \(d^{\beta/2}\).
   * The starts can be partitioned into \(O(k\ln(2k))\) lists with a strictly increasing integral coordinate \(s_i\) in a range of size \(O(m)\) on each list. Within a list, for every \(i<j\) and all \(a_i\in A_i,\ a_j\in A_j\), the price
\[
                             s_j-s_i+a_i+a_j
\]
     occurs on a single simple physical cycle.

From the last alternative there is a list with at least \(m^{1-o(1)}\) starts on **one** coordinate range, but a positive fraction of m on one list has not been shown. The second volume bound can be weaker than the existing disjoint-path estimate at the initial scale. Its extra conclusion is about **where** a new angular obstruction occurs, at many disjoint small supports.

## 2. At one current scale

Start at \(d_0=D\). At each call the current test satisfies the initial denial, with \(d=d_j\) in place of D and the same k. Apply the rigid reduction with exponent loss \(\beta\), taking \(U=\lfloor d/(4R)\rfloor\). It gives the indicated P with \(m\asymp d^{1-\beta}\) and fewer than k nonbare links on every terminal path through U. In particular \(m+(2k+2)t\le U\). The exterior flanks exposing this rigid opening cost \(o(d)\).

Take a largest vertex-disjoint packing of marked P ears of price at most t, marking all nonbare links. If its size is at least \(m d^{-2\beta}\), apply [the marked packing theorem](radial_affordable_ears.md#1-statement-on-the-unweighted-skeleton) with \(l=\lceil d^{3\beta}\rceil\). There
\[
                   Z=d^{3\beta+o(1)},\qquad
                   \Lambda=d^{1-9\beta-o(1)}\gg Z.
\]
The error \(O(k^3(m/l+k)\ln(2m))\) is \(o(m d^{-2\beta})\). The uncovered term in the packing theorem therefore gives the stated number of disjoint two-site failures. Their physical sizes, true long distances and the lower bound on n follow by [the actual lifts](radial_affordable_ears.md#5-actual-returns-on-the-exposed-skeleton) and [the simultaneous charge](radial_moving_hubs.md#1-the-count), since \(Z R\ln(2n)=o(\Lambda)\).

Otherwise take Q to contain all sites of the packing, the two marker ends and both ends of every nonbare link on P. It has size at most
\[
                           (t+1)m d^{-2\beta}+2+2k
                                \le m d^{-\beta+o(1)} .
\]
Use [the sparse theorem](radial_affordable_sparse.md#1-setup-and-conclusion). If the single-site failures supply at least half its outcomes, we have the second case, by (2) there. Otherwise there are \(\Omega(m)\) private arms. Retain the lists of [the common count](radial_affordable_labels.md), also discarding off-P labels with just one arm. This costs \(O(k|Q|)=o(m)\). The whole original family can still be used for choosing one closing companion. Write M for the physical length of P at minima, so
\[
                             m\le M\le m+kR=m+o(m).
\]
Each individual price on a retained arm extends to the current test with outside cost at most \(M+tR+o(d)\). The same is true of **every link** on that arm with cost at most \(M+2tR+o(d)=o(d)\), by [the actual continuation argument](radial_affordable_labels.md#4-which-arm-prices-extend-to-a-short-terminal-path).

## 3. Either descend or price the entire arm

If at least half of the retained arms have some link of maximum at least \(d^{1-\eta}\), take one such link on each. Keep a connected open part between the poles attaining that maximum. In particular its upper price is not a direct edge. These open parts are disjoint and contained in the present open test. A link's poles may include a current terminal, but neither terminal lies internally in a link. The open part has full stars and sees exactly its two poles. The inherited strict order and actual bypass are as in [the slot convention](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece).

Choose a smallest such part as the next test. Its open order is at most \(O(1/m)\) times the current open order. At the next scale
\[
                            d_{j+1}=\lfloor d_j^{\,1-\eta}\rfloor
\]
this part has sufficient maximum and still has no interval of width k through \(d_{j+1}\). Otherwise the entire interval, lifted using one fixed outside choice of cost \(o(d_j)\), contradicts the current test. No true price above the cap has been used to infer that contradiction.

At each of the first J transitions the scale is at least \(D^{1-\xi}\) for large D, since \((1-\eta)^J\ge1-J\eta>1-\xi/4\) and there are just J floors. Hence \(m\ge n^{a/2}\) eventually in these calls, and the open order drops by a factor at least \(n^{a/3}\). Starting at order at most n we cannot make J transitions. The reduction and its constants throughout can use the same lower scale exponent \(a(1-\xi)\).

At a call with fewer than half costly arms keep the rest. Every arm has total maximum at most \(t d^{1-\eta}=o(m)\), so its exterior extension is through d even at its largest price. This proves the interval restriction on the whole arm. The retained lists and their coordinates are exactly the single-label and reversed-label lists of [the two-rail count](radial_affordable_labels.md#2-off-p-labels). Use its image bound at \(B=m\) and discard at most a quarter of this family to obtain the \(O(k\ln(2k))\) bound separately for each remaining arm.

For the bounded count take the bare arcs of P remaining after removal of the sites of Q. No nonbare link of P survives because both its ends belong to Q. There are at most \(1+|Q|\) arcs on at most \(m+1\) sites altogether, including possible isolated starts. The actual labels Q are off these arcs. At \(B=\lfloor d^{\beta/2}\rfloor\) the [two-placement inequality](../../astra63/arm_complements.md#the-two-placements) drops \(O(B|Q|)=o(m)\) starts and bounds the **sum** of numbers of complementary prices with both terms at most B by \(O(m+B(1+|Q|))=O(m)\). This gives the last claimed price count after another constant-factor loss. It uses only real paths and a projection at each fixed power. None of these last thinnings changes any arm's available support.

The theorem does not prove that all links in an arbitrary opening have small maxima. It only controls the links of one simultaneously retained private list at a selected descendant, in the last case. Nor does the two-rail representation permit a traversal using more than two arms of a repeated owner.

## Finite controls

[The regression script](radial_sparse_check.py) and its [receipt](radial_sparse_check.txt) test single-deletion repairs, private stopped residual traces including reversals, median hitting-edge cells, repeated and reversed label lifts, certified price images and exponent margins. These synthetic fixtures need not satisfy the dyadic exclusion. They check the indicated finite operations.
