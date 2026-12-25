# Exact cycles on a chain with unbounded mean cost

Take a chain of two-root slots with simple simultaneous dyadic-free fold at z as in [long folded paths](long_folded_path.md). The successive anchors are distinct and have no degree requirement. All other sites have degree at least three counting their edges to the labels. Use the one-defect tests of that note through \(100\max B_i+100\), where \(B_i\) counts the sites in slot i including roots and attachments but excluding z.

Require only that every slot allow a passage of length at least **two**. A unit alternative is allowed. Let r count the slots having at least one label incidence from the interior or an attachment. For \(r>0\) write
\[
                 M=\sum_{\text{all slots}} B_i,\qquad K=M/r.
\]
Then for an absolute C,
\[
                     \log(2r)\le C(1+\log K)^2 .
\]
In particular the mass per labeled slot grows at least as \(\exp(c\sqrt{\log r})\) for large r. There is no common modulus assumption, identical-type assumption or degree bound. This is a written argument. It uses the pole and physical spoke constructions from [nested power spokes](nested_power_spokes.md) but does not require its numerical recurrence. A real common z yields a physical graph statement. See section 4 for several labels.

## 1. Large periods have a mass cost

First consider any consecutive run with mass W in which all within-slot through differences are divisible by h with \(g=h/\gcd(h,2)\ge1000\). The case of only constant prices qualifies with arbitrary h. Write j for the number of **all** slots in the run. We claim
\[
                              W\ge c j^{8/7}.                \tag{1}
\]

