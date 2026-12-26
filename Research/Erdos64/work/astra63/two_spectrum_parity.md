# Using ordinary gaps with a return of just one parity

Here is a finite integer lemma. It needs no graph, degree, comparison, or asymptotic assumption.

**Lemma.** Let A and B be finite nonempty integer sets with successive gaps at most \(g,h\ge1\), respectively. Let \(a,b\) be their minima. Suppose integers \(l\le u\) satisfy
\[
      a+b\le l,\qquad
      u\le\min(\max A+b,\ a+\max B),\qquad
      u-l\ge g+h-1.
\]
Then some \(x\in A,y\in B\) have
\[
              l\le x+y\le u,\qquad x+y\equiv a+b\pmod2.          \tag{1}
\]
There is **no** assumption on gaps within a prescribed parity.

For consecutive \(x<x'\) in \(A\cap[a,u-b]\), the interval \([l-x,u-x']\) contains a member y of B. Its upper end is at least b and its lower end at most \(\max B\). If it contains neither extreme it is internal to their hull and contains at least h consecutive integers. Thus the two rows x and \(x'\) have a common admissible column y. If (1) fails, every admissible pair has the same wrong parity, so \(x\equiv x'\pmod2\). All those rows have the parity of a. But some such row pairs with b since \([l-b,u-b]\) contains at least g consecutive integers in the hull of A. This contradiction proves the lemma.

The additive constant is sharp for equal odd gaps d. Take \(A=B=\{0,d,2d\}\) and \([l,u]=[1,2d-1]\). Its width is \(2d-2\), and the only sum there is d.

The same proof works when \(u\) exceeds one of the displayed upper bounds if one checks separately that \(l\le\min(\max A+b,a+\max B)\). Indeed a lower bound on the number of consecutive integers is only needed when the entire tested interval is internal. For the final column, use the row \(\max A\) if the interval reaches it.

**Cycle form.** Suppose a fixed routing gives a simple cycle of length \(x+y+t\) for every \(x\in A,y\in B\) and every second integer \(t=t_0,t_0+2,\ldots,t_1\). If \(D\equiv a+b+t_0\pmod2\), \(a+b+t_1\le D\le\min(\max A+b,a+\max B)+t_0\), and \(t_1-t_0\ge g+h-1\), then D is an actual cycle length. Use \([l,u]=[D-t_1,D-t_0]\). The adjustment is used once. One can group several independently selectable spectra on either side since the gaps of an ordinary sum are bounded by the largest individual gap, by increasing one summand at a time.

**Formal scope.** [TwoSpectrumParity.lean](TwoSpectrumParity.lean) proves the window, parity and exact-total statements over integer membership predicates with extrema and a bounded forward step at each nonmaximum member. The exact-total theorem even uses \(t_1\) on the upper bounds by the extension above. The graph routing and asymptotic inputs are outside this file. I ran it directly with Std on Lean 4.33.1 and 4.36.0. The axiom reports for these three results agreed, using only propext, Quot.sound and (for the latter two results) Classical.choice. The same file now proves three further results on [a run at an unspecified price](off_packing_fold.md#an-unlocated-run-with-a-variable-connector), all using only propext and Quot.sound on both versions. A later [standalone replay](residue_lean.txt) also passed with the repository's pinned Lean 4.34.1. These two arithmetic files import only Std. The [fixed difference windows proof](fixed_difference_windows.md) adds three further integer lemmas to the same Lean file, with an updated pinned report. The [general modulus proof](ResidueWindows.lean) extends the two-set window argument to any positive modulus with sufficiently many independent spectra.

This applies in particular to arms with different minima and no known location for opposite parities. The compatibility condition on their minima is essential if, for example, both sets consist only of evens. See [nearby flexible ears](physical_intervals.md) for a physical construction, [exhaustive checks](check_physical_intervals.py) and [receipt](check_physical_intervals.txt).
