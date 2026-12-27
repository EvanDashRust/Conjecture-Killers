# A residue obstruction for a slowly growing rigid short price

This is an integer control for a proposed extension of the bounded-price connector rule. It is **not** a graph or an example meeting all terminal comparisons. In particular it does not refute any fixed-short-price result.

Take \(p=2^j\ge128\), \(D=2^{2^p}\), and put
\[
  A=\{np+r: 1\le n\le \lfloor D/p\rfloor-2,\quad p/4\le r< p/2\}
     \ \cup\ \{D+p-k:0\le k\le8\}.
\]
Use A at each of two long endpoints. The largest price is \(D+p\in[D,2D)\), the minimum and all successive gaps are \(O(p)\), there are \(\Omega(D)\) ordinary prices and a run of \(p/4\) consecutive integers. Thus every fixed run length is eventually supplied and the mesh is smaller than \(D^\epsilon\) for every fixed \(\epsilon>0\). Here \(p=\log_2\log_2 D\).

The menus are compatible even with the numerical rule that the long price \(D+p-2\) is available at the entry that offers a rigid price p to another label, where that label is one edge from the split. Traversing to the other label from the split on the long arm at price \(D-1\), then adding that unit, yields the opening price D exactly. The raw single-pole prices after subtracting the common short offset p include \(D-k\), \(0\le k\le8\). This does not claim all physical exits can be so realized.

Permit the full connector grid
\[
                    T=\{0,p,2p,\ldots,D/8\}.
\]
No value of \(A+A+T\) is dyadic. The minimum exceeds p and all candidate powers therefore vanish modulo p. The sum of two residues from \([p/4,p/2)\) is strictly between zero and p. Adding a residue from \([-8,0]\) to the first interval also gives a value strictly between zero and p. Two residues of the second type can sum to zero modulo p only if both are zero. This forces both long endpoints to have price \(D+p\), for which the sum with T is strictly between \(2D\) and \(4D\).

Thus even dense ordinary spectra, an excellent ordinary gap estimate and unbounded runs of consecutive prices can be insufficient once the rigid connector step is unbounded. Here \(p\mid2p\), as allowed by the three-short-path signed comparison. Replacing the assumed fixed \(2p\)-run by merely some diverging run does not work. Additional geometric or arithmetic inputs are needed.
