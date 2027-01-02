# Short activated contacts to another path force a long intrinsic distance

2 January 2027 UTC. The two contact orders can be arbitrary. We prove that a short bypass of the first path cannot coexist with frequent short adjustments to almost as little total length on the other side. The result also applies to disjoint lists of external paths. The key is to subdivide only the **available donors** when passing to a smaller scale. Two tips far apart in the first order, landing too near each other on one donor, would already close the forbidden test.

## 1. Statement

Use a dyadic-free simple X on n sites with subpower bisection and the hypotheses of [the donor cycle calculation](expander_donor_panels.md#6-a-sparse-loss-on-a-cycle-that-is-already-closed). Let P be a simple path of \(m\ge n^\beta\) edges, \(\beta>0\) fixed. Take the following actual paths, with no requirement that they be components of a decomposition.

* The donors are \(n^{o(1)}\) mutually vertex-disjoint simple paths of total order at most \(m n^{o(1)}\), disjoint from P.
* On P, every \(r=n^{o(1)}\) consecutive internal sites include a designated start. From each designated start there are two simple paths to the **same** point on one donor, of prices \(u,u+1\le n^{o(1)}\). Their open parts miss P, all donors and all other arms including alternatives. There is one such choice at each designated start.
* Each actual donor site is the end of at most \(n^{o(1)}\) arms, counting one per start. No assumption is made on either order of the landings.

Then
\[
                        \boxed{\quad d_X(P_0,P_m)\ge
                                                    m n^{-o(1)}.\quad} \tag{1}
\]
In particular even an activated perfect matching with unrelated physical orders on two rails cannot lie on one side of a polynomial width test having a fixed power saving in X-diameter compared with rail length. There is no claim that such a matching occurs without the stated assumptions.
## 2. A spread bound in one block

Suppose instead \(d_X(P_0,P_m)\le m n^{-4\eta}\) on a sequence, with \(0<4\eta<\beta\). For the cycle calculation take the fixed exponent \(\xi=10^{-12}\eta\). Fix \(0<\alpha<\eta\xi/100\).

Suppose a subpath J of P has length \(N\ge n^{2\eta}\). Its designated internal starts still have their arms on a list of at most \(n^{3\alpha}\) disjoint donor fragments of total order at most \(N n^{\alpha/4}\). The fragments are genuine subpaths of the original donors. Consider a consecutive portion of any such fragment with at most \(\lfloor N n^{-2\alpha}\rfloor\) sites. Its landings cannot come from two starts in J separated by at least \(N n^{-\alpha}/4\) positions.

Otherwise take the two starts and close the intervening P portion, of H edges say, by their two arms and the intervening donor segment, using just one version at each end. This is a single simple cycle even at equal landings. The added cost is
\[
                    O(N n^{-2\alpha}+ n^{o(1)})=o(H).
\]
Discard this small donor portion, splitting one fragment into at most two pieces. At most \(N n^{-2\alpha+o(1)}\le H n^{-\alpha/2}\) earlier starts in the H portion can lose their destinations. All others have the same two actual arm prices, privately off the new cycle, since the enclosing arms were at its two extreme sites. Their remaining donor bill obeys
\[
   N n^{\alpha/4}\le H\cdot 4n^{5\alpha/4}\le H p,\qquad
      n^{3\alpha}+1\le H/p^{500001},
                     \qquad p=H^\xi ,
\]
since \(H\ge n^\eta\). The multiplicity of a landing also fits \(H/p^{10^9}\). This contradicts [the sparse loss version](expander_donor_panels.md#6-a-sparse-loss-on-a-cycle-that-is-already-closed).
## 3. Subdivide the two lists by different rules

Begin with all of P and all donors. At depth j use subpaths of P of almost equal lengths \(m_j\sim m n^{-j\alpha}\). More precisely split every parent into \(\lceil n^\alpha\rceil\) successive subpaths with edge counts differing by at most one. Adjacent children share only the intervening tip. Continue to the first depth with \(m n^{-j\alpha}<2n^{2\eta}\), with the same rule even in discarded parents for indexing the intervals. The number of levels is bounded in terms of \(\alpha\) alone. Every actual parent used for a split has length \(N\ge n^{2\eta}\) at large n. The estimates with asymptotic equivalence hold uniformly by the bounded depth and the power lower bounds even on the final lengths.

At a retained parent with its qualifying donor fragments split each fragment independently into consecutive disjoint pieces of order through \(\lfloor N n^{-2\alpha}\rfloor\), filling each piece except for one final remainder. By §2 the starts in this parent for any one piece span less than \(N n^{-\alpha}/4\). In using this assertion we test only the starts on the parent assigned to that piece. At large n each child has length at least \(N n^{-\alpha}/2\). Thus the piece needs to be assigned to **at most two** children, including any designated start at a division point in both adjacent lists. Within a child this is a list of disjoint fragments. Lists in different children may coincide.

The number of fragments in any one child cannot exceed its parent's count plus \(2 n^{9\alpha/4}\), by the parent's volume bound and the size of a full piece. Thus it stays below \(n^{3\alpha}\) at every level. Discard any child whose assigned donor volume exceeds its own length times \(n^{\alpha/4}\). The total volume at any one level, counted with repetition and before its discards, is \(O_\alpha(m n^{o(1)})\), since it can at most double per level. Consequently the total length of **all** discarded subpaths is at most \(m n^{-\alpha/4+o(1)}\).

For accounting mark the endpoints of each discarded interval as well as its internal sites. This increases the bound by at most a fixed factor since each interval has at least one edge. At any retained child all original designated starts including endpoints still have their assigned fragments. We use only one subarc at a time when lifting from this subdivision.

## 4. A jump between positions with inexpensive access

Take an X geodesic of cost d between the ends of P. Split it at all visits to P and to all arm supports **including** their actual donor tips. Map these visits to positions on P. Keep P sites fixed. For an open arm site use the corresponding start. At a donor tip choose one of the arms landing there and use its start, consistently. Each such map has a path of length \(n^{o(1)}\) from that start to the visit, contained in the corresponding arm support. At an open arm site take the prefix of an option using it, avoiding the donor tip.

The P intervals of projected successive visits cover all m edges, because the coordinates begin at zero and end at m. Ignore intervals of zero length. For a positive span H a leg between the two visits, together with the two paths to the projected positions, gives a genuine bypass of that P interval. The two access paths have different starts and are disjoint, since open arm sets are disjoint and an access uses its landing only as its last site. The leg misses all P and arm sites internally. If both ends of a leg already lie on P and it uses one P edge the span is one. Such spans will be discarded.

Take an inclusion-minimal interval subcover. Its edge multiplicity is at most two. In fact among three intervals on an edge the leftmost start and rightmost end already cover the third, or one interval contains another. Its **site** multiplicity is at most four since an endpoint occurrence uses an incident edge. We can choose an interval satisfying all three conditions:
\[
     H\ge n^{3\eta},\qquad
     \text{length of the leg}\le H n^{-2\eta},\qquad
     \text{number of marked sites inside}\le H n^{-\alpha/8}.
\]
Indeed the total spans excluded by the three failures are at most \(d n^{3\eta}, d n^{2\eta}\), and \(4m n^{-\alpha/8+o(1)}\), respectively. Their sum is \(o(m)\).
## 5. The closing comparison

Choose the first depth with \(m n^{-j\alpha}\le H\). This exists before or at the final depth. Its subpaths have length at most \(2H\) and at least \(H n^{-\alpha}/2\). Therefore the chosen interval meets at most \(O(n^\alpha)\) subpaths there, of total length at most \(6H\). Keep only those not already discarded. Take the union of their assigned fragments on each donor, suppressing repetitions. This is a disjoint list of genuine donor subpaths of total order at most \(6H n^{\alpha/4}\), with at most \(O(n^{4\alpha})\) fragments. Every designated internal start of the interval except possibly the marked sites has its donor tip on these fragments.

Close the H interval by its bypass. The cost is \(O(Hn^{-2\eta}+n^{o(1)})=o(H)\), and no internal P vertex lies on that bypass. Remove from the retained donors all sites used by the closing path. This adds at most \(O(Hn^{-2\eta}+n^{o(1)})\) fragments, and by the original multiplicity bound loses at most \(Hn^{-2\eta+o(1)}\) more starts. The internal arm paths of the retained starts miss this bypass by the splitting rule and their disjointness from both access paths. Thus every route claimed for the price test stays off the closed remainder.

Put \(p=H^\xi\). The total remaining donor order is at most \(Hp\) and the fragment count is at most \(H/p^{500001}\) at large n, by \(H\ge n^{3\eta}\) and the choice of \(\alpha,\xi\). The combined losses are at most \(H n^{-\alpha/9}\) and the original multiplicity cap fits \(H/p^{10^9}\). This violates the cycle statement just as in §2. Hence (1) follows.

This is a restriction on the presence of real arm contacts. The adjacency of subgraphs in a quotient alone does not supply the designated paths.
