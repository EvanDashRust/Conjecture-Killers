# Tests against false transfers

## 1. Two nearly half-full numerical menus can protect each other

This is an **arithmetic** example. It refutes several proposed sufficient spectrum tests without asserting that they are realized by genuine receivers. It even allows a growing common uncertainty in the cost of an exterior connection.

Let \(M=2^m\), \(w=\lfloor\sqrt M\rfloor\), m sufficiently large, and \(P=M^3\). In **each** list include the integers of \([M,P]\) whose residues modulo M lie in
\[
                         [4w,M/2-4w].
\]
For every dyadic \(D\in[2M,P/2]\) also include \([D-w,D+w]\), in A when the exponent is even, in B when it is odd. Then
\[
               \boxed{\qquad (A+B+[-w,w])\cap
                           \{4,8,16,\ldots\}=\varnothing.\qquad}       \tag{1}
\]
Every tested sum exceeds M and would need residue zero. Two ordinary residues with the extra shift sum to a number between \(7w\) and \(M-7w\). An ordinary and a special residue with that shift sum to a number between \(2w\) and \(M/2-2w\). Two special centers are **different** powers, so their sum is at distance at least the smaller center from the nearest power. The perturbations cost at most \(3w\). This proves (1) on the entire line. Using equal exponents for the two inserted lists would invalidate it.

Both menus have the following features simultaneously.

* The minimum is \(M+4w\), the maximum \(P-M/2-4w\), the ratio tends to infinity and both maxima agree exactly.
* The largest adjacent gap is at most \(M/2+8w\), vanishing relative to the maximum. Every attained price lies on a full interval of width at least \(2w\), including at every inserted power. The regular interval widths are \(M/2-8w\). They are **just short** of bridging the opposite largest gap. Their width divided by that gap tends to one.
* Each fixed shift of a dyadic price occurs in both lists at arbitrarily many scales, with the power depending on the list. At every sufficiently large internal dyadic center in the range, one list has a certified band of consecutive shifts.
* On every integer range I within the populated range with \(|I|/M\to\infty\), either menu has relative density \(1/2+O(w/M+M/|I|)\). Each full residue period has the regular block, and at most two extra pieces of \(2w+1\) points. Both lists hit **every residue** modulo every fixed modulus once m is large. Independence of a *given fixed* number of unit variants does not disturb (1).
* At every adjacent gap \(a<b\), \(b<2a\) for large m. In particular the scalar all-gap requirement \(P_{\rm actual}\le2a+3(P_{\rm actual}-b)+2e\) is met even with \(e=0\). The same holds with the endpoint taken anywhere later in the list. There is no macroscopic gap near its top.

Thus a simultaneous pair of lower-density bounds approaching one half from below on large windows, comparable maxima, huge ratios, abundant individual power shifts, and all small relative gaps do not by themselves give a dyadic cross sum. One needs the *actual* price overlap, as in [TwoShoreMenus](TwoShoreMenus.md), or a stronger input on supports or phases. This nonsolution need not pass the full graph surgery or signed tests.

## 2. The obstruction persists for many scattered permitted residues

Here is a different numerical control. It uses \(M=2^m-1\), so a power has a nonzero, rotating residue. Represent residues by cyclic m-bit strings, using all zeroes for zero. Let \(s(a)\) count adjacent bit changes around the circle. Negating a nonzero residue complements its string, so \(s(-a)=s(a)\). Adding any one power changes s by at most two. Starting at its bit, the carry changes a run of ones to zero and the next zero to one. Only the two boundary transitions can change in number. In the all-ones outcome the value represents zero and has the same transition count. This also treats zero as input.

Take \(w=m,\ L=\lceil\log_2(3w+1)\rceil,\ J=2L+4\). Start with
\[
          A_0=\{a:s(a)\le m/2-J\},\qquad
          B_0=\{b:s(b)\ge m/2+J\}.
\]
Their sums avoid every power residue with any perturbation of magnitude at most \(3w\). Indeed \(b=-a+2^i-t\) would change the number of transitions by at most \(2+2L\). Each list has density \(1/2-O(J/\sqrt m)\). There are \(2\binom mj\) strings with j changes for even j, none for odd j, and one redundant code for zero. Symmetry or the alternating binomial partial-sum identity gives the central split up to \(O(1/\sqrt m)\), and the central band has relative mass \(O(J/\sqrt m)\).

