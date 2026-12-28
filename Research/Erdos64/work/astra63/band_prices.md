# Consistent prices for the dyadic bands of a circuit system

This is a finite algebraic lemma for projected circuits with large integer intervals. The unit graph L left by the marked links **may be disconnected**. The result does not require a degree condition or a comparison minimum. It resolves the additivity step for the [joint exterior problem](connected_exterior.md) in a regime controlled by ordinary parity joins. In particular there is no exponential dependence on the dimension of the binary cycle space.

## The metric to use at the opening

Let G be a connected finite simple graph. Choose a nonempty link set F, put \(L=G-F\) retaining the vertices, and form the connected multigraph Q by contracting each component of L to a vertex, with exactly the F edges retained. Keep loops and parallel edges. Each unit edge in L has length one. Link e has an available integer interval \([l_e,u_e]\) of positive lengths, width \(w_e=u_e-l_e\), and excess \(a_e=u_e-2l_e\ge1\). Require every simple circuit of G to miss all dyadics \(4,8,16,\ldots\) across its full independent sum of prices.

Write V for the binary cycle space of Q, that is, the even subsets A of F with degrees measured **after contraction**. Put
\[
    j(A)=\min\{ |J| : J\subseteq E(L),\ A\cup J
                               \text{ even in G}\},\qquad
    q=\max_{A\in V} j(A).
\]
Such joins exist, since in each component the number of odd sites of A before contraction is even. Use paths in any tree connecting the incident sites there, with edges repeated evenly cancelled. In particular q is at most the sum of the sizes in edges of such trees. Isolated components cost zero, and
\[
          q\le |V(G)|-\#\{\text{components of L}\}.
\]
Thus q is a property of the remainder and the attachments alone. It is allowed to be smaller than the largest simple path length in the remainder.

Put \(W=\min_e w_e\), and let P be the smallest power of two at least \(W+2\). Suppose
\[
                              P\ge4q.                            \tag{1}
\]
There are real numbers \(r_e\), one for every link, giving the following two inequalities. They need not be individually nonnegative. As usual, a function on links applied to a set denotes the ordinary sum.

* For **every** simple circuit C of G meeting F, let \(A=E(C)\cap F\), \(y=|E(C)\cap E(L)|\). Then
\[
                              y\ge r(A)+1 .                       \tag{2}
\]
  This includes repeated visits to the same component of L.
* Take a simple circuit A in Q, including any loop or pair of parallel edges. For each of its visited vertices, a turn is a simple path in its component in L joining the two actual incidences, with only the trivial option at coincident sites. Let \(B_A\) be the sum of the maximum turn lengths. If no turn spectrum on this circuit has a consecutive difference of at least \(w(A)+2\), then
\[
                          2r(A)\ge B_A+a(A)+1 .                  \tag{3}
\]
  Turn choices on this circuit are independent.

