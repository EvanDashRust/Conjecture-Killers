# Logarithmically many visits to omitted vertices

1 January 2027 UTC. This replaces the H optional visits in [the two-fifths argument](expander_two_fifths.md#5-why-at-most-d-optional-visits-suffice) and in [the earlier stable return](expander_finite.md#6-optional-visits-at-distinct-omitted-labels). The two orientations of two real approaches to a repeated label give either a short structural certificate or a positive fraction of all residue **differences**. We need only logarithmically many distinct physical labels to realize the needed residue. The count is separate from the number of ordinary switches used to correct the remaining length.

## 1. The offer lemma

Let \(H\ge3\) and put \(\Gamma=\mathbb Z/H\mathbb Z\). A target T is fixed modulo H. At each stage the history either yields a stopping certificate, or gives a set \(V\subseteq\Gamma\) of individual offers with
\[
        |V-V|\ge\kappa H,\qquad
        T\in\langle v\rangle\ \text{for at least one }v\in V,    \tag{1}
\]
where \(0<\kappa\le1\) is fixed. We can choose one offer and advance. The future lists may depend on the chosen offers, but all selected offers admit independent on/off choices at the end. In at most
\[
        \boxed{(2m+1)\lceil\log_{5/4} H\rceil+2m+1,\qquad
                                m=\lceil 2/\kappa\rceil}         \tag{2}
\]
steps we can reach a stopping certificate or make the target with a subset of the selected offers.

**Growing one batch.** Start at \(S=\{0\}\), the attainable sums in the batch so far. For a residue x write \(d(x)=|(S+x)\setminus S|\), using the set difference here. Then \(d(x)=d(-x)\) and \(d(x+y)\le d(x)+d(y)\) by the triangle inequality for translates. If \(|S|<\kappa H/2\), the mean of \(|(S+x)\cap S|\) over \(x\in V-V\) is at most \(|S|^2/(\kappa H)< |S|/2\), since the sum over all x is \(|S|^2\). Thus some difference \(v-w\) has \(d(v-w)>|S|/2\), and one of its two offers has \(d>|S|/4\). Choose just that offer, giving
\[
                         S_{\rm new}=S\cup(S+v)
\]
of size at least \(5|S|/4\), relabeling if needed. No subtraction is made on a physical path. This gives a batch of at most \(\lceil\log_{5/4}H\rceil\) steps with at least \(H/m\) reachable residues.

**A finite sumset fact.** Let A,B be nonempty subsets of a finite abelian group, with \(0\in B\). Either \(A+B\) is a union of cosets of \(J=\langle B\rangle\) or
\[
                        |A+B|\ge |A|+|B|/2.                   \tag{3}
\]
Here is a proof of the needed weaker form of the stabilizer inequality. Work in J, and consider nonempty U with \(U+B\ne J\). If there is no such U, the conclusion is immediate on each J-coset. Otherwise the minimum k of \(|U+B|-|U|\) equals the corresponding minimum for \(-B\). Indeed \(W=J-(U+B)\) has \(W-B\) disjoint from U, and reflection gives the reverse inequality. Among minimum examples in either direction take one X of smallest size, translate to contain zero and write B for the chosen sign. The opposite example W then gives \(2|X|+k\le |J|\).

Two translates X and Y of this same example which intersect must coincide. With \(I=X\cap Y\), the set \(I+B\) has size at least \(|I|+k\) and is contained in \((X+B)\cap(Y+B)\). If \((X\cup Y)+B=J\), then
\[
                |J|+|I|+k\le 2(|X|+k),
\]
contradicting \(2|X|+k\le |J|\). Otherwise submodularity forces I to attain the same minimum, hence \(I=X=Y\) by size. As X contains zero it is a subgroup, and \(X+B\) contains at least two X-cosets since B generates J. Consequently \(k\ge |X+B|/2\ge |B|/2\). Apply this to any occupied J-coset on which addition to A does not fill the coset. The other cosets do not shrink. This proves (3).

**Finishing in the small quotient.** Produce fresh batches successively. Add each batch sumset B to the cumulative A, initially \(\{0\}\). A batch has at least \(H/m\) options. Unless A becomes a union of cosets of a subgroup of index at most m, its size increases by at least \(H/(2m)\) at each addition by (3). After at most \(2m+1\) batches it is such a union. Previous choices remain independent of the new batch, so this sum is genuinely available. In the quotient by that subgroup choose at each step an offer whose generated subgroup contains T. If adjoining that offer gives no increase, the old sum already contains T since it contains zero and is invariant under that offer. Until then each step increases cardinality, taking at most m additional choices. Each old full coset stays full under taking these unions. This proves even a slightly smaller bound than (2).

## 2. The stopping certificate

Use the fixed stable graph E, modulus H with a nontrivial odd part and potentials \(2\phi=0\bmod H\) of [the routing construction](expander_two_fifths.md#2-choosing-the-integer-and-the-first-contacts). Work on any of its allowed current trials P, with skeleton T, outside explicit list Q of size q and the prescribed buffer access conditions. The desired target is a dyadic of size at least H. In this section T is the skeleton, not the target of §1. Let Y be the labels already used, initially empty.

Use the original deletion and fold charges. Throw out \(O(q\log(2u))\) exceptional anchors, including the endpoints of a maximal matching of failed folds and of links seeing an implicit loss. Work at sufficiently large \(H>h_0\). A link with \(\lambda H\) or more original low sites in its open part is charged as before. Each remaining uncharged link has a passage of length \(l\ge H/2\) with at least \(0.9l\) internal power offers to Q. Their powers w are at most \(8t+2\), with logarithmically many possible values. On the actual passage directed from a pole x, a station at position i has corrected coordinate \(z=\phi(x)+i\bmod H\). Any coordinate z occurs at most \(\lceil l/H\rceil\le3l/H\) times on this link.

A signature \((v,w,z)\), with \(v\notin Y\) the actual last label, is repeated if it occurs on at least two **different** uncharged links left in this trial. Put \(\mathcal Z=\{z:\text{some such signature repeats}\}\).

If \(|\mathcal Z|<H/100\), we have a stopping certificate of the same kind as [the old station charge](expander_finite.md#7-paying-for-all-original-low-sites). Indeed at most \(0.03l\) stations on each link have a coordinate in \(\mathcal Z\). Outside those coordinates every signature to a fresh label is confined to one link. At most \(O(q\log(2u))\) links have \(0.05l\) or more such fresh stations, since each of these links uses at least \(H/60\) signatures, and the total available is \(O(qH\log(2u))\). Add both ends of these links to the exceptions. Every remaining uncharged link now has at least \(0.8l\) station offers to Y. If \(Y=\varnothing\) no such link is left.

When \(|Y|\le H\), the [two-image test along a path](expander_finite.md#7-paying-for-all-original-low-sites) gives \(O(t)\) edges on every simple path of the remaining uncharged T links. In detail, for a lift of length a, take the first dyadic \(R>2(8t+2)\). Form the two images \(i+w_i,i-w_i+R\) along the actual lift. After losing at most one entry per possible conflict pair, at least \(1.2a\) entries remain. Coincidences give power paths between actual labels. As in the cited test, take disjoint rail intervals and nonconflicting arms at each power before using the projection on Y. The excess over \(a+R+1\) buckets is at most \(48|Y|R\). Since each link costs at least \(H/2\), this gives the claimed path bound. The original degree, order and true-lift tests are unchanged. In particular the depth-first separator and marked-deficit arguments apply at this stop.

## 3. Two signs at a repeated signature

In the other case \(|\mathcal Z|\ge H/100\). For each repeated signature choose two distinct links realizing it. By [the four-choice theorem](../two_links.md#1-a-finite-four-choice-theorem) **one choice of opposite signs and one of equal signs** are both usable. For disjoint links at most one of four choices fails. For incident links only the one using the common pole twice is unavailable. These are the tested giant-component choices at the applicable anchor count of the physical trial.

The corrected residues of the two different visits through the same label are
\[
                         2w,\qquad 2w\pm 2z\pmod H.             \tag{4}
\]
Indeed choosing the other pole changes the corrected coordinate from z to \(-z\) since the through length is the sum of the pole potentials. The two arms are disjoint off the label because their links differ, and use only internal passage positions. In particular v must be outside E. Otherwise the **opposite** choice is an E path between distinct E anchors with correction \(2w\ne0\bmod H\), since H has an odd factor greater than one and w is a power of two. Thus the equal-sign choice is also external, including if its own residue happens to be zero.

Let V be the union of the genuine offers (4). Then \(V-V\) contains both \(2z\) and \(-2z\) for every \(z\in\mathcal Z\), so its size is at least \(H/200\). One of the opposite offers generates a subgroup containing the target, since \(\gcd(2w,H)\) is a power of two at most H. We have proved (1) at \(\kappa=1/200\), without any lower bound on the number of *different* powers.

## 4. Actual installation

At a single step select **one** residue from §1 and just one witnessing pair and orientation for it. Use the actual P path between those two starting anchors with both open links suppressed and the two exits to fresh protected trees, as in [the physical optional visit](expander_two_fifths.md#5-why-at-most-d-optional-visits-suffice). Between the two held contacts use either the internal segment or the complementary path via the two arms and v. The unused orientation is not installed. Charge v to Y on making the reservation even if that visit will be disabled in the final selection.

In a completed simple circuit, cut at the two anchors of each enabled visit. All the remaining paths are in E, with the prescribed endpoint residue, so the enabled contributions add modulo H. The closing link itself obeys the E rule. This justifies the on/off hypothesis of §1. It is important that differences in that lemma are a counting device only. In particular a single residue difference of \(2z\) has not been asserted available as a visit.

The procedure uses the lesser of H and the bound (2), by using the elementary opposite-visit procedure whenever H is smaller. Each opposite offer increases the current attainable set by at least one until it contains the target. Thus the number of labels already used is always at most H, as required at the stopping certificate. Fresh trials may change every power, position and pair, since no previous choice is needed in the proof of (1) except the list Y and the guaranteed physical reservations.

The result is an \(O(\log(2H))\) contribution to the **number of renewals** for the optional stage. At the target it still needs the ordinary switches for multiples of H and the final exact-length construction. No new upper bound on the number of ordinary renewals follows solely from this counting improvement.
