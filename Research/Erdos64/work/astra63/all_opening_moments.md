# Simultaneous superlinear moments at all the openings in one derivation

31 December 2026 UTC. Use [the ordinary expansion](general_pole_geometry.md#physical-bodies-and-decomposition) and [the root path moment](uniform_path_moment.md), with the [maximizing forest](raw_ground_prices.md) for one of the payments. The first construction uses the terminal approaches to an actual cycle suggested in the audit. The final estimate is for **true maxima** after deleting the contribution of one specified raw child in each opening. The estimates sum over occurrences, not just one level or disjoint subtrees.

## 1. Statement

Let the entire finite physical derivation start at an ordinary 2-connected raw body on n vertices strictly below the one-defect minimum N. For a raw occurrence v use its opening with the marker omitted. The opening is either the simple 3-connected skeleton minus that edge or a dipole with two parallel real slots. A path or circuit in this note is simple in that opened logical graph. Allow a circuit of two parallel slots. Every used slot has a genuine through traversal, meeting other slots only at logical sites. One path at a time can use the entire minima, or the entire maxima. No price is charged to the absent marker.

Write \(d_v,p_v\) for the minimum and maximum of the true physical terminal lengths in v. For its slots use \(d_e,p_e\) for the whole minima and maxima, respectively, including real leads and joins. Define
\[
  K_v=\max_{C\ \mathrm{circuit}}\sum_{e\in C} d_e,\qquad
  L_v=\max_{Q\ \mathrm{path\ or\ circuit}}\sum_{e\in Q}d_e .
\]
Thus these are quantities at **this single opening**, without a maximum over descendants.


Choose any terminal route realizing \(p_v\), independently in every opening. Let \(h_v\) denote a largest immediate raw child on that route, measured by the child's own maximum. Fix ties arbitrarily. Write \(m_v=p_{h_v}\), or zero with no distinguished child if none occurs. Define
\[
    p^*_e = p_e-m_v\,{\bf1}_{\{h_v\text{ occurs in }e\}},\qquad
    R_v^*=\max_{Q\ \mathrm{path\ or\ circuit}}\sum_{e\in Q}p^*_e.
\]
Only one raw term is subtracted, leaving all actual units and other terms even in its own slot. The term is fixed independently of Q. We do not realize \(p^*_e\) as a traversal. It is an accounting device.

For \(0<\tau\le 1\) as in the root path moment with at most two low sites, put
\[
              \theta=\frac{\tau^2}{1+2\tau},
                   \qquad \xi=\frac{\tau\theta}{1+\tau+\theta}.
\]
With absolute constants one has
\[
 \begin{split}
   \sum_v K_v^{1+\tau}&\ll n,\\
   \sum_v L_v^{1+\theta}&\ll n,\\
   \sum_v p_v^\tau(p_v-m_v)&\ll n,\\
   \sum_v(R_v^*)^{1+\xi}&\ll n.                                \tag{1}
 \end{split}
\]
For the last line with circuits only, \(\xi\) can be replaced by \(\theta\). Each line is a separate bound. We may use different physical packings to prove them.


## 2. Heavy arcs saved at every occurrence

At each v fix a circuit attaining \(K_v\). Choose disjoint approaches from its two poles to distinct circuit sites, stopping at first contact. For the rigid opening this is possible by vertex Menger. Indeed omitting one edge from a 3-connected simple graph leaves a 2-connected graph since deleting any one vertex leaves a 2-connected graph or that graph with one edge removed, hence connected. A pole on the circuit uses the trivial approach. In a dipole the two poles are the circuit sites themselves.

Use as the chosen terminal route in this construction the approaches and the lighter of the two arcs between their contacts, measuring by the \(d_e\). Save the other arc. The chosen route and saved arc have disjoint slot sets and meet only at the two contacts. In particular the open saved arc avoids both poles. Expand every required slot using precisely these chosen routes at its children. Thus all choices are specified recursively on the physical graph. The expanded saved arc has length \(l_v\ge K_v/2\), since even its least possible length has that bound.

The open saved arcs are vertex-disjoint over the **whole tree**. At a node, the expanded chosen route never enters the open saved arc. If an ancestor arc visits this body internally, it traverses this very chosen route between its poles. Indeed a traversal uses whole children between their poles, and no ancestor logical site lies strictly inside a descendant. If the ancestor only touches a pole there is likewise no conflict. Incomparable bodies have disjoint open interiors with possible shared poles only. This proves the disjointness, including when a slot has a zero-cost interface.

Since an expanded circuit has length at least three, \(l_v\ge2\). Removing the two ends leaves a path on \(l_v-1\ge K_v/4\) vertices. Use (1) of [the path moment](uniform_path_moment.md#1-theorem) to prove the first line. In particular the number of nodes is \(O(n)\) and
\[
                            \sum_v d_v^{1+\tau}\ll n,
\]
since a cycle through the two poles in the opening gives \(2d_v\le K_v\).


## 3. Paying for intersections with the shortest route

Here and in §5 use the following elementary consequence of Hölder. Suppose for fixed \(s>0\), quantities \(q_v\ge1,\ a_v\ge0\) satisfy
\[
                 \sum q_v^{1+s}\ll n,\qquad
                 \sum a_v^{1+\tau}/q_v^\tau\ll n .
\]
Then \(\sum a_v^{1+r}\ll n\) at \(r=\tau s/(1+\tau+s)\). Indeed
\[
       a_v^{1+r}
        =(a_v^{1+\tau}/q_v^\tau)^{(1+r)/(1+\tau)}
          (q_v^{1+s})^{(\tau-r)/(1+\tau)}.
\]

Realize one shortest terminal route \(D_v\) at every node with the same recursive convention. At every opening take any path or circuit attaining \(L_v\), and realize its slots at minima using these same \(D_w\) in its children. The lifted length is \(L_v\).

Remove the \(d_v+1\) sites of \(D_v\) from this last path or circuit. The remaining fragments, opening a whole remaining cycle if necessary, number at most \(d_v+2\) and have summed order at least \(a_v=(L_v-d_v-1)_+\). They are disjoint over all nodes. Indeed the only visits by an ancestor realization inside v can use its two poles and the one prescribed \(D_v\). Neither survives in these fragments. This also handles any intersections at poles of incomparable bodies.

By convexity the individual path moments pay at least \(a_v^{1+\tau}/(d_v+2)^\tau\). Use the path bound on the fragments and then the displayed Hölder estimate with \(q_v=d_v+2,\ s=\tau\). The charge \(d_v+1\) was already paid in §2. This proves the second line. In particular the number of **logical steps** in any one chosen traversal at each node obeys that line, since \(d_e\ge1\).


## 4. The cost outside the largest selected child

Now fix the chosen maximizing terminal routes \(P_v\) from §1, expanding all used children by the corresponding \(P_w\). Keep a forest edge to every child w traversed on this route, and write \(J_v\) for their list. The root paths at the roots of this forest have disjoint open parts by [the maximizing-forest argument](raw_ground_prices.md#1-keeping-a-maximum-forest). Thus their summed \(1+\tau\) powers of length are \(O(n)\).

Since \(\sum_{w\in J_v}p_w\le p_v\), at every v
\[
 p_v^{1+\tau}-\sum_{w\in J_v}p_w^{1+\tau}
      \ \ge\ p_v(p_v^\tau-m_v^\tau)
      \ \ge\ \tau p_v^\tau(p_v-m_v).
\]
Use concavity at \(m_v/p_v\). Sum over the forest, telescoping to its roots. This gives the third line, in particular
\(\sum (p_v-m_v)^{1+\tau}\ll n\).

## 5. Arbitrary maximizing paths after removing one term

For each v take a logical path or circuit Q attaining \(R_v^*\) and lift every slot at its **whole unmodified maximum** using \(P_w\) at the children. Erase the lifted edges of all slots on Q also used by \(P_v\), and all occurrences of the logical sites of \(P_v\). Remove the open sites of the erased slots as well. Count the remaining nonempty pieces as paths of sites, including a singleton if present, opening a circuit if necessary.

These pieces are disjoint over all nodes. On a common slot the two lifts use the same realization, even when read in opposite directions. Outside those slots the two can intersect only at logical sites, since different slots meet only at their named poles. The alteration therefore removes every meeting with the current \(P_v\), including either raw pole. This suffices for all earlier and incomparable nodes by the same argument as in §3, now with the coherent maximum realizations.


Write \(q_v=1+|E(Q)|\), counting Q before lifting. There are at most \(q_v\) pieces since they split only at logical sites and whole erased slots. The total starred weight of the erased slots is at most \(p_v-m_v\): all starred weights are nonnegative, and the entire chosen terminal route has exactly this starred weight. Every other Q slot of weight \(p_e\) keeps its \(p_e-1\) open sites. Hence the remaining total order is at least
\[
                        a_v=(R_v^*-(p_v-m_v)-q_v)_+.
\]
As in §3 the path moment pays \(\sum_v a_v^{1+\tau}/q_v^\tau\ll n\). Now \(q_v\le1+L_v\), so apply §3 at \(s=\theta\). This gives \(\sum a_v^{1+\xi}\ll n\). The other two contributions \(p_v-m_v,\ q_v\) already have the required estimates, proving (1). If only circuits are tested use \(q_v\le1+K_v\) and \(s=\tau\), giving the advertised stronger exponent \(\theta\).

## 6. Reading the exception

The distinguished term may be taken as a globally largest **immediate child** in v, even if missed by \(P_v\), at the cost of a changed absolute coefficient. Indeed if such a larger child \(w_v\) is missed then it is a root of the forest in §4 and \(m_v\le p_{w_v}\). The old subtraction can simply be given back in the estimate at this node, since the cost of all such largest children to the \(1+\tau\) power is \(O(n)\) by the same root sum. A child has just one parent. On an individual tested path one may of course instead subtract its largest used raw term, or omit its largest **slot**, only decreasing its remaining price.


There is a useful stronger charge on **all slots**, even in different incompatible routes:
\[
           \sum_v\sum_{e\text{ at }v}(p_e^*)^{1+\tau}\ll n .      \tag{2}
\]
Indeed at a used slot, sum the starred prices over all slots of the chosen terminal route first and apply §4 to \(p_v-m_v\). On the omitted slots (2) is [the disjoint-slot estimate](raw_ground_prices.md#2-slots-and-parent-contributions). In particular it also bounds the sum of the \(1+\tau\) powers of **all immediate-child maxima except one at each occurrence**, since a slot contains at least the sum of its constituent prices. The alternate largest-child rule works by the same forest-root payment.

One can even use an arbitrary list of at most \(L_v\) slots at v in the final line of (1), each appearing once. With \(q_v\) one plus the list size, apply
\[
             \frac{(\sum_{e\text{ listed}}p_e^*)^{1+\tau}}{q_v^\tau}
                    \le \sum_{e\text{ listed}}(p_e^*)^{1+\tau}
\]
and §3. This is a numerical upper bound, with no assertion those slots can be traversed simultaneously. In this way (2) also gives an alternative proof of §5 that avoids lifting the maximizer of the starred cost.

All estimates hold at every subroot with its own physical order on the right. A term retained through a very long sequence of largest-child moves can still occur in the untrimmed prices at all those levels. In particular there is no deduction here that the sum of the **untrimmed** maximum circuit prices over all levels is linear in the volume. Nor do the bounds supply an upper limit on that volume.


[Controls](check_all_opening_moments.py) build 150 synthetic physical expansions of wheel openings and dipoles, checking heavy-arc disjointness, shortest and longest route overlap, the price subtraction and power sums. [Receipt](check_all_opening_moments.txt). They test the finite geometry without requiring that these generated graphs be dyadic-free. The separate moment input remains a written dependency.
