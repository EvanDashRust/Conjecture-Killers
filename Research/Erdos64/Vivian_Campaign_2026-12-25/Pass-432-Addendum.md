# Pass 432 addendum — The weaker obstruction that can actually survive serial closure

29 December 2026 UTC. Finite arithmetic reduction conditional on the ordinary detour and unit-pair theorems. This does not extend the large-rim proof to a weaker interval license. It identifies and finitely tests the *relevant* exceptional menus for the bivalent branch.

Use the [actual one-defect minimum and serial reassembly](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/serial_reassembly.md). Its block chain consists of \(m\ge1\) ordinary bodies, of order strictly below \(N\), with raw terminal menus \(A_i\). Their independent sum with \(c\) actual joining edges is the set of cycle lengths through the defect. Here \(c=m+1-f\), where \(f=0\) or \(1\) is the number of identifications (and \(f=0\) for \(m=1\)). Thus \(c\le m+1\). For any interval \([l,u]\) define its excess as \(u-2l\), and let \(E(A)\) be the largest such excess on intervals contained in \(A\). For actual smaller ordinary bodies use the written/computer-assisted [three-edge margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/full_third.md) and [unit passage](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/unit_passage.md): with extrema \(d,b\), \(b-2d\ge3\), and the menu has a consecutive pair.

## 1. The actual severe obstruction

The W property in the circumference proof is \(E(A)\ge3\). But define V by \(E(A)\ge1\), equivalently the presence of \([l,2l+1]\). If **every** block in the chain passes V, choose these intervals. The resulting physical cycle interval has excess at least \(m-c\ge-1\). Its lower endpoint is at least three. For any integer \(L\ge3\), the least dyadic at least \(L\) is at most \(2L-2\): if \(L\) is not a power it lies at least one above the preceding power, and if it is a power the claim is immediate. Therefore any interval of excess at least \(-2\) contains a dyadic. Hence the assumed bivalent minimum is impossible.

In particular an actual bivalent minimum needs at least one **severe** block menu with \(E(A)\le0\), not just a W failure with excess one or two. More generally the sum of the chosen maximal excesses obeys
\[
                   \sum_i E(A_i)\le c-3\le m-2.
\]
This is an exact constraint on the actual chain, not on every possible ordinary body. The first W failure found by Pass 432 may be benign in this precise sense. The circumference theorem still requires W; replacing W by V in that theorem is a separate task.

## 2. A finite mixed-alphabet test even with unbounded good prices

Suppose every severe menu participating in the actual chain has raw maximum at most a fixed integer \(J\ge3\). Good (V-passing) menus have **no** maximum bound whatsoever. Let \(k\) count severe blocks, \(g\) the good ones, \(m=k+g\), and put
\[
             r=\max(1,J-2),\qquad
             K=\left\lceil\frac{r(J+1)-1}{2}\right\rceil.
\]
We claim every surviving chain has
\[
                 1\le k<K,\qquad 2g<r .
\tag{1}
\]

For a good menu choose a genuine interval \([l_i,2l_i+1]\) of width \(l_i+1\ge2\), excess one. If the total width of the good intervals is at least \(r\), their sum has that width and every severe extreme pair can be appended without a gap: its span is at most \(J-1\le r+1\). The two translates of a current integer interval then overlap or abut. The full extrema of each severe menu contribute excess at least three. The total excess after the closing shift is at least \(g+3k-c\ge2k-1\). This gives a dyadic. Hence the total chosen good width is below \(r\), implying \(2g<r\). The argument works for each independent choice of the good intervals.

If \(k\ge r\), reserve any \(r\) severe menus and use their unit pairs. Their sum has width \(r\). In a pair \(\{a_i,a_i+1\}\), \(a_i\le b_i-1\), so its excess \(1-a_i\ge2-b_i\). With \(S=\sum_{\rm reserved} b_i\le rJ\), the reserved interval has excess at least \(2r-S\). Append the remaining severe terms at extrema, and every good interval. The resulting true cycle interval has excess at least
\[
        2r-S+3(k-r)+g-c
                        \ \ge\ 2k-r-S-1 .
\]
This is at least minus two if \(2k\ge r+S-1\). In particular \(k\ge K\) suffices, and \(K\ge r\) for \(J\ge3\). This proves (1). For a numerical collection use the sum of the \(r\) smallest maxima rather than \(rJ\) in this test.

No good full menu need ever be priced or enumerated in the following sufficient test. Obtain the finite alphabet \(\mathcal E_J\) of severe menus of maximum at most \(J\) from physical bodies, with a known realization retained. It is sufficient to use a larger verified physical alphabet; the order cutoff \(U(J)=2\cdot3^{4J^2+1}\) applies to admissible bodies by the cited [order bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/28620be670c9a916df65326d78e27f0cc4516b42/Research/Erdos64/work/astra63/first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). If a census includes a true one-defect graph, that itself supplies a witness. Do not assume the alphabet is complete only because the first W sentinel has been computed.

Enumerate all \(k\)-term multiset sums \(S_k\) of this alphabet for \(1\le k<K\), allowing repetitions. For each \(g\ge0\) and integer \(L\) with
\[
      g\le L,\quad L+g<r,\quad g=0\ \Longrightarrow\ L=0,
\]
use the abstract good interval sum \([L,2L+g]\). Every such value with \(g>0\) is the sum of \(g\) positive lows; in the actual chain \(L=\sum l_i\). The width of this sum is \(L+g\). For each of \(c=k+g,k+g+1\), test the finite exact set
\[
                    c+S_k+[L,2L+g].
\tag{2}
\]
For a single block use only \(c=2\). If every row contains a dyadic, the actual bivalent branch with severe maxima at most \(J\) is impossible, regardless of the true maxima or sizes of its good blocks. The table can be generated by a sumset recurrence, deduplicating entire sums, not just their hulls.

If a row with \(g=0\) misses every dyadic, all its menus have real stored bodies. The corresponding actual chain and ring with the indicated joins is a direct one-defect witness, subject to the simple physical reconstruction and independent checking. If \(g>0\), the abstract good intervals alone may be unrealizable or their true menus may hit a dyadic elsewhere. Do not claim a counterexample from such a failed row. One can use the row as an exact necessary restriction on the possible extrema and good intervals of the actual chain.

## 3. Implication for the next proof stage

These tests isolate why the current first W failure need not settle the conjecture. A benign W failure cannot by itself provide the necessary severe block in the defect chain. In a branch with a finite known severe alphabet, the actual serial closure is finitely testable even in the presence of *arbitrarily big* V-passing blocks; no universal catalogue of the latter is required.

The missing theorem is that severe failures are absent, or have uniformly bounded true maxima (or otherwise cannot occur in a minimum), plus the remaining cubic branch. The absolute circumference result as currently written does not establish this: it requires all smaller bodies to pass the stronger W. This addendum provides a different target for extending that result. It does not establish a new numerical unrestricted ceiling.

The finite controls in `Pass432SerialControl.js` check the interval and bound arithmetic and an abstract example showing that an E=1 W failure need not be a serial obstruction. These are not real graph witnesses or an evaluation of \(\mathcal E_J\).