Use the [passage rule](long_folded_path.md#choosing-the-actual-passage) with H replaced by h. It only uses congruence until the estimate for chain anchors. Write \(t=\sum l_i\) for the length of the selected path. In each slot with \(l_i<g\) no interval can have been charged by either the rigid or the short unused arm rule. A length of one or two can only occur for a bare path of that length. In fact a rigid decision pays at least g. At a traversed parallel decision with chosen length at most two, its chosen arm would itself be a bare path of length at most two by descent, since the decomposition is finite. The rule picks the arm with larger maximum, so the two arm prices would have to agree by congruence, contrary to simplicity or square exclusion. Without these decisions only series links remain. Thus \(l_i\ge2\) by hypothesis.

Put \(T=\sum_{l_i\ge3} l_i\). At most \(16T/g\) positions strictly inside slots are excused by the laminar count applied separately to slots of length at least three. Each other internal position i has a power spoke to z. Their total length is at most \(2W\), by charging edges at their starting sites toward z. Only spokes assigned the same unused arm can share sites before z, and these exceptions form a matching.

Set \(L=\lceil\sqrt W\rceil\). Discard spokes of price above L, losing at most \(2W/L\) positions. For a power \(4L<C_0\le8L\) use the two entries
\[
                          i+a_i,\quad i-a_i+C_0
\]
at each retained physical coordinate i. Equalities require a dyadic at z except at a matched pair. A matched pair can lose at most one value. Same-list equalities have separation below L, cross equalities above \(2L\), and two same-list equalities on the same pair are incompatible. In a slot of length three not even a matched pair can lose a value. Its gap would be one, impossible for a difference of two powers both at least two (unused-arm spokes), or a cross equality.

Before subtracting omissions, the available count per slot allowing for all possible collision losses is therefore 2 for length two, 4 for length three, and at least \(3(l_i-1)/2\) otherwise. This is at least \(l_i+l_i/8\) when \(l_i\ge3\). Each omission costs at most two. Since the integers lie from 1 to \(t+C_0\),
\[
               t+8L\ \ge\ t+T/8-32T/g-4W/L.
\]
Thus \(T=O(\sqrt W)\). In a chain with all minimum prices at least three this already gives the stronger quadratic mass bound. The slots with selected length two form \(O(\sqrt W)\) runs. Each such run of mass V has \(O(V^{3/4})\) slots by [two-edge rows](two_edge_rows.md). Summing by Hölder gives \(j=O(\sqrt W+W^{1/8}W^{3/4})\), proving (1).

## 2. Finding a switch and two closing contacts

Choose \(R=\lceil K\rceil+R_0\) with \(R_0\) a sufficiently large absolute integer. Split the chain in order into blocks of \(R^{72}\) **labeled** slots, retaining the intervening unlabeled slots. Use disjoint consecutive blocks by cutting just after the last counted slot. If \(r<4R^{72}\), the result already holds. Otherwise at least \(r/(2R^{72})\) full blocks have mass at most \(R^{74}\). Call these affordable.

Inside an affordable block ignore slots with order above \(R^{24}\). Among the others call a positive absolute price difference frequent if available in at least \(5R^{24}\) distinct slots. Temporarily set aside every small slot offering any nonfrequent positive difference. At most \(R^{50}+5R^{48}\) slots are ignored or set aside. There remain at least \(R^{72}/2\) labeled slots in at most \(2R^{50}\) runs.

The frequent list is nonempty and its gcd h satisfies \(h<2000\). Otherwise (1) applies to every remaining run, so by convexity the mass is at least
\[
            c(R^{72}/2)^{8/7}/(2R^{50})^{1/7}
                 =\Omega(R^{72+22/7})>R^{74}.
\]
An empty list would leave only constant slots, giving the same contradiction. The runs must also contain a nonconstant slot by the constant case.

For \(h>2\) choose a remaining nonconstant slot. Its entire price list is congruent modulo h. Use [two endpoint residues](two_endpoint_residues.md) to obtain a passage and two internal positions s,t with spokes of prices a,b to z such that
\[
                       (t+b)-(s-a)\pmod h
\]
occurs at arbitrarily large powers. For \(h=1,2\) instead choose any remaining labeled slot. Take a through path and a spoke from an internal position, setting \(s=t\) and \(a=b\). This is possible by choosing a passage through an internal site with a label edge or with a labeled attached component. Every internal site of the through graph lies on some passage by its 2-connected completion. The even correction \(2a\) has the required residue. No power condition on a is needed in this case. Reserve that slot. All four numbers \(s,t,a,b\) are bounded by \(R^{24}\).

Use other small slots of the block to make a switch of exactly \(+h\) on the through route. As in [fresh core closure](fresh_core_closure.md#3-switching-resources-with-changing-frames), write h as a signed sum of at most \(2R^{24}+2\) frequent differences. Use a shortest walk modulo the smallest frequent number, followed by correcting with copies of that number. Greedily assign separate slots offering the specified differences, avoiding the reserved slot. The signs determine which way to set the base. Use arbitrary passages elsewhere. The switch may use positions on both sides of the reserved slot. We use a block for its switch **or** for a closing contact.

## 3. Exact length

Concatenate the bases, with arbitrary passages elsewhere, into a simple path of length at most M. Write x for the coordinate of the start of a reserved slot. Color affordable blocks by the triple
\[
                      (h,\ (x+s-a)\bmod h,\ c=(t+b)-(s-a)).
\]
There are \(O(R^{24})\) colors. In a largest class keep every other occurrence as an endpoint block and leave the intervening ones available as switches. The number m of endpoint blocks is at least \(c_1r/R^{96}\). We can assume \(m\ge2\) since otherwise the result follows immediately.

Take the marks \(x+s-a\) in this order, and translate the first to zero, giving \(F_0,\ldots,F_{m-1}\). These are strictly increasing. Indeed between successive endpoint blocks there is at least one whole affordable block with \(R^{72}\) labeled slots, while the offsets have magnitude at most \(R^{24}\). Their span \(T\le M+2R^{24}\) gives density \(\rho=m/(T+1)\ge c_2 R^{-97}\).

For each \(i<j\) all lengths
\[
                       F_j-F_i+c+hv,\qquad 0\le v\le j-i
\]
are realized by simple cycles in the fold. Start at z and go to s in endpoint block i, follow the path to t in endpoint block j, and go back to z. The base cost is exactly \((x_j+t_j+b_j)-(x_i+s_i-a_i)\). The use of two different endpoint blocks makes these spokes disjoint outside z, regardless of whether the two proposals in a single block intersect. No passage uses z. Between successive endpoint blocks an intervening same-color block can be used for a change. Use v of these. The choices are independent and retain their actual ends. The physical passages in the endpoint blocks are unchanged.

Consider powers D with \(D\equiv c\pmod h\). Every displayed length has this residue because the marks agree modulo h. Eligible exponents have bounded gaps above an absolute threshold since \(h<2000\) and this residue recurs arbitrarily late. Apply the [integer selection lemma, sharpened count](discrete_scales.md#sharper-dependence-by-counting-at-nested-scales) with increment h and correction c (possibly negative). If no dyadic occurs, the number of eligible powers from \(\max(4,2|c|,32/\rho)\) to T is at most \(O((1+\log(1/\rho))^2)\). All exponents below the threshold cost \(O(1+\log R)\) choices. Thus \(\log(2T)=O((1+\log R)^2)\). Since \(m\le T+1\), this proves the claim.

## 4. Physical reading

With a single actual z the cycles just constructed are physical. With several original labels, in a dyadic-free host a forced fold cycle must open between **two different actual labels**, at exactly the same price. Consequently disjoint chains satisfying the size conditions that force a fold cycle, with disjoint interiors even at their anchors and access only to a common external label set Y disjoint from every chain, number at most \(O(|Y|\log(2n))\) in an n-vertex host. Use the [equal-price projection](folded_spacers.md). This application requires no identification of labels between different chains.

No estimate here forces arbitrary contacts to lie in an ordered chain, controls gaps consisting of bare unit links, or permits a second visit to the apex on the same cycle.
