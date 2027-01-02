# A common price count along reversed or repeated labels

2 January 2027 UTC. We apply the [certified-price count](../../astra63/arm_complements.md) to the actual arms of [the sparse case](radial_affordable_sparse.md). Labels on the original route may have arbitrary multiplicities. In a reversed list their changing locations supply a second rail of the physical cycle. The count needs no common endpoint for that list.

## 1. The finite setup

In a 3-connected simple T with terminal marker e, mark some links other than e. Put \(k\ge2\). Every simple path between the marker ends in \(T-e\) with at most U edges has fewer than k marked links. Take such a path P of length m. Let h labels be actual sites of T, on or off P. Take a list of arms from **different** nonlabel P sites to labels, with their interiors off P and all labels. Require every arm to be a simple path in \(T-e\) of length at most t containing at least one marked link, and to use no P edge. Distinct arms are vertex-disjoint except for possible common final labels. Require
\[
                          m+(2k+2)t\le U.                       \tag{1}
\]

Suppose also that P and all arms expand to genuine physical paths, the arms private off P and their labels, and that their union is simple and dyadic-free. Fix one expansion of P with length M, writing \(x_i\) for the **physical** coordinate of the start of arm i. Each arm i has its own length list \(A_i\), with the same endpoints in every choice. All supporting open portions avoid one another and P even when arbitrary choices are made. For \(B\ge1\) let \(c_i(B)\) count its prices in \([1,B]\) having **any** partner at this arm giving a power of two, including two. The partner may cost more than B and the two prices can coincide.

Discard \(O(kh)\) starts at off-P labels, retaining a list I containing **every** start at a label on P. For one absolute coefficient C, simultaneously at all B,
\[
       \boxed{\displaystyle
        \sum_{i\in I}c_i(B)
            \le Ck(M+B)\ln(2k).}                            \tag{2}
\]
Here m is the original logical length, and endpoints of labels on P have their actual coordinates on the fixed lifted P. Finite prices of genuine arms are used without any assertion of a uniform bound on their true maxima.

## 2. Off-P labels

Choose disjoint closed intervals of P joining two starts each at the same off-P label, using each label only once among chosen intervals. There are fewer than k such intervals in any selection. Otherwise make k such substitutions on P, traversing both arms through the label at each choice. They are disjoint on their entire supports by the different labels. This gives a terminal path with at least k marks through cost \(m+2kt\), impossible.

Make the choices greedily from left to right. At each step among all unused off-P labels take the earliest second appearance still to the right of all previous intervals. Each skipped initial stretch contains at most h starts at unused labels, as does the final suffix. Consequently all but \(O(kh)\) starts at off-P labels end at the fewer than k chosen labels. Retain just these labels for that part of I.

At one such label the images \(x_i+a\) of all the counted prices a are distinct. For if \(x_i<x_j\) and \(x_i+a=x_j+b\), take a partner of a at i, take b at j and use the P segment between them. The two arms meet only at the common label. The simple cycle has price equal to a plus its partner, which must be at least four since this simple cycle has at least three edges. The images have range of size at most \(M+B+1\). This proves the contribution \(O(k(M+B))\).

## 3. Labels on P

For each such arm take the nonempty interval of **edges** of P between the label and the start. Any disjoint family of these intervals has size less than \(2k\). Indeed the intervals in alternate positions in their order have disjoint vertex sets, giving disjoint single-arm substitutions if the original size is at least \(2k\). Hence fewer than \(2k\) P edges hit all intervals, by greedily taking the last edge of the earliest finishing remaining interval.

Bisect P at the median of these hitting edges, assigning all intervals containing it to this cut. Recurse in the two remaining disjoint vertex intervals using their remaining hitting edges. All arms are assigned in \(O(\ln(2k))\) depths. Within one cell at a given depth each assigned arm has one end on either side of the cut.

Fix a cell. Consider the largest number b of assigned arms with their left and right tip coordinates **both strictly increasing**, ignoring which tips are the labels. For any odd number up to b we obtain a replacement in this cell with at least that many marks. Start at the first left tip, cross the chosen arms in increasing order and exit at the last right tip. The joins use the right rail after each odd crossing and the left rail after each even crossing. The two rails are disjoint and the used intervals on each are disjoint by strict monotonicity. These particular arms are disjoint including tips. The outer flanks of the cell still reach the earlier and later P portions.

