# A finite clock also bounds the exceptional true prices

Use [the bounded-gap singleton setup](bounded_gap_singleton.md) in its second case. Let M be the largest logical circumference of **any opened atom of this derivation**. This maximum is taken over all descendants as well as the root. Every atom is rigid. Let W be an integer upper bound, at least one, on the widths of the qualifying intervals of the nonbare slots at those openings. For fixed R and a licensed uniform charged margin \(\gamma>0\), one can take
\[
                   W=\lceil400R(1+\gamma)M/\gamma\rceil .
\]
In every constituent use its actual simple terminal lengths, counting real edges. The conclusion is
\[
      \max L(X)=O_{R,\gamma}(M^6\log(2M)).                      \tag{1}
\]
In particular it bounds **every true maximum**, including the exceptions in the independent-sum estimate of the cited note. All terms used by this proof are real members of the actual derivation. The argument gives an explicit bound once W is specified and has a version needing no numerical value of the multiplicative margin. It does not bound M.

## A low realization on every slot

At each immediate child Q choose a qualifying interval \([\ell_Q,2\ell_Q+1]\) in \(2+L(Q)\). Use raw baseline \(\ell_Q-2\) in its parent slot. At a nonbare slot with k children and c ordinary joins our baseline is
\[
                  \lambda_g=c+\sum_{Q\ {\rm in}\ g}(\ell_Q-2).
\]
Its available excess is at least \(3k-c\ge1\). Thus \(\lambda_g+1\le W\), and the number of children and every individual raw baseline in that slot are at most W. Every child permits a unit increase at its baseline. Bare edges cost one. This convention chooses low costs in all slots at each atom separately. It does not impose that choices at different levels occur together, except on the disjoint supports specified below.

Let T bound the baseline cost of every logical terminal route and every simple logical circuit at every node. One may use \(T=M^2W\). Indeed in any 2-connected graph of circumference at most M, a simple path has at most \(M^2\) edges. Its ends lie on a cycle, so a shortest path between them has at most M edges. Between successive hits of this shortest path on the original path, the corresponding subarc of the original has at most M edges, by a common edge or a simple cycle. Summing these index displacements proves the assertion.

For the sharper T use the functions in bounded_gap_singleton. Put
\[
   j_0=M^2+M+2W+3,\qquad
   T=\left\lceil\frac{(1+\gamma)j_0+2}{\gamma}
                       +W q_R(j_0)\right\rceil .
\]
One may use the smaller of the two bounds. Indeed apply the independent-sum estimate of that note directly on each root terminal route or any circuit. For a terminal route **in a proper child** close the whole parent slot containing it on a simple logical circuit of the parent. Leave every other slot of that circuit intact. Within the containing slot count the raw sibling bodies separately and each ordinary join as a bare edge. The sum of their counts is at most \(2W+1\), since the slot contains at most W children. Within the chosen child use the requested route, with one term per slot. There are at most \(j_0\) terms in all. They have the required R-bounded gaps; the raw siblings contain intervals of excess at least three and obey the charged margin with room to spare. Every unexceptional term is paid at its true maximum by (2) of that note, and each exceptional term needs only its baseline at most W. This proves the displayed T. In particular \(T=O_{R,\gamma}(M^2)\). A small terminal excess bound has **not** been assumed for an arbitrary proper child.

## Low advances with two compatible caps

For each descent from a body to one specified immediate child, choose an advance \(u_i\), meaning the total of the two outer flanks of a route through that child. It excludes the chosen child's internal price. Require
\[
           1\le u_i\le T,\qquad
           u_i+\delta_i\text{ also possible},\quad
           \delta_i\in\{1,2\}.                                 \tag{2}
\]
Here and below both terminal orientations of a child give the same menu.

To check these choices write e for the atom's marker and g for the slot containing the child. If it has a sibling, use a logical route through g and vary the sibling at the low baseline. If a different nonbare slot is on some such route, take that route and vary this slot. In both cases take all other prices at the chosen baselines. Otherwise every nonbare slot different from g has no cycle with e,g on the capped skeleton. By the [three-edge criterion](zigzag_choices.md#the-branching-nodes-at-a-fixed-count), each such slot forms a cut with e,g, also in the common-vertex case since the marker end has degree three. Hence each is a bridge after deleting e and g. No cycle of the skeleton minus e,g can use one of these slots; in particular it has no square or octagon, since surviving cycles use real bare edges. If e,g are disjoint use [the two-mark step](two_mark_step.md), so two cycles through e,g differ by one or two. If they meet at v, use [the fixed-pair step](fixed_two_spare_step.md) in the 2-connected capped skeleton minus v, on the other two ends. There is at most one further bivalent from deleting the third edge at v. The graph minus v has no square for the same reason. Adding back the two marked edges now gives the required cycles. In either case the used slots other than g are bare. The two advances differ by one or two and we use the smaller. In all cases the opening is simple, so a route through g also has some other edge. The chosen reference is a baseline route, proving (2).

