# Binary forks and dyadic midpoint tests on the unilateral price images

31 December 2026 UTC. The obstruction here is a positive density of unary ordinary parallel steps with **sublinear**, possibly unbounded opposition prices along candidate binary trees. The previous [bounded-rung argument](costly_row_reflection.md) required regular binary visits on fixed windows. We obtain the needed visits using a second application of its entropy bound, first at self-reflections at many scales and then at reflected pairs of later unary prices. The application to a sparse lower prefix is in [the rigid witness](sparse_rigid_witness.md).

## 1. Setup

Use a sequence with scale \(T\to\infty\) of ordinary derivations below N, allowing subtrees of the following type. The root through maximum is \(O(T)\). Positions are actual raw bodies, not integer labels. Every edge to a retained child specifies one set of admissible movement prices, each accepting every child price, as in [ordinary descent](general_pole_geometry.md#a-maximizing-descent). Movements on successive steps add independently. They need not maximize the parent.

In a tree choose one child at unary nodes and keep two at binary nodes. A binary node is a parallel opening, with the chosen children in its two different alternatives. Any genuine terminal price in one alternative together with any in the other gives a dyadic-free cycle price. In particular the chosen movement choices are valid. Fix one reference advance on every edge. Write \(F_v\) for the sum of the reference advances from the root down to v. Let \(A_v\) be the true through prices of v. Then
\[
           T_v=F_v+A_v\subseteq T_{\rm parent}
\]
along the tree. All these prices lie in \([1,O(T)]\).

The following configuration is impossible. Every leaf has depth at least \(c T\) for a fixed \(c>0\), every visited raw has maximum at least \(c'T\), and on **every** root-to-depth-\(\lceil cT\rceil\) ray one can retain a contiguous segment with the properties below, uniformly on the rays.

* It has \(\Omega(T)\) steps. All but \(o(T)\) of them are plain. A plain step traverses a single raw in a parallel alternative, paying two real unit leads. The sum of the reference advances on the remaining steps is \(o(T)\). At each such remaining step one can independently increase the reference by one or two, with the increment fixed on that step.
* At all but \(o(T)\) of the **unary plain** steps i, the actual opposite branch is either a unit, or has an available even power \(P_i\ge4\) with \(P_i=o(T)\) uniformly. Take \(P_i=1\) at the units. There is a bit r, fixed over the segment, with \(F_i+P_i\equiv r\bmod 2\) at all these sites.

The second property concerns only the chosen ray in the tree. At a binary node either continuation might itself be nonplain. We test binary nodes whose selected outgoing traversal on this ray is plain. Every later raw price available via the chosen child, even using a different admissible movement at an intervening step, is still present in the corresponding whole parent branch.

## 2. Two entropy estimates on the same ray

Use a fair choice at every binary fork, and follow the chosen child at unary nodes. For each integer x in the price range count binary steps u at which x is still in \(T_v\) for the taken child v but **absent** from the other child's translated set. After it vanishes it cannot recur. With L this count, the probability of \(L\ge l\) is at most \(2^{-l}\): at each necessary choice the odds of retaining x are at most one half. Thus one may fix a ray on which
\[
            \sum_x L_x=O(T),\qquad \max_x L_x=O(\log T).
                                                                    \tag{1}
\]
Indeed the first sum has expectation \(O(T)\), and the second follows by a union bound over \(O(T)\) prices, with room to impose both events. These are the elementary [forced-direction estimates](costly_row_reflection.md#1-whole-menus-in-a-common-frame).

If x is retained through the taken child of u and a second price y arises from that branch, then
\[
                      x+y-2F_u\ \text{dyadic}
\]
forces a contribution to \(L_x\). Otherwise x could have been used on the other branch, producing the forbidden physical cycle. The two prices in the taken branch need not be simultaneous. In particular y can be shifted by one available correction of two or a pair of unit corrections at intervening steps. The price x need not be shifted as well.

Take the promised segment on this ray. First suppose it contains a plain uninterrupted stretch of \(\Omega(T)\) steps. Restrict to that stretch. If the common parity is the one at units then all unary steps there, apart from \(o(T)\), are units. Two successive such units are impossible by a square. Section 5 below settles that case. Otherwise all but \(o(T)\) unary steps in that stretch have even powers. In the other case, pass to a subsequence where the longest plain stretch has length \(o(T)\), keeping the whole promised segment. Thus §§3–4 below use either a pure stretch with only powers at the tested unary positions or a mixed segment whose longest plain stretch is \(o(T)\).

## 3. Self-reflections pin down the unary set

For every step j put \(s_j=\lfloor(F_j-r)/2\rfloor\). On an interval of \(\Theta(T)\) integer sites these coordinates cover all but \(o(T)\) positions, with at most \(o(T)\) repetitions, because the plain reference increases by two and all other advances together are \(o(T)\). Keep the unary plain sites with the stated witnesses, removing any repeated coordinates. Put
\[
      S=\{s_i\},\qquad
      U=\{a_i=(F_i+P_i-r)/2\},\qquad
      V=\{b_i=(F_i-P_i-r)/2\}
\]
on the kept unary sites. All three maps are injective. A like-sign coincidence between two prices would give twice the larger power on the two actual oppositions and the actual movements between them. The larger exceeds one, since site positions differ. In every test of two oppositions the price is their sum plus the difference of the corresponding F coordinates, as in [plain parity images](plain_parity_images.md#1-data-and-claims). Within one set a price is not used twice.

Write \(J=\max(1,\max P_i)=o(T)\). Take dyadic D with \(J\ll D\ll T\), requiring also that D dominate the longest plain stretch in the mixed case. Here and below \(a\ll b\) in a scale choice means \(a/b\to0\). There are a diverging number of successive such doubling scales. For example first bound J and the mixed stretch by \(B=o(T)\), increasing B to at least one, then take
\[
                B(T/B)^{1/4}\le D\le T(B/T)^{1/4}.
\]
Trim a constant number of endpoints of this scale list if necessary.

With any a in U consider \(s=a-D\) inside the coordinate interval. Ignore \(o(T)\) values of a per scale for which s lies outside, is a coordinate error or corresponds to an omitted step. If s is neither in S nor an error it corresponds to a binary j much earlier than the index i representing a. Write \(F_j=2s+r+\xi\), \(\xi=0,1\). The price \(x=2a+r\) retained via the actual later opposition then satisfies
\[
                     x+(x+2\xi)-2F_j=4D .                      \tag{2}
\]
If \(\xi=1\), we are in the mixed case. In the pure case all F coordinates here have parity r, since the kept unary sites are nonunits. In the mixed case the distance dominates the longest pure stretch and the **sum** of the intervening nonplain advances need not be \(o(D)\). To guarantee at least two available interruptions, enlarge B in the preceding scale choice to dominate also the **total reference advance of the nonplain steps** of this segment, which is \(o(T)\). Thus between j and i there are at least two intervening nonplain steps. Use one change of two or two changes of one to obtain \(x+2\) as a price from the taken branch of j. The same correction rule applies to all later tests over a coordinate distance comparable with D.

By §2 each binary j from (2) costs a forced choice for x. For the same x, different D give different j. Consequently these binary costs sum to \(O(T)\) **over the whole list of scales**. The coordinate errors and losses are \(o(T)\) uniformly at each scale. As \(|S|=|U|\), averaging over consecutive scales gives one D with
\[
             |(U-D)\triangle S|+|(U-2D)\triangle S|=o(T).
\]
Thus \(U\triangle(U+D)\) and \(U\triangle S\) have size \(o(T)\).

## 4. Midpoints at this scale

Take \(a,b\in U,\ a\equiv b\bmod 2,\ |a-b|\le 2D\). Test the integer
\[
                        s=(a+b)/2-2D.
\]
It lies before both source occurrences by coordinate distance at least \(D-o(D)\). Use \(x=2a+r,\ y=2b+r\) and \(F_j=2s+r+\xi\) if s is the coordinate of a tested binary j. Then
\[
                         x+(y+2\xi)-2F_j=8D .
\]
This is licensed by exactly the same correction rule. For a given x and j the second value b is determined, so all binary cases cost \(O(T)\) ordered pairs in total by (1). Each omitted position costs \(O(D)\) pairs, and points outside the segment cost \(O(D^2)\). Thus except for \(o(TD)\) pairs the displayed s lies in S. As S agrees up to \(o(T)\) points with U and U is nearly invariant under D, the same pair estimate holds with the requirement
\[
                              (a+b)/2\in U .                    \tag{3}
\]

Partition the coordinate axis into bins of D successive integer sites, discarding end portions of \(O(D)\) sites. In each bin view the contained U set as a subset of \(\mathbb Z/D\mathbb Z\). Then except for \(o(TD)\) triples over all bins, **both** solutions z of \(2z=a+b\bmod D\) for a same-parity pair in this bin belong to the bin's U set. Indeed one solution follows by (3). For the other, translate a by D, take the midpoint with b and translate it back by D if necessary. The tested pair distance is at most \(2D\). The errors of the two translations cost at most \(O(D)\) per failed site or midpoint. This argument includes the case that a translated point is outside the last bin by the same end loss.

Every bin has U density at most \(1/2+o(1)\). Indeed for a power \(D'=o(D)\) larger than \(4J\), the sets U and \(V+D'\) are disjoint, since otherwise the two oppositions would give \(2D'\) with a positive separating length. Sites whose U image is in the bin give that many distinct \(V+D'\) images within \(D'+J\) of the bin, proving the bound.

Here is the elementary cyclic estimate ruling out a positive density in the retained bins. Suppose a sequence of subsets of \(\mathbb Z/D\mathbb Z\) has density \(\alpha\) bounded away from zero and one and only \(o(D^2)\) ordered triples
\[
                  a,b\in U,\quad 2z=a+b,\quad z\notin U.
\]
Use U locally for the set in question. Writing \(\alpha_0,\alpha_1\) for the two parity counts divided by D, the normalized total without the last restriction is \(2(\alpha_0^2+\alpha_1^2)\ge\alpha^2\). With \(z\in U\) it is at most \(\alpha^2\), since z,a determine b. Thus \(\alpha_0-\alpha_1=o(1)\) and the restricted count is \(\alpha^2-o(1)\).

For the indicator f of U use Fourier coefficients
\(\widehat f(k)=D^{-1}\sum_x f(x)\exp(-2\pi i k x/D)\).
Every nonzero coefficient in the sense \(k\ne0\) has modulus at most \((1-c)\alpha\), for some \(c>0\) uniform on this sequence. To see this, project onto the direction of the average, with the claim immediate when the average is zero. For a character of order m, an arc of angular width \(2\theta\) accounts for at most \((\theta/\pi+1/m)D\) of the D sites because its m values are equally spaced. At large m a fixed small \(\theta\) therefore leaves a positive fraction of the selected sites outside the arc. At the bounded remaining orders take \(\theta\) even smaller so at most one character value lies on the arc. As D is a power of two, any single fiber of a nontrivial character uses only one parity. Near parity balance again gives the positive loss.

By orthogonality the normalized count with \(z\in U\) is
\[
    \mathbb E_{z,a} f(z)f(a)f(2z-a)
                   =\sum_k \widehat f(k)^2\widehat f(-2k).
\]
The terms \(k=0,D/2\) contribute \(\alpha^3+o(1)\) altogether by parity balance. The others have absolute sum at most \((1-c)\alpha(\alpha-\alpha^2)\) by the preceding estimate and Parseval. This is strictly below what is required for the asserted total. This proves the cyclic estimate.

If \(|U|\gtrsim T\), a positive fraction of the bins have density bounded away from zero and hence from one. The aggregate \(o(TD)\) exception count supplies such bins with \(o(D^2)\) exceptions, contradicting the estimate. Consequently the segment of §§3–4 has only \(o(T)\) unary plain steps.

## 5. Ending the tree

On the resulting segment, all but \(o(T)\) steps are binary plain. In the alternative pure stretch where unary positions are units up to \(o(T)\) errors, at least one of each two consecutive positions is binary apart from the errors already noted. In both cases let v be the node after the last step of the segment, let W be the total physical coordinate advance along it, and write \(Y=A_v,\ m=\max Y\). Both W and m are \(\Theta(T)\).

Use [linear consecutive starts](linear_consecutive.md) with a fixed length 40. Some interval \([u,u+W/10]\) contains \(\Omega(T)\) starts of such runs in Y. Let D be the least dyadic at least \(u+W\). Choose \(a\in Y\) within \(o(T)\) of \(\max(0,D-u-2W)\), possible by [vanishing gaps](vanishing_gaps.md) since \(D-u-2W\le u\le m\). Then
\[
                         W-o(T)\le D-u-a\le2W+o(T).
\]
For each chosen consecutive run \([y,y+39]\) use the integer distance window
\[
                     2l\in[D-a-y-39,D-a-y].
\]
After discarding \(o(T)\) starts these windows are inside \([1,W]\): only sites within \(o(T)+40\) of the left edge u might overshoot W. Each has at least 19 consecutive integers, and the multiplicity of coverage is at most 40. Thus the union has size \(\Omega(T)\). Each distance l in it satisfies \(D-a-2l\in Y\).

The available distances \(F_v-F_j\) from the actual earlier binary plain sites hit this union in \(\Omega(T)\) distinct positions. Indeed discard all windows meeting a nonplain advance, an endpoint of one, or a preceding exceptional unary point. Their total cost is \(o(T)\) since the windows have bounded lengths and multiplicities, and the nonplain advances total \(o(T)\). On each remaining window the positions have spacing two, or at most four in the isolated-unit case. There are \(\Omega(T)\) surviving windows. At each hit, x equal to \(F_v+a\) and the second price \(F_v+D-a-2l\) are in the taken branch of j and give the forbidden sum D after subtracting \(2F_j\). Thus the single x has \(\Omega(T)\) forced choices, contradicting (1).

Only two separate prices in one taken branch were read in these numerics. The actual forbidden cycle at a fork in each entropy test would use two **different** branches. This is a written deduction with the same prior dependencies as the run and mesh theorems.
