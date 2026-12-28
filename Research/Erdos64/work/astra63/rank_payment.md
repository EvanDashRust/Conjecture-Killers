# Paying by the rank of the interlacement matrix

Use the physical hypotheses and alternatives of [extremal parity payment](extremal_parity_payment.md), including [two flexible pairings](two_flexible_pairings.md). Fix a shortest cycle through the designated edge e, or a longest one. Write \(c\) for the distance to the nearest cycle of opposite parity through e. Suppose \(m>0\) disjoint eligible shores are visited. For the same-matching visits, meaning all single visits and all double visits whose current pairing permits both parities, reserve an opposite option as before. Let R consist of the remaining rigid double visits.

Order the two occurrences of each \(i\in R\) as on the original oriented cycle. Form the symmetric binary matrix \(A\) indexed by R with zero diagonal and \(A_{ij}=1\) if the occurrences alternate. Set
\[
       H=I+A,\qquad d=\dim_{\mathbb F_2}\ker H,\qquad
       q=\lceil c/2\rceil .
\]
The convention at \(R=\varnothing\) is \(d=0\).

**Claim.** Simultaneous changes preserving one simple cycle can realize at least c in the favorable direction at \(m-d\) visits and at least q at the other d visits. Thus
\[
             Q-P\ \ge\ (m-d)c+dq.                              \tag{1}
\]
One can prescribe that every bad visit in the original argument be among those paying c. In particular, any pairwise noninterlacing set of rigid visits has size at most \(|R|-d\). The gain estimate uses the full rank, which can be larger than that independence number.

At a near-extreme cycle at actual distance \(\ell\) from an extreme with nearest opposite price distance \(h>\ell\), use \(c=h-\ell\) and replace the left side by \(Q-P-\ell\). The unrounded statement \((2m-d)c\le2(Q-P-\ell)\) also holds for any upper bound on \(\ell\) strictly below h in place of the actual \(\ell\), since \(2m-d\ge2\).

## Which switches give a single cycle

Suppress every unchanged connection, including the preset same-matching changes. The remaining exterior is a circle of occurrences. At i write \(a,b\) for the incoming and outgoing stubs at the first occurrence and \(a',b'\) for the corresponding stubs at the second one. The original pairing is \(ab|a'b'\), the compatible alternative \(U_i\) is \(aa'|bb'\), and the original exterior pairing \(V_i\) is \(ab'|ba'\). The latter alone splits the circle.

For any subset \(X\subset R\), switch at **all** rigid sites, using U on X and V on its complement. Write \(D_X\) for the matrix with diagonal \(\mathbf1_X\) and all other entries zero. The number of resulting circuits is
\[
                       1+\dim\ker(A+D_X).                      \tag{2}
\]
Here is a direct proof. Give each resulting circuit an arbitrary binary color and read the colors on the exterior arcs in the old cyclic order. The color change across the first occurrence of i equals the change across its second occurrence by either local pairing. Write \(x_i\) for this bit. Conversely, any bits x and an initial arc color determine all the exterior colors consistently, since each bit occurs twice. If the color on a is t then the colors on \(b,a',b'\) in order are
\[
                t+x_i,\quad t+x_i+(Ax)_i,\quad t+(Ax)_i .
\]
Exactly the alternating sites contribute once between the two occurrences. Compatibility with the prescribed pairing is \(x_i+(Ax)_i=0\) at U and \((Ax)_i=0\) at V. Hence the vector space of compatible colors has dimension \(1+\dim\ker(A+D_X)\). It also has dimension equal to the number of circuits. For \(R=\varnothing\) there is just the original circuit with its same-matching changes.

## Extending the bad sites

For every i the compatible alternative U permits an opposite-parity option paying at least c. Both U and V permit both parities, since the original matching is rigid. Call i bad if every V option pays less than \(c/2\). Two bad visits cannot alternate. Switching just those two to V would give one circuit by (2) applied to their two occurrences with every other site unchanged. Choosing an odd combined change would cost less than c, impossible.

Let B be the bad sites. Then \(H[B,B]=I\). Regard H as the matrix of a symmetric bilinear form on the binary coordinate space and quotient by its radical. The resulting form is nondegenerate of dimension \(\operatorname{rank} H\). The coordinate vectors in B project to an independent set. Extend it using further coordinate vectors to a basis, indexed by X. Thus \(H[X,X]\) is nonsingular, \(B\subseteq X\), and \(|R\setminus X|=d\). The Schur complement of \(H[X,X]\) in H has rank zero. In
\[
                    A+D_X=H+D_{R\setminus X}
\]
the same Schur complement has become the identity. The entire matrix is nonsingular. Equation (2) now gives one circuit using U on X and V elsewhere. The V visits are all nonbad, so a gain of at least q is available at each. Install the chosen prices independently. The original exterior edges, including e, are still used exactly once. The vertex-disjoint linkage conditions in the disjoint shores ensure that a single resulting circuit is a simple physical cycle. This proves (1).

For unequal prices one may maximize
\(\sum_{i\in X}(u_i-v_i)\)
over the indicated coordinate bases containing B, where \(u_i,v_i\) are the best U and V gains in the desired direction. Ordinary greedy linear independence in descending order of \(u_i-v_i\), starting with B, suffices. This gives a valid additional bound even when some V gains are negative.

## Sharpness of this switch information

The nullity loss cannot in general be dropped from an argument using only these local pairing menus and the requirement that all switches preserve one circle. Here is an abstract control, **without any physical realization assertion**.

Take the word \(1,\ldots,m,1,\ldots,m\) and odd \(c\ge3\), \(q=(c+1)/2\). Give each original matching gains \(\{0,2\}\), each U gains \(\{c-1,c\}\), each V gains \(\{q-1,q\}\). A common large base price can be added independently at the visits. All three menus have a step one or two. Each altered subset of the word is still completely interlaced after suppressing unchanged sites. The switched matrix in (2) is the all-ones matrix plus a diagonal one at every V site. If two U sites occur, it has identical rows, so there is more than one circuit. With exactly one U it is nonsingular. With zero U it is nonsingular just when the number of V sites is even.

The minimum gain of a single circuit is zero. A U alone can pay c and gives the cheapest odd gain. With a U the base gain before cheaper same-matching additions is at least \(c-1\), and with only V alterations at least two V sites are necessary, paying at least \(2(q-1)=c-1\) in total. Thus no odd gain below c occurs. The maximum is \(c+(m-1)q\), since at most one U can be used and \(q\ge2\). This gives equality in (1) for \(d=m-1\).

For finite controls run `python -B check_pairing_rank.py`. These are checks of the switch calculation and the abstract equality example. They do not replace the physical parity input.