To guarantee actual dyadic centers pick \(U=2^{m-3}\) in A and \(V=2^{m-2}\) in B. U is already present for large m. Add V, deleting from A the at most \(m(6w+1)\) residues equal to \(2^i-V-t\), \(0\le i<m,\ |t|\le3w\). U survives since \(U+V\) lies midway between V and \(2V\) and stays that far from the end of the period as well. Thicken both new residue sets by \([-w,w]\). They still obey (1) modulo M, hence for the ordinary positive prices. Their densities approach one half, since a reflection across any power gives disjoint lists. Take all lifts in a long range covering many periods, for example first take centers in \([M,M^3]\) and retain their entire thickened blocks. Both menus have growing runs, arbitrarily large price ratios, relative gaps tending to zero and arbitrarily many true powers with both signs of every fixed shift. This variant does not use a stationary zero residue of every large power.

These numerical controls count attainable prices. The unit changes may be modeled by individual alternative blocks of every width up to the one indicated. They give no actual bounded-degree or private-body realization.

## 3. Physical controls and the assumptions they fail

* **Double trees.** M/double_tree.md supplies exponentially many endpoints on two sides with a small common separator and short mixed cycles. A large supply of *choices* at one pair is compatible with that geometry. The bare and fixed-girth module hosts are not certified dyadic-free minima. In particular a uniform bound on selected short-cycle congestion cannot be based on degree, girth and cyclic distance alone.
* **Halin graphs and nested three-port assemblies.** The all-root growth and small induced separators in [Obstructions](Obstructions.md) persist. The actual displayed host families have forbidden dyadics, as checked there. A fixed increase in girth gives no uniform interval arithmetic at higher prices.
* **One passage carrying many requests.** Two internally disjoint length-l paths give one cycle carrying \((l-1)^2\) ordinary cross requests, one price on each side. Choose \(2l\) nondyadic. The internal degree condition fails. Substituting private switches at specified positions counts those positions once per traversal and pays their actual base prices.
* **Exponential alternatives with one length.** On each side take a complete binary tree of depth k rooted at x (using separate trees with common root), joining every leaf to y. Every proper x,y passage in either chosen open side has length \(k+1\), with \(2^k\) choices. Branches can share all but the last steps. Leaves are bivalent and sibling leaves give squares. In the true minimum the simultaneous bounded-maximum test in [SaturatedPairGeometry](SaturatedPairGeometry.md) requires an actual volume bill behind the labels. It does not make the number of different lengths exponential.
* **Very high arity.** A single open path may have a different old exit at every ordinary site. Discarding the other labels can damage its entire interior. Such a test retains those labels in the [receiver audit](PairReceiverTransfer.md). Marking the two chosen terminals does not repair the damage. The path alone is no strict-order example with all its missing incidences restored.
* **First hits on a revisit.** Take the cycle \(0,5,1,2,7,3,4,0\), with the extra path \(5,6,7\). At \(S=\{0,1,2,3\}\) the sites 4 and 5 lie on opposite shores. The first hits from 5 are 0 and 1. Deleting its entire component \(\{5,6,7\}\) disconnects 0 from 1. Its simple cycles have lengths 5, 6 and 7, and it has multiple low sites. Its role is to check the logical need for a chamber-avoiding passage. [PairAllocation §3](PairAllocation.md#3-a-full-simultaneous-choice-at-a-minimum-balanced-separator) constructs witnesses for which the requirement is satisfied.
* **Same contacts without an ordinary bank.** A tied pair of separate real paths always gives an exterior singleton of signed excess equal to minus its length. The guarded pure exposure bound needs a small debt relative to the tested minimum. The numerical all-windows-top examples of V836 and §1 here do not supply a physical bank. No presently exhibited physical family is known to survive **all** the one-defect minimum and dyadic hypotheses.

The strength of these controls is to separate a proposed numerical or geometric implication from the minimum-order problem. They do not give a negative logical decision for BC on true minima.
