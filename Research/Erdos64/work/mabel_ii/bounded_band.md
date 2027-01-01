# The finite low-price question in a hereditary test

1 January 2027 UTC. This concerns tests on **descendant occurrences**. It gives a way to isolate the finite issue even from the new approximate arithmetic. For an estimate from the data at just one opening use [mixed growth](mixed_growth.md).

## 1. A bounded-band test

There is an absolute \(\gamma_0>0\) with the following implication. Fix \(J\ge1\) and \(0<\gamma\le\gamma_0\). Some finite constants B and D, with \(B>J\), and a fixed \(\eta>0\) suffice for the test below. None is evaluated.

Take any ordinary derivation below N. At a rigid opening let n be its number of anchors, p the true whole-slot maximum and E the best interval excess. Count distinct anchors incident to edges with
\[
              J<p\le B,\qquad E<\gamma p,\qquad
                         1\ \text{not offered}.                \tag{1}
\]
It is sufficient for an absolute bound on M that this count be at most \(\eta n\) at each rigid occurrence whose **own** circumference is its own subtree maximum and exceeds D. No assumption on prices above B or at most J occurs. In fact it suffices to test one *lowest* such occurrence, if there is one. This is a different quantifier from testing only an opening globally attaining M.

For proof, the [charged margin](../astra63/rigid_width_exit.md#2-a-bounded-number-of-real-splits) gives \(p-2d\ge c_1 p\) uniformly for nonbare slots. Take \(\gamma_0\le c_1/2\). By [marked slot loss](../astra63/marked_slot_loss.md), if at most r anchors are incident to slots failing the two fixed alternatives \(p\le J,\ E\ge\gamma p\) and also not offering price one, then
\[
                                n\le C(4+r) .                   \tag{2}
\]
Delete just the failing edges and mark those anchors along with the marker ends. A price-one replacement uses the actual unit path. The constant C depends on J and \(\gamma\) only. Choose \(D>10(C+1)\) and \(\eta<1/(4(C+1))\).

If M exceeds D, consider a lowest qualifying occurrence in the sense of §1, meaning maximal in its own subtree by circumference and with circumference above D. No terminal-price qualification is needed yet. Every strictly lower opening in this occurrence has circumference at most D, or one attaining a larger subtree maximum would have been eligible lower down. Each immediate raw constituent of a slot therefore has terminal maximum bounded by some \(B_1(D)\). For example the [true circuit price bound](../astra63/two_reflection_scales.md#5-an-almost-single-logarithm-bound-for-the-whole-physical-price) holds throughout such a constituent at its own bounded logical scale. Every slot of its immediate opening lies on a real circuit and thus has bounded maximum. The number of steps on any terminal path is bounded by the [vine estimate](../astra63/vine_triples.md#a-vine-and-the-path-intervals-it-omits) at bounded circumference, or directly for a parallel opening. This argument bounds even the unqualified constituent root.

A long serial slot in the chosen opening can still have arbitrarily many such constituents. Their true unit pairs and linear excess cardinalities give, by [uneven interpolation](../astra63/uneven_sumsets.md), an interval filling the slot hull up to losses \(O(B_1)\) at either end, with all joining units charged. If the interval estimate is empty, the diameter is \(O(B_1)\) and the charged margin bounds p as well. Thus \(E\ge c_1 p-O(B_1)\) for every nonbare member. Choose B large enough that every member above it passes the fixed signed test. **This is after fixing C and D**. By the bounded-band assumption (2) would give \(n<D\), a contradiction. This proves the assertion.

## 2. Testing only numerically qualified maxima

There is also a version testing only the roots with the fixed terminal qualification of [hereditary transfer §3](hereditary.md#3-stronger-transfer-without-the-parallel-premise), for an appropriately enlarged but still fixed B. For each D there is a finite \(D'\) such that a subtree containing no such qualifying root at its own maximum above D has maximum at most \(D'\). Otherwise a sequence of these subtrees with maxima tending to infinity contradicts that transfer. Here a proper occurrence attaining a local maximum has a numerical terminal excess bound from the immediate parent and the fixed minimum-price coefficient on the enclosing subderivation. The selection in the cited proof therefore gives the stated actual occurrences. A numerical qualification intrinsic to each selected subtree is used.

Now choose a lowest numerically qualified attaining occurrence above D. All its strictly lower subtree scales are bounded by \(D'\). Apply the preceding proof with \(B_1(D')\) instead of \(B_1(D)\). The absence of any such occurrence itself bounds M by \(D'\). In particular failure of a hereditary fixed-data bound must be witnessed by **many incidences in a fixed finite price band** at a possibly much smaller opening.

## 3. Limits

This is a finite-band reduction, not a computation of the band or a proof that its tests pass. The elementary descent in §1 deliberately bypasses every high price by changing the opening. That change is unavailable when one is given data only on the original maximizing opening. All constants still use the comparison strictly below N. The [finite first-failure issue](../astra63/finite_scope.md#why-this-does-not-imply-a-ceiling-on-n) remains.