At each depth the sum of b over cells is less than \(2k\). Otherwise, in each used cell round down to the greatest odd number at most b, retaining at least half in total. Trim to the first cells reaching k, shortening the last odd list if necessary. The total can be taken at k or \(k+1\). These simultaneous substitutions cost at most \(m+(k+1)t\), since the closed cell intervals of vertices are disjoint. This contradicts the terminal cap.

Within a cell separate the two orientations. Reverse the coordinate axis if needed so the starts precede the labels, writing \(x_i\) again for the start position and \(y_i\) for the label position in that orientation. List by increasing \(x_i\). Partition into at most b lists with weakly decreasing \(y_i\), by recording the length of a longest strictly increasing subsequence ending at each index. Write
\[
                            s_i=x_i-y_i.
\]
In each resulting list these numbers increase strictly. The two rail portions for \(i<j\) have total length
\[
                   x_j-x_i+y_i-y_j=s_j-s_i.
\]
They are disjoint since the cut separates them. When \(y_i=y_j\) the second portion is just one actual label. Thus for any choices \(a\in A_i,\ b'\in A_j\) there is a genuine simple cycle of price
\[
                          s_j-s_i+a+b'.
\]
One uses the first arm, the label rail, the second arm in reverse and the start rail. The statement includes a singleton label rail, and the distinct arms have no open sites on either rail.

As in §2 the images \(s_i+a\) of counted prices are injective throughout this list, using the partner of the first price at a collision. The range size is at most \(M+B+1\). The summed number of lists in both orientations at one depth is below \(4k\). This proves (2). In particular no sum of several separate continuations at one hub was used. The ordering argument pays for all labels on P even when a single pair of labels never repeats.

## 4. Which arm prices extend to a short terminal path?

In [the sparse case](radial_affordable_sparse.md), use one P expansion at its slot minima. Thus \(m\le M\le m+kR\). For the following application omit at most h starts, those with a sole arm at an off-P label. We can use the full family for this omission, including arms dropped in §2. The bound (2) applies to every surviving sublist of I.

Every remaining arm i has one fixed external continuation extending **all** its true prices to terminal prices of this rigid occurrence, with the rest of the price at most \(M+tR\).

* At a label on P use the arm as a substitution between its tips on P.
* At a repeated off-P label use a second arm to that same label at its minimum and retain the P flanks outside the two starts.

These are simple terminal paths, since the open portions are private and the second case does not visit any point of P at the common label. Every link on the arm also has this property individually with outside payment at most \(M+2tR\), by minimizing the other links. This property concerns one occurrence at a time. The first case may skip a considerable part of P, and the second consumes the common label once.

Thus with \(D\gg (m+2t)R\) in the sense of a diverging ratio, in the [affordable rigid reduction](radial_affordable_rigid.md) each arm of this sublist inherits the absence of an interval of width k up to \(D/2\). Indeed the additional frozen flanks used to expose the rigid occurrence cost \(o(D)\). If the arm is a series of links one may count the total number of nonbare links as strictly less than k, using the cheap choices on the terminal witness at (1). This uses its logical cost through U irrespective of the actual maximum prices.

As a further consequence, when the number of starts is \(\Omega(m)\), \(kh=o(m)\), \(kR=o(m)\), and \(B=O(m)\), one can keep \(\Omega(m)\) starts with
\[
                             c_i(B)=O(k\ln(2k)).
\]
For instance this counts all prices lying in any integer interval in the arm below B that admit any dyadic complement in the same menu. If \([l,u]\) is such an interval of available prices with \(e'=u-2l>0\), take the least power at least \(2l+e'/2\). It is at most \(4l+e'=2u-e'\), so reflection gives at least \(e'/2-O(1)\) counted prices. The count by itself gives no power-price lower bound on a particular term when its extension contains a nonzero approach.

## Finite controls

[The regression script](radial_sparse_check.py) and its [receipt](radial_sparse_check.txt) test single-deletion repairs, private stopped residual traces including reversals, median hitting-edge cells, repeated and reversed label lifts, certified price images and exponent margins. These synthetic fixtures need not satisfy the dyadic exclusion. They check the indicated finite operations.
