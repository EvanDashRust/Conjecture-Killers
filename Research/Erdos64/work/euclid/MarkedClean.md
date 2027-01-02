# Allowing exceptional vertices and two blocked poles

2 January 2027 UTC. In the transfer from a simultaneous physical deletion it is unsafe to exclude a clean-to-clean path that visits an already used vertex of the packing. Here both poles may be such vertices. They are accounted for separately.

## 1. Statement

Use the numerical cutoff N and two-terminal network convention of [CleanPrices §1](CleanPrices.md). Keep the order condition \(|F|+1<N\) and require F dyadic-free. Among its internal vertices designate at most d exceptions E, allowing any of them to be bivalent. Choose a subset U of its poles as blocked, possibly both. Require

> No simple path in F **avoiding U** of length \(2^j-2\), \(j\ge2\), joins two distinct internal bivalents outside E.

We do not require a path between the clean ends to avoid E internally. There is **no** such test on a path visiting U. Put \(k=|\mathcal L(F)|\), the number of distinct terminal lengths. The maximum m satisfies
\[
          m\le B(k,d),\qquad \ln(2+B(k,d))=O(k\ln(k+d+2)).     \tag{1}
\]
For definiteness take
\[
\begin{split}
 B(1,d)&=10^{12}(d+2)^3,\\
 D(k,d)&=10^{80}(k+d+10)^{60}\big(1+B(k-1,d)+B_k\big),\\
 B(k,d)&=10^7(d+3)D(k,d) \qquad(k\ge2),
\end{split}
\]
where \(B_k\) is the clean bound in CleanPrices. The growth assertion follows by expanding the recurrence or taking the maximum of \(B(i,d),B_{i+1}\) at each preceding step and paying a polynomial factor per step.

In a child of the reduced network decomposition, count exceptions only in its open part. A blocked pole cannot be internal in any descendant. An original exceptional interior site that becomes a child pole can be kept as an **unblocked** pole. Its being exceptional concerned using it as a bivalent end of a test, not passage through it. The blocked poles of each child are just its inherited members of U.

## 2. One price

