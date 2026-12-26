# Ordinary gaps on a prescribed residue, with independent choices

This is a finite integer lemma. The two-set, modulus-two case also has [a different proof](two_spectrum_parity.md). No within-residue bound on the gaps in a single spectrum is required.

Let \(A_1,\ldots,A_k\) be nonempty finite sets of integers. Write \(a_i,b_i,g_i\) for their minima, maxima and bounds on successive gaps, taking \(g_i\ge1\). Put
\[
    a=\sum a_i,\quad b=\sum b_i,\quad
    w_i=b_i-a_i .
\]
Fix a modulus \(1\le h\le k\). Let W be the sum of the **largest \(h-1\)** widths and G the sum of the **largest h** gap bounds. Use zero for an empty sum.

## Hitting an interval

For every integer \(a\le l\le b-W\) the ordinary sum of the sets contains an integer z with
\[
                         l\le z\le l+G-1,\qquad z\equiv a\pmod h .             \tag{1}
\]
Equivalently, the sums from the minimum in its residue have successive gaps at most G until reaching \(b-W\). Reflecting the sets gives the corresponding assertion from the maximum. The two starting residues can differ.

Start with all coordinates at their minima. While the total is below l, at least h coordinates can still advance. Otherwise the entire remaining increase is at most W. At h distinct advancing coordinates mark just the next strict increase in each. Among the h+1 partial sums of these h positive differences, beginning at zero, two agree modulo h. Advance just the intervening coordinates. The total grows by a positive multiple of h at most G. Finite iteration proves (1). If the h largest gap bounds occur on coordinates that cannot be simultaneously active, one can take the largest sum over actual choices of h active coordinates in the argument instead.

For equal gap bounds d relatively prime to h, the width \(hd-1\) is sharp. Take h copies of \(\{0,d,2d,\ldots,hd\}\) and \(l=1\). The first positive sum in the required residue is hd. With fewer than h sets of unrestricted shape no uniform width in terms of the gap bound alone works far above zero. For \(h\ge2\) give each set the price zero and all positive integers up to a large cutoff congruent to one modulo h. An advancing sum never has residue zero if fewer than h coordinates are available.

## Exact total with one adjustable passage

Suppose a physical construction gives a simple cycle for **every** independent choice from those k sets and an additional passage of any cost
\[
                          t_0,t_0+h,\ldots,t_1.
\]
A fixed price can be included in either part. For an integer target p, suppose
\[
       p\equiv a+t_0\pmod h,\quad
       a+t_1\le p\le b-W+t_1,\quad t_1-t_0\ge G-1 .                \tag{2}
\]
Apply (1) to \(l=p-t_1\). The missing cost \(p-z\) is in the actual progression, so the physical cycle has price p. A sum of several spectra may be used as one coordinate with gap bounded by the maximum individual gap, by walking from all minima to all maxima one coordinate at a time.

## Correcting the starting residue

If h is larger than one, reserve \(h-1\) further independent coordinates for correcting the residue. Suppose for each such coordinate the gcd of h together with all differences of that coordinate is one. Then the sums on the reserved coordinates meet every residue modulo h. Start with zero and add their sets of residues successively. If adding one set A to a nonempty set S fails to increase cardinality, all the translates of S by members of A coincide. This makes S invariant under every difference in A and hence under all translations. Thus before reaching the full group every addition strictly increases size.

Choose the reserved prices to fit the congruence in (2) before applying the advancing argument to the remaining coordinates. To make the range test independent of that choice, subtract the **largest** possible reserved total from p for the lower bound and the **smallest** for the upper. No small diameter of a correcting coordinate is needed if there is room for its whole cost. The same argument in the even subgroup works for h even and \(h/2-1\) sets with differences generating that subgroup, provided the required parity is available.

## A concrete dyadic application

Let \(h\ge1\), \(B>0\). Suppose one has \(8h\) independently traversable pieces, each with minimum at most \(B/32\), maximum in \([B,2B]\), and ordinary gaps at most g. Assume at least \(h-1\) of these sets satisfy the residue-generation test. Suppose that in addition to the pieces, a fixed connector of cost \(0\le c\le B/8\) and one adjustable passage are used. Its prices as above satisfy
\[
                       t_1\le B/8,\qquad t_1-t_0\ge hg-1 .
\]
Assume every combination gives a simple cycle. Then some such cycle is dyadic for \(hB\ge2\).

Indeed take a power p in \([5hB/2,5hB]\). Set aside the \(h-1\) correcting pieces. The sum of the remaining minima plus the largest reserved total, c and \(t_1\), is at most
\[
                         8hB/32+2(h-1)B+B/4 < 5hB/2 .
\]
For the remaining \(7h+1\) pieces, \(b-W\) is at least \((6h+2)B\), since it is the sum of the maxima outside the \(h-1\) widest and the minima of those widest pieces. This verifies (2) after the residue choice, even if its cost was unknown. For h one there is no correction.

Thus a family satisfying the [quantitative ordinary-gap bound](return_gap_rate.md), with all its stated geometric and comparison hypotheses checked on each use, can tolerate a polylogarithmic h and an adjustable width \(B/\log^C B\) for any fixed C. The factor h in the required width is paid by the faster decay of \(g/B\). This gives a conditional exact hit with a growing modulus. The integer lemma alone neither arranges the pieces in series nor supplies the adjustable passage.

[Physical returns in an expander](outside_residues.md) give one source of such a passage. [Finite checks](check_residue_windows.py) and [receipt](check_residue_windows.txt) concern the integer statements. [ResidueWindows.lean](ResidueWindows.lean) proves the increment selection, bounded advance, window and exact-total results in Std, quantifying the bounds over sublists. These four results and the six earlier [two-set and run statements](TwoSpectrumParity.lean) passed standalone checks on the pinned Lean 4.34.1 and on 4.33.1 and 4.36.0. The [pinned axiom report](residue_lean.txt) lists only propext, Classical.choice and Quot.sound or subsets thereof. This is not a Lean check of the graph applications, sharpness or the extra residue-generation argument.