In particular, if W is at least four times the total forest size \(|V(G)|-\#\{\text{components of L}\}\), both inequalities hold without a separate gap hypothesis. If only (1) is available, a failed gap hypothesis gives a large induced cycle in the corresponding light component by the [flip argument](connected_exterior.md#an-induced-cycle-or-a-large-distance).

## Rounding all the binary words

On any simple circuit meeting F, the entire interval lies between consecutive powers \(D_C,2D_C\), strictly at both ends. In particular \(D_C\ge w(A)+2\), so it is a multiple of P. With \(R_C=D_C-l(A)\), the two endpoint inequalities are
\[
                    y\ge R_C+1,\qquad
                    2R_C\ge y+a(A)+1 .                          \tag{4}
\]
Thus \(0<R_C<y\).

For each nonempty \(A\in V\) take a minimizing J and decompose \(A\cup J\) in G into edge-disjoint simple cycles. No cycle lies inside L, since it could be removed from J. The sum of all \(D_C\) from this decomposition is a multiple \(D(A)\) of P with
\[
                       0<D(A)-l(A)< j(A)\le q .                 \tag{5}
\]
It is the first multiple of P strictly above \(l(A)\). This proves uniqueness, even when the circuit decomposition changes. Put \(D(\varnothing)=0\). For any individual physical simple circuit with projection A, however long the route in L, its \(D_C\) is at least \(D(A)\) by (4). No assertion of equality is needed to obtain (2).

For a simple projected circuit A the minimum join has size equal to the sum of the shortest turn lengths. Indeed in each visited component there are either two odd terminals or none. A join must connect the two, and choosing the shortest paths suffices. The lift is a simple circuit since the visited components are distinct and the incidences use an actual simple graph. This covers loops and two-link circuits. Thus the lift at the minima has \(D_C=D(A)\). For the total return price y, the band at any given power D is
\[
                      [D+1-l(A),\ 2D-1-u(A)].
\]
The next band starts at least \(w(A)+2\) above the previous upper endpoint. Under the gap hypothesis of (3), increase just one turn at a time through its actual prices. The band stays fixed through the final maxima. Hence (4) gives (3) with \(r(A)=D(A)-l(A)\).

It remains to prove that the rounding in (5) has this **same additive form** for all A. This step is necessary. Applying a separate rounding to each chosen circuit and assuming the resulting terms are edge costs would leave a gap.

## Three test directions for a missing character

Write \(c_e\in V^*\) for the membership form of e over the binary field. Let s be any nonzero binary linear form on V different from every \(c_e\). We will find \(x_1,x_2,x_3\in V\) such that
\[
       s(x_i)=1\text{ for each }i,\qquad
       \text{for every e, some }i\text{ has }c_e(x_i)=0.          \tag{6}
\]

Take one representative of each distinct nonzero \(c_e\). Project this list of forms to \(V^*/\langle s\rangle\), retaining the separate labels even if the projection makes two forms equal. None projects to zero. Every sublist of size m and projected rank r satisfies \(m\le3r\). Here is the graph reason.

Let X be the corresponding set of m representative edges and t the rank before projection, so \(t\le r+1\). Contract in Q the components on all edges outside X, keeping exactly X. The projection of V onto X is the full binary cycle space of this connected graph, by the same parity-join argument as for L. Consequently \(t=m-n'+1\), with \(n'\) its number of vertices, by the fundamental cycles of a spanning tree. For \(m\ge2\) each vertex has degree at least three. A leaf edge would have zero form. At a vertex of degree two the two different edges would have the same form, and a lone loop at the vertex would be an entire component, impossible here. Thus \(2m\ge3n'\) and \(m\le3(t-1)\le3r\). The smaller lists satisfy the estimate directly.

By [Edmonds' matroid partition theorem](https://upload.wikimedia.org/wikipedia/commons/2/2d/Minimum_partition_of_a_matroid_into_independent_subsets_%28IA_jresv69Bn1-2p67%29.pdf#page=1), partition the projected list into three independent sublists, allowing empty ones. For each sublist, its original forms together with s are independent. Solve for \(x_i\) prescribing zero on those forms and one on s. This proves (6), including the original repeated and zero membership forms.

## Eight rounded values

If \(V=\{0\}\) the conclusion is immediate. Otherwise \(q>0\). For \(I\subseteq\{1,2,3\}\) write \(x_I=\sum_{i\in I}x_i\) with addition in V. For every \(A\in V\) one has
\[
                 \sum_I (-1)^{|I|} D(A+x_I)=0 .                \tag{7}
\]
Indeed the alternating sum for l vanishes term by term in the edge expansion. Toggle the index missing that edge in (6). The errors \(D-l\) are all in \([0,q)\), with four terms of each sign, and the sum in (7) is a multiple of P. Its absolute value is strictly below \(4q\), proving the identity.

Multiply by \((-1)^{s(A)}\) and sum over A. Translating by \(x_I\) gives the same signed sum of D eight times, so the Walsh coefficient at s vanishes. The binary characters \((-1)^{s(A)}\) are an orthogonal basis of real functions on V, since a nonzero form takes each value equally often. Only the constant and the characters for membership forms can remain. Each latter character is \(1-2\mathbf1_{\{e\in A\}}\). As \(D(\varnothing)=0\), the constant term after this rewriting vanishes. Therefore
\[
                        D(A)=\sum_{e\in A} p_e
\]
for real coefficients \(p_e\), with arbitrary splitting over duplicate forms. Taking \(r_e=p_e-l_e\) finishes the proof of (2) and (3).

For an independent finite check of the test directions, linear relations and circuit rounding, run `python -B check_band_prices.py` and compare the [receipt](check_band_prices.txt). The algebraic statement requires no interchange of host orders. It alone does not prove that wide slots are impossible.