First a rigid skeleton cannot have constant through price, even with arbitrary exceptional sites. In the simple 3-connected skeleton with parent edge xy, take two distinct other neighbors a,b of x. In the 2-connected graph remaining on deletion of x, give every edge a fixed positive representative weight. All y,a paths would have to have the same length, since each could be used after the same x,a choice. Likewise for y,b. This is impossible by the two prefix tests of [CleanPrices §3](CleanPrices.md#3-a-rigid-node-has-at-most-one-saturated-child).

When there are no blocked poles, the constant case follows from clean strands at \(D_0=3000(d+1)\), with no restriction on the number of exceptional sites beyond d. Now block x only. At a series node the part following the first child has no blocked poles and costs at most \(D_0\). This applies to that entire suffix as a network, retaining its actual incidences between successive blocks. The first child is a single edge or parallel. The same applies in each branch of a parallel node since its immediate children are series or edges. At a parallel node every branch has the same price.

In a parallel node with **zero** exceptions and x blocked, suppose its price m is at least 2048. Choose a power \(D\in[m/4,m/2]\). At every price greater than D there are at least two alternatives. Each must be a series node with first child parallel, retaining x. Otherwise the price is at most four, since its following suffix is a single path of at most three edges by clean strands. Use just two alternatives each time and descend to their first children. The other pole moves along a real constant path of length one to three. Its interior consists of genuine bivalents. The moving side alone gives a binary tree as in [ForkDepth §1](ForkDepth.md#1-marks-at-a-prescribed-depth). Its edges avoid x, so the required distance exclusions hold. Descend to the first price at most D on each ray. A parallel node of price D would have two independent choices giving a \(2D\)-cycle. Therefore every ray has a subdivision site at **exactly** depth \(m-D\). This violates the probability bound \(256/(m-D+2)<1\).

With d exceptions at a parallel node of price above \(D_0+1\), each alternative again consists of a first parallel node followed by a part costing at most \(D_0\). Select an alternative whose continuing parallel node has at most half as many exceptional open sites, by disjointness. Within at most \(d+1\) such steps the price has dropped to \(D_0+1\) or below, or the moving subtree is free of exceptions. The initial series case costs one additional \(D_0\). Thus a single blocked pole costs at most \(2048+(d+4)(D_0+1)\). With both poles blocked, in a series node at most its first and last child need the one-pole bound, and the intervening portion, when present, costs at most \(D_0\). At a parallel node take just one of its equal alternatives and apply this rule. These costs meet \(B(1,d)\).

## 3. Rigid estimate with exceptions

Use [RigidPrices](RigidPrices.md) with the same optional omission and half-price guard, replacing K there by \(k+d+10\). Its conclusion still holds with the constant \(10^{70}\) and that replacement. Here are the changes, including the locations at which the blocked-pole restriction is needed.

* Compute \(r=\lfloor u/(10^6 K^5)\rfloor\) with the new K. Exclude all physical P positions within \(2r\) of either pole. Charge at most \(4r+2\). The short links and the long matching are counted as before, since their price tests never use a clean distance rule.
* Exclude all contacts of each Z whose interior portion, including the expanded incidences to P, contains an exceptional site. There are at most d such components. Exclude the ends of each chord expansion with an exceptional open site, at most \(2d\) ends. Also exclude exceptional anchor sites themselves. A remaining good anchor is full after the optional omission unless it is one of the two already excluded ends.
* In the one-far-tip test, both near tips avoid the poles since the considered anchor is away from the terminal margins. No original pole lies in the Z interior. The subtest with the far tip removed therefore **contains no blocked pole**, even if that tip had been a blocked pole. Every original bivalent inside is clean. The same \(k^2\) charge and the same ordinary constant-price lemma apply there.
* On P, charge the internal sites of the nonconstant links, those containing exceptions and those incident to a blocked pole at a total cost at most \((k+d+2)B\). Every remaining constant link is a clean path of length at most three. At a remaining uncharged anchor the possible exact chord of price at most \(B<r\) misses both poles, so its expansion is a clean path as well. The two- and six-edge exclusions on any unpaid triple therefore avoid the blocked poles. To be precise, the chord paths used there stop at the farther internal bivalent without passing the opposite anchor. Every additional visit in those tests is on the unpaid triple.

The added terms before the final factor three are at most \(4r+2+d(k+1)+3d+(d+2)B\). They fit inside the same constant and exponent. This proves the claimed marked rigid estimate.

## 4. Larger counts

Induct on \(k\ge2\), with d fixed as an upper allowance. The translation and two-saturated-child test of CleanPrices §§2–3 are unchanged. At a cardinality-k node with no saturated child, every child maximum is at most \(B(k-1,d)\). At a series node there are at most \(k-1\) nonconstant children. Also count separately children containing an exceptional open site or touching a blocked pole, at most \(d+2\) more. The remaining consecutive runs are chains of clean paths. Each exceptional join can break a run once, at a total of at most d joins. Away from these breaks a run has length at most three. Thus the maximum costs at most
\[
                 (k+d+2)B(k-1,d)+3(k+2d+4).
\]
At a parallel node use the largest child bound and at a rigid node use §3. These prices are at most \(D=D(k,d)\). As in the clean proof, following saturated children preserves the entire decrement set. Every width is at most D and every rigid maximum is at most \(2D\) by the one-edge omission.

At a series node with a saturated child all other children have constant price. Both flanks together cost at most D by the very same count on the other children and joins. At a parallel node of price above \(5D\) every child has k prices and is series. In that series child a saturated grandchild is compulsory, with maximum at least the incoming maximum minus D. This grandchild is parallel by reduction and the rigid bound. Each fork therefore has at least two possible continuations. Their open parts are disjoint. Both flanks together advance by at least one, but either side might have zero movement.

If the root is series first pass to this large parallel case at cost at most D, or finish below \(6D\). While there are exceptional open sites there, choose a continuation with at most half the number of such sites. After at most \(d+1\) steps at cost at most D each, stop at price at most \(5D\) or reach a node with zero exceptional open sites.

* With no blocked poles, CleanPrices applies, giving maximum at most \(B_k\).
* With both poles blocked, one further step at price above \(5D\) leaves at most one of them, because a series child has at least two links.
* With one blocked pole x and zero exceptions, suppose the current maximum \(m'\) exceeds \(10^5D\). Choose a power \(D'\in[m'/4,m'/2]\). At every node above \(D'\), each continuing grandchild must still have x as pole. Otherwise its clean maximum is at most \(B_k\), whereas it lost at most D. The opposite flank is therefore positive, and it is a constant path, clean with no blocked pole, of length at most three. Take two branches at each step. As in §2 the moving sides are a genuine tree avoiding x. At the first maximum at most \(D'\) the maximum cannot be \(D'\). Even at that node its price exceeds \(5D\), so **two** parallel alternatives attain that maximum. A tie at \(D'\) produces a \(2D'\)-cycle. Every ray would therefore meet a marked subdivision site at depth \(m'-D'\), again impossible by ForkDepth §1.

The total bound is at most \(B(k,d)\), as claimed. The one-sided argument does not require any degree assertion at the blocked pole. These are physical networks of order satisfying the strict guard, not graphs formed by adjoining formal closing edges to the numerical test.
