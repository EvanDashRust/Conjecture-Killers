# A large slot on a private path back to the rim

1 January 2027 UTC. This tests the occupied contacts of [marked rim access](../astra63/marked_rim_access.md#8-consequence-with-the-marked-ladder-forest) without a pre-existing rail of switches. It applies to a single chosen logical projection per arm. The length in logical edges is allowed to grow.

## 1. Data and conclusion

Work at a [qualified](../astra63/clipped_routes.md#1-scope) rigid opening of circumference at least \(c M\), with the marker unavailable, \(M\to\infty\). We use the full host with its original slots for clipping. For the price tests one can give any specified slots offering an actual unit passage just that option. Hereafter prices p, minima d and interval excesses E on those particular edges refer to this restriction, including in any path sums. These prices never increase. The term *fixed test* means that J and \(\gamma>0\) are fixed and the edge offers
\[
                     p\le J\qquad\text{or}\qquad E\ge\gamma p.
\]
Suppose that all used edges not passing the fixed test have diverging p and the following lower estimate, uniformly over those edges,
\[
        |A\cap I|\ge |I|/2-o(p)\quad(I\subseteq[1,p]).             \tag{1}
\]
The test can be weakened as in §4.

Consider a physical realization of a logical path P at true minima, of length \(O(M)\) by clipping, or a logical circuit opened at one step for the ordering. Take proper P-ears from distinct P sites, with open interiors off P and mutually disjoint, no common edge, ending at arbitrary other sites of P, allowing repeated ends. The ears use one actual logical path each and have all their independent price choices. For an ear write
\[
       \ell=\#\text{logical steps},\qquad b=\sum p_e .
\]
Then
\[
  \min b\to\infty,\qquad \ell=o(b)\text{ uniformly}
          \quad\Longrightarrow\quad \#\text{ears}=o(M).          \tag{2}
\]
In fact with **no** restriction on \(\ell\) the number with \(b/M\to\infty\) uniformly is \(o(M)\), even without (1). A logical circuit used as base is kept at its true minima only in auxiliary path comparisons. An ear cannot use the extra opening step. None of this asserts that an arbitrary length-three **menu** on several different projections has the data of (2).

## 2. Two reductions on the price of one path

Suppose there is a list of \(\Omega(M)\) in the denial of (2). First dispose of any such list with \(b/M\to\infty\) uniformly. On each arm there is one slot of maximum divided by M tending to infinity, by clipping. There are only boundedly many pairwise disjoint such ears including ends. Indeed disjoint closed spans on P can be replaced together in one simple path, so there are boundedly many by clipping. Stab all spans with a bounded number of P vertices. Across a given stab, drop the one possible tip hit and weave a monotone subsequence of the two orders on the opposite rails into a simple path. Its size is bounded by clipping again, so the given matching is bounded. The endpoints of a maximal matching cover all arms. Dropping the starts in this set, some common destination gets \(\Omega(M)\) arms. Keep one side of that destination on P. On each arm fix all but the selected slot at minima, paying \(O(M)\) by clipping and the individual minimum bound. All pairs close with their actual P gaps. [High-price translation](translation.md#3-a-star-much-more-expensive-than-its-rail) gives a contradiction. Consequently we may assume \(b=O(M)\) on a linear sublist.

Next the sum of positive best interval excesses **of whole ears** is \(O(M)\). Keep only these ears, viewed as single edges on P for this calculation. All are cyclic, allowing parallel edges in the auxiliary graph. In a uniform even subset each occurs with probability one half. Decompose into simple circuits. Each circuit lifts separately, including a parallel pair, and the summed positive excess on it is bounded by the cost of its P steps. Indeed the true intervals add independently, and a nonnegative resulting excess would force a dyadic. Sum and average, paying the physical length of P just once. The argument also works on any vertex-disjoint collection of rails if using only ears with both tips on their own rail. For a fixed positive fraction of b the number reaching that excess is thus \(o(M)\).

Here and below the following path calculation applies separately to one arm. Along any sequence with \(b\to\infty,\ \ell=o(b)\) and \(E_{\rm arm}\le o(b)\),
\[
 \sum d_e=o(b),\qquad \sum_{E_e\ge\gamma p_e}p_e=o(b),
        \qquad \max p_e\ \gtrsim\ b .                            \tag{3}
\]
For the first two estimates use \(E_{\rm arm}\ge\sum E_e\) and
\(E_e\ge c_1 d_e-\eta p_e-C_\eta\) for every fixed \(\eta>0\), by [signed slot pricing](../astra63/signed_global_tradeoff.md#4-closing-the-terms). Increase the additive constant for effective units. First fix \(\eta\), then decrease it. The total negative part is \(o(b)\) by the same calculation. If the largest maximum were \(o(b)\), the nonbare menus have total excess cardinality \(\Omega(b)\), unit differences and total width \(b-o(b)\), because bare steps cost at most \(\ell\). [Uneven interpolation](../astra63/uneven_sumsets.md) yields \(E_{\rm arm}\ge b-o(b)\), impossible. This proves (3) by subselection. It also shows that all but \(o(b)\) of the sum of maxima is on edges failing the fixed test.

## 3. Selecting the actual large slot

After thinning, the preceding bounds give (3) uniformly on a linear list. On each path take one largest slot f. Its maximum \(s=p_f\) is comparable to b, it fails the fixed test, and all the other slots together admit a fixed choice of cost \(u=o(s)\). Use only the choices
\[
                             u+A_f .
\]
The translation increases its upper endpoint by \(o(s)\), so (1) still holds on the translated range starting at one. The arm has a unit step.

Let D be its physical P span. For arms on which \(D=o(b)\), greedily take disjoint closed spans by decreasing b. One chosen b blocks only \(o(b)\) starts, since all blocked spans have length \(o(b)\) and starts have distinct integer coordinates. Their simultaneous substitutions in P give one simple logical path. Its selected arms have summed b at most \(O(M)\) by clipping, since \(b=O(M)\) on the list. Thus there are only \(o(M)\) such arms. We may therefore assume \(b\le C D\) at fixed C on a linear sublist. Now [all distances on one path](shortcuts.md) applied to the restricted menus gives a contradiction. This proves (2).

## 4. Which moving estimates are really needed

One can omit (1) on a class of edges of diverging maxima with true consecutive width \(w_f\ge\epsilon p_f\) for some fixed \(\epsilon>0\). Here a true slot's width means the largest difference of endpoints of an interval in its menu. To see this, take any remaining linear list selected at the end of §3 with f of this kind, \(s\to\infty,\ D\ge c' s\). Its largest internal gap is \(o(s)\) by [the mesh estimate for a single slot](../astra63/fan_width_regeneration.md#1-a-scale-sensitive-serial-bound), since the logical scale of a constituent is \(O(s)\) by its two terminal approaches to cycles. Its minimum including the offset is \(o(s)\) by (3).

In one dyadic class \(r\le s<2r\), call the smaller of two maxima \(s_1\) and the larger \(s_2\). Add an interval of width \(w_1\ge\epsilon r\) from the first to the entire second. Its translates overlap. The signed excess of the resulting interval, including both offsets, is at least
\[
                 2w_1-s_1+s_2-2d_2-u_1-u_2
                                      \ge \epsilon r .
\]
Here \(d_2\) is the original minimum before the offset. Further such terms added by overlap increase the signed excess by at least \(r/2\) each. Divide P into disjoint bins of physical diameter at most \(\min(c'/2,\epsilon/10) r\). Each ear goes between different bins. Two parallel edges or a simple circuit in this projection close by turns in the successive distinct bins. This is one simple cycle even when a turn has length zero. Its outside cost is too small for the displayed interval, so the projection is a forest. There are \(O(1+M/r)\) records in the class. Summation gives \(o(M)\), since \(s=O(M)\) on this list. The same pair calculation will work on any disjoint family of bins, with no separate assumption on the spans if the two bins are different.

In particular, without any moving-window input a linear denial of (2) forces a linear subfamily with
\[
     p_f\asymp b,\quad w_f=o(p_f),\quad
              L_f\asymp p_f ,                                    \tag{4}
\]
where \(L_f\) is the largest open logical circumference in the constituents of that slot. Otherwise after the wide test one obtains a linear family with \(w_f+L_f=o(p_f)\), and [uniform windows](../astra63/uniform_windows.md#1-results) gives (1) directly. More precisely, if preferred one can also demand a **fixed positive** failure in (1) on the subfamily of (4), by subselection on the normalized largest defect. A raw realizing \(L_f\) has true width at most \(w_f\) by independent substitution. Its terminal maximum is at least \((L_f-2)/2\) by two approaches to a circuit and at most \(p_f\).

Thus the full assumption used for (2) need only apply on sequences of eligible slots with \(w_f=o(p_f)\) and \(L_f\asymp p_f\). No near-half hypothesis was imposed on arbitrary fixed cheap slots. Nor does this argument require a true adjustment on any step of P.
