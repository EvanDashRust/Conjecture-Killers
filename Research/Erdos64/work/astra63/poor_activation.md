# Absolute-gap control by a sparse set of failed raw terms

29 December 2026 UTC. This extends [linear activation](linear_activation.md) to **arbitrary** genuine ordinary derivations below N. It isolates a remaining exception by actual raw minimum and actual raw maximum. The exceptions are counted on one physical circuit at a time. They need not belong to its own opening if the gap is specified higher in the derivation.

## 1. The bound

Use the [ordinary decomposition](general_pole_geometry.md#physical-bodies-and-decomposition), the absolute \(\gamma\) of [linear activation](linear_activation.md#statement) and \(M\ge3\) bounding every opened logical circumference, allowing a dipole. No raw test is assumed. Call a proper raw occurrence good if it has an interval \([l,2l+2]\), and poor otherwise. In a slot use one chosen l per good occurrence and the actual minimum d per poor one. The baseline of a logical path or circuit is their sum with the actual unit edges and no charge for an identification. It is a true price, though a poor minimum alone has no interval guarantee.

For \(T\ge1\) an integer use
\[
 E(T)=2^{38}T(1+\lceil\log_2(T+1)\rceil).
\]
For \(T=0\) put \(E(0)=0\). On a logical circuit C unpack its slots into their constituent raw bodies and units. Put
\[
   \sigma(C)=\sum_{\substack{i\text{ poor on }C\\p_i>T}}(d_i+1),
   \qquad Q=M+10+4E(T)+\max_C \sigma(C),\qquad X=Q/\gamma .
\]
Here \(p_i\) denotes the actual raw maximum. Sums count occurrences, and the maximum is over all simple logical circuits in all openings.

**Theorem.** Each baseline circuit price is at most \(1025X\). This bounds every consecutive absolute gap of every proper raw menu and slot menu, and of the root's own raw menu. Every good activation may be chosen separately, so this also bounds its lower l. The raw classification threshold can be varied before applying this statement at no other scale cost.

The only dependence on arbitrarily large unactivated occurrences is **the sum of true minima** in \(\sigma\). The final section shows that even in this term only \(O(\log^2(2P))\) exceptions matter, P bounding true raw maxima. Counting these exceptions alone does not establish an absolute bound on M.

## 2. Accounting with a real packet of small failures

On a path or circuit of j logical slots let k be the number of raw terms and u the number of unit edges. Use \(w=u-k\le j\). Define the charged baseline \(a_i=l_i+1\) on good terms and \(a_i=d_i+1\) on poor ones. Write \(A=\sum a_i,\ S=w+A\), so S is precisely the baseline. We have \(a_i\le p_i\) by the ordinary margin. Define \(\sigma\) by the same formula as above on this list, whether or not it is closed.

For any sublist of the charged terms, with sum of baselines \(A'\) and poor charge \(\sigma'\), we can use an interval with lower at most \(A'+E(T)\) and upper at least
\[
                          2A'-\sigma'-E(T).                     \tag{1}
\]
On good terms use their indicated intervals. On large poor terms keep the minimum. Pool just the remaining poor raw terms by [the explicit ordinary sum bound](route_trim.md#an-explicit-interval-loss), which applies to each of these actual menus by its [unit change](spare_unit.md) and its price bound T. Their summed charged upper extreme is at least twice their summed charged minimum, by (1) of linear activation. This proves (1), with a single error even for an arbitrarily long list of small failures. Empty sublists require no error. Make the same choice of interval on this small packet if good terms are then removed from the list.

On a circuit the actual interval after adding w avoids dyadics, and all its prices are at least three. Write D for the preceding power, allowing two. Then
\[
          D<S+E,\qquad 2S-w-\sigma-E<2D,\qquad
                      w>-\sigma-3E                            \tag{2}
\]
with \(E=E(T)\). Consequently \(|w|\le Q,\ D-E<S\le D+Q/2\). We keep the dependence on D only in these **baseline** bounds. The baseline itself need not be in the very same occupied band as the chosen small packet.

Suppose K bounds the absolute gaps of the individual raw terms on a list. Include an optional genuine exterior interval of deficit t (twice lower minus upper), independent of all the terms, and suppose all combined lengths close simply and avoid the dyadics. Allow also the singleton zero exterior when the list is its own circuit. If a subfamily U has enough width reserved by the exterior and the complementary terms, namely
\[
                \text{exterior width}+
                          \sum_{i\notin U}a_i-\sigma-2E\ge K ,
\]
we can add U in full by [switching and addition](linear_activation.md#1-switching-between-activated-routes). In particular
\[
                    \gamma\sum_{i\in U} p_i
                               <t+j+\sigma+3E .                 \tag{3}
\]
Indeed (1) bounds the complement's deficit by \(\sigma+3E\), the fixed w costs at most j, and each absorbed term in charged units contributes at least \(\gamma p_i\) to excess. The sufficient reservation inequality may instead use the actual width of the complement.

## 3. Highest power in a deepest obstruction

If a preceding power exceeds \(1024X\), choose a deepest opening with this property, and D the largest preceding power of any activated circuit in that opening. Every circuit strictly below it has baseline at most \(K=D/2+Q/2\) by (2). The [switching proof](linear_activation.md#1-switching-between-activated-routes) only uses that the baselines are genuine independent prices. Consequently for every raw term in this opening or below, K bounds the true gaps and \(K/2\) bounds some true price from above. These bounds do not require the term itself to be good.

On the chosen circuit, \(D-2Q<A\le D+3Q/2\). A subfamily with charged sum at most \(D/2-4Q\) is absorbable by (3), so its total maximum is at most X. As in the earlier argument, all individual terms with \(a_i\le D/2-4Q\) together have total maximum at most X. Otherwise take a first partial sum exceeding X, of total at most \(2X\le D/2-4Q\). All poor terms belong to this small class. Indeed for large ones \(d_i+1\le\sigma\), and for the others \(d_i+1\le T\le Q\) if present. Thus one or two **good** terms remain.

If one remains, its actual lower l exceeds \(D-2Q-X-1\), hence its width exceeds K. On any circuit of this opening containing its slot one can use that term alone as the reserve, giving total other maxima at most X. Every return outside this occurrence, keeping only the poles of its support, costs at most \(M+2X+1\) by the projection in [the dominant case](linear_activation.md#3-a-single-dominant-occurrence), since the number of other raw terms is at most X. Also \(l\le D+3Q/2\). Hence \(2l+2>D\) but l plus any such return is below \(2D\). Testing both powers as in [the two-unit variant](linear_activation_two.md#one-remaining-term) contradicts [site deficit](site_deficit.md) after pruning both leaves when necessary. This also works at a dipole since outside a raw occurrence on a branch the two flanks lead to the other branch. The true graph used for the deficit bound is simple.

## 4. The mixed descent with poor terms present

If two terms remain, take one of them Y. Its charged lower is in \((D/2-4Q,D/2+6Q]\). Activate everything else as in the chosen circuit, including the same small packet. The exterior interval \([L,U]\) satisfies
\[
               D/2-7Q\le L\le D/2+7Q,\qquad
                           t=2L-U\le 2Q .
\]
Indeed its lower is that of the chosen circuit minus \(l_Y\), and its deficit is bounded by \(w+1+\sigma+3E\). Define
\[
                 r=D-U-1\le16Q,\qquad s=D-L+1\ge D/2-7Q .
\]
All prices of Y are at most r or at least s. Both classes occur as before, since Y has a price at most \(K/2\), and \(l_Y+L>D\).

Take [a deepest occurrence with the two classes](linear_activation.md#4-the-half-scale-pair) attainable after the same fixed nonnegative shift \(F\le r\). Every one of its logical terminal routes is wholly on one side. Choose a high and a low route differing on one simple circuit. The high route has \(j'\le M+r\le17Q\) slots. Crucially, its poor charge is at most
\[
                          \sigma'\le2r+Q\le33Q.
\]
Indeed all shared slots lie on the low route. Their total uncharged minimum is at most r, and \(d_i+1\le 2d_i\) there. The other slots are on that one circuit. This is why we may use a maximum of circuit charges rather than postulating any bound on a full logical path.

The new exterior \([L+F,U+F]\) has deficit at most \(18Q\) and width at least \(D/2-9Q\). The high route's charged sum satisfies
\[
                        A'\ge s-F-j'\ge D/2-40Q .
\]
In fact its baseline with the shift F is a genuine option, hence high, and the charged join correction is at most \(j'\). Every subfamily of charged sum at most \(D/4\) is absorbable. The remaining sum is at least \(D/4-40Q\), paying the reservation error \(\sigma'+2E\) and the difference between K and the exterior width. By (3) the subfamily has total maximum at most
\[
                   (18Q+17Q+33Q+3E)/\gamma \le 70X .
\]
By taking first partial sums again, all terms of charged lower at most \(D/4\) have this same collective bound, since \(140X\le D/4\). One larger term is necessary. Two larger terms would pay for one another's absorption, contradicting their size.

Use a true price at most \(K/2\) on the sole larger one, and keep all the others at their baseline choices. This yields a shifted price at most
\[
                     16Q+17Q+1+70X+K/2<s .
\]
It is low on that same high route, impossible. This completes the proof by (2) and the switching argument. In particular it covers arbitrary failed descendants, without identifying any of their fictitious completions with physical edges.

## 5. Sparsity and simultaneous physical witnesses

Let \(P\ge2\) bound all proper raw maxima. In a derivation with any proper occurrence take the bounded ordinary donor of [donor trimming](donor_trim.md#setup), of order v and minimum a. Write \(R=v/(a+1)\). This is the order-based ratio, so no new fresh-copy license at an unknown finite minimum is required. With a uniform finite threshold \(T_0\), every raw term of price \(p_i>T_0\) satisfies
\[
                               p_i\ge4R(d_i+1)
\]
by [physical detour divergence](physical_detour_diverges.md). Indeed the donor order is absolutely bounded. This threshold is not evaluated.

One may take the exceptional list in donor trimming on **individual raw occurrences**. Here is the order check. On a circuit of j slots take any sublist U of these large terms with \(p_i\le H\). Apply explicit addition to U and retain the other \(k-|U|\) terms as whole raw bodies. With all u units present, the excess units above one per retained body are at most \(j+|U|\). The [order-based comparison with arbitrary fixed units](donor_trim.md#a-version-independent-of-slot-boundaries) therefore gives
\[
     \sum_{i\in U} (p_i-Rd_i)
           \le (R-1)(j+|U|)+(R+1)E(H)+3v .
\]
The supporting order bound follows by keeping the entire omitted bodies, the units and actual maximum passages on U. If the trimmed interval is empty, the same inequality follows from the endpoint error bound, or by using the singleton sum of minima when within that error. By the factor four we may move the \(|U|\) term to the left and obtain
\[
                           \sum_{i\in U}p_i=O(j+E(H)+1).
\]
Using \(H=\lfloor j/(1+\lceil\log_2(2P)\rceil)\rfloor\) if positive, then counting the remaining dyadic shells as in [the trimming calculation](donor_trim.md#trimming), all but \(O(\log^2(2P))\) of the terms above \(T_0\) cost \(O(j)\) in total maximum.

In consequence, for every \(T\ge T_0\) and for a list \(\mathcal F(C)\) of at most \(O(\log^2(2P))\) exceptional **poor** raw occurrences on each circuit, we have the bound
\[
  \boxed{\displaystyle
      \max\{\text{absolute gaps},\ \text{circuit baselines}\}
               = O\left(M+E(T)+
                    \max_C\sum_{i\in\mathcal F(C):\, p_i>T}d_i\right).}       \tag{4}
\]
The constant is absolute. Bounding the true maxima or high-degree incidences of different circuits simultaneously is not needed here.

In the notation of [unrestricted true pricing](no_raw_prices.md), \(\log P=O(\log^4(2M))\) can be used here with an absolute coefficient. Thus if all failed two-unit bodies in a sequence have uniformly bounded true minimum, all absolute gaps and all the indicated baselines are \(O(M)\), even when those bodies can have large maxima. More generally one may allow their minima to be \(O(M/\log^8(2M))\).

If a particular gap or circuit baseline of size G grows with \(G/M\to\infty\), choose
\[
                T=\left\lfloor c\,G/\log_2(2G)\right\rfloor
\]
for a sufficiently small fixed positive c. Eventually \(T\ge T_0\). The entire \(E(T)\) bill in (4) is below half the left-hand requirement by taking c small enough. On one actual circuit the exceptional poor terms above T must have total minimum \(\Omega(G)\). In particular there is a proper raw occurrence with
\[
           p_i\gtrsim G/\log(2G),\qquad
           d_i\gtrsim G/\log^8(2M),\qquad
                     E(L_i)\le1 ,                               \tag{5}
\]
where \(E(L_i)\) in this last formula denotes the largest interval excess of its actual raw menu, distinct from the integer loss function \(E(T)\). Its order is strictly below the starting body. We make no claim that this one term has the original gap, or that its maximum is at most G. In particular (5) cannot yet be iterated as a contradiction to well-foundedness.

The proof uses written inputs including the previous computer-assisted margins. [Finite controls](check_poor_activation.py) and [receipt](check_poor_activation.txt) test the packet arithmetic and the charged bounds. The actual graph support arguments are not formal proof-assistant results.