The reference pair of tracks in the atom minus e,g can be connected there by a path internally missing both. Indeed the capped skeleton is 3-connected, hence deleting two edges leaves it connected. Choose the indicated path and expand its slots at the baselines. As in [the cap geometry](general_pole_geometry.md#bounded-advance-positions-on-a-clock), let c be its price and let a prefix of total cost f lead to its two hits from the e ends along the tracks. The ordinary serial flanks of g are included on the child side. We have a parent bypass and a closing price for the child
\[
                  a_i=f+c,\qquad b_i=u_i-f+c .
\]
Both are positive and at most T. For \(a_i\) use the resulting baseline parent terminal route. For \(b_i\) use the resulting baseline logical cycle containing g, with the child's cost excluded. These are two **separate** uses of the connector. The two tracks can include a trivial track when e and g meet. A zero-price interface causes no repetition since distinct anchors remain distinct and the connector meets each track only at its hit. In particular \(a_i+b_i-u_i\) is even.

For a nested chain of steps indexed from 0 put \(F_0=0,\ F_{i+1}=F_i+u_i\). For \(i<j\) take the closing of step i and the bypass of step j. Every sum
\[
            b_i+F_j-F_i-u_i+a_j+\sum_{i<k<j}\epsilon_k\delta_k,
                      \qquad \epsilon_k\in\{0,1\},              \tag{3}
\]
is an actual simple cycle length. This is obtained by nesting the chosen terminal routes, in the orientation dictated by their parent each time. Only one passage is used at any step, and the initial closing meets the entire subsequent part only at the indicated child ends.


## An explicit height bound

Let P be the first power at least \(32T^2\). If a chain has some starting position \(F_i\ge2(P-4T)\), choose the first starts reaching
\[
                           0,\quad P-4T,\quad 2(P-4T).
\]
Each overshoot is less than T. Among the three selected starts choose two i,j with the same parity of \(F_i+a_i\) and \(F_j+a_j\). Write r equal to one or two according to their spacing in this list. By the cap parity the base of (3) is even. It is within \(3T\) of \(r(P-4T)\). Thus the positive even difference to the dyadic rP is at most \(11T\). But
\[
             j-i-1\ge (P-5T)/T-1\ge32T-6.
\]
Any list of m numbers in \(\{1,2\}\) has all even subsums from zero through the largest even integer at most m. Pair its ones and use the twos singly. Hence (3) attains rP, impossible.

In particular every root-to-leaf chain has fewer than \(H=128T^2\) steps, by \(u_i\ge1,\ P<64T^2\) and the bound on the last starting position. No minimum true price on a remote exceptional slot has been used to bound the height.

## An antichain bound and the maximum

Fix one true maximizing route recursively in each used body. This gives a rooted tree of occurrences, keeping all children on all slots used by the chosen route. The parent maximum is the sum of their raw maxima and the ordinary edges along that route, including bare edges and all ordinary interfaces. Different children in the tree can be assigned any independent through choices. Stop at an arbitrary antichain of k proper descendants, expanding only their proper ancestors. This leaves a sum on one real root terminal route, with ordinary edges as bare terms, and stopped children and other unexpanded siblings as raw body terms. Every nonbare term is a proper body, so passes at two leads and has R-bounded gaps. The number j of terms and the sum of their minima obey
\[
                       j\le\sum d_i\le Ak,\qquad A=(H+1)T .
\]
There are at most \(Hk\) expansions and each adds at most T to the sum of minima, by the baseline route bound. The original root expansion is counted as one of these.

Set \(U=8A+8\). If the k indicated occurrences all have true raw maxima above U, [the independent-sum estimate](bounded_gap_singleton.md#only-logarithmically-many-unabsorbed-true-maxima-on-a-route) leaves at most \(q_R(Ak)\) exceptions. The sum of maxima of the other terms is at most \(2\sum d_i+2\le2Ak+2\) by (1) there. Thus \(k\le2q_R(Ak)\). In particular every such antichain has size \(O_R(\log(2A))\). For an explicit bound take
\[
 S=\lceil4R\rceil,\quad v=\lceil\log_2(4R(A+3))\rceil,\quad
 K=8+4S\big(v+1+\lceil\log_2(4S)\rceil\big).
\]
Indeed \((1+1/(4R))^S\ge2\), so \(k\le2+2S(v+\lceil\log_2 k\rceil)\). Use \(\log_2 k\le\log_2(4S)+k/(4S)\).

Now expand precisely those occurrences reached from the root whose raw maximum exceeds U. If the root is small the conclusion is immediate. Otherwise there are at most \((H+1)K\) expansions by counting on each level, using the antichain estimate at positive levels. The final j terms have \(j\le\sum d_i\le AK\). Each has maximum at most U by construction. The sum of their maxima is the **true** root maximum by the initial maximizing choices. Applying the independent-sum estimate once more gives
\[
              \max L(X)\le 2AK+2+U q_R(AK).
\]
This implies (1). For completeness it bounds all other body maxima, including occurrences off the chosen maximizing tree. At every node any one child can be traversed on some route, hence its maximum is at most its parent's maximum. A slot's true maximum has the same monotonicity.

With no numerical \(\gamma\) use \(T=M^2W\) and the [width bound (5)](bounded_gap_singleton.md#a-numerical-version-without-the-multiplicative-margin) at the largest local q, or any other licensed W. All remaining bounds in this note are then explicit. The proof uses only the real-slot and detour inputs cited above, and does not evaluate a finite search.


## Controls

The [arithmetic checker](check_low_advances.py) and [receipt](check_low_advances.txt) test the three-position overshoot, cap parity, availability of all the needed even subsums, and the explicit antichain bound on selected parameter ranges. The tests do not certify the physical linkage steps or evaluate a regional assertion.
