# Pass 599 addendum — Single global label payment after local small-gcd packets

31 December 2026 UTC. This strengthens the independent multi-label estimate of [Pass 598](Pass-598.md) and the polynomial-spacing substitution of [Pass 599 §7](Pass-599.md#7-late-collaborator-improvement-polynomial-spacing-and-a-sharper-independent-expansion-range). It is an exact batch-and-project modification of the preceding packet proof; it does not supply new geometric chain realizations.

Use all the witness, comparison and privacy hypotheses in Pass 598 §§2–4. Replace R by Mabel's polynomial \(R'=\lfloor10L\,10^s/9\rfloor\) at cap \(L=2^s\). Put \(G_0=1000\) as before. Then \(F,U\) of equation (2) are polynomial in L (with a log factor absorbed), and
\[
                 S\le F(b_0+M+1)+Uh .
\]
The old proof first retained stations sharing one genuine exterior label. Instead, pay these labels only **after** finding local power openings.

Suppose \(S>2[F(b_0+1)+Uh]\), and form the same common small difference-gcd \(q\le G_0\), reference power-arm station and \(2H\)-slot packet groups. The same packet proof gives two true combined prices differing by exactly q. Retain a most frequent actual arm power c and baseline position residue modulo q, but **do not thin by actual exterior label**. Define
\[
             A_0=4FG_0^2(2H+1)(s+1),\qquad W_0=4A_0(H+1).
\]
For sufficiently many initial occurrences the group-count proof gives \(r\ge S/A_0\) stations, in increasing physical order on the baseline. If there are too few groups to use that inequality, the same group-count guard as in Pass 598 already gives \(S=O(A_0)\). The total span plus one of the baseline is at most \((H+1)S\).

Take
\[
\begin{split}
 b_*&=\lceil\log_2(1024W_0)\rceil,\quad
 B_*=(b_*+4)(1+2^{21}b_*),\\
 e_*&=\max(b_*,s+2)+G_0(B_*+1),\qquad B=2^{e_*}+1 .
\end{split}
\]
If \(r<2B\) then \(S<2A_0B\), so assume otherwise. Partition the list of stations into full consecutive blocks of B stations, discarding an incomplete block. There are \(m\ge r/(2B)\) full blocks. Their spans plus one sum to at most the physical baseline span plus one, since the stations are distinct integer positions. Thus at least \(m/2\) blocks have span plus one at most \(4BA_0(H+1)=BW_0\). Such a block has density at least \(1/W_0\), and physical span at least \(B-1=2^{e_*}\).

Apply the nested-scale selection lemma of Pass 598 §4 **within each good block**. Every pair of its station positions has the same residue modulo q and at least the required number of intervening independent packet changes, all on the actual chain. The two arms have real common price c and \(2^{\nu_2(q)}\mid2c\). Thus the same at least \(B_*+1\) eligible powers occur below the block's actual span; at most \(B_*\) can fail. For a successful pair the choices make a genuine power-length simple path from the first arm's actual label to the other's actual label, or a genuine dyadic cycle if the labels agree. Equal label is impossible.

Use only one such opening per good block. Every selected opening is of length at most \(BW_0\). The chosen path stays between two stations belonging to its own block, with no intervening slots borrowed from another block. In particular the complete between-block packet is not used by either opening. Even stations at seam poles in the two adjacent blocks cannot share a pole, and the original arm privacy ensures that the selected paths are disjoint outside K. Apply equal-power projection **once**:
\[
          \frac{S}{4A_0B}\ \le\ \frac m2
                   \ \le\ 2h\lfloor\log_2(BW_0)\rfloor .
\]
There is no assumption that the original fold can be made simultaneous across these groups.

Consequently the resulting chain upper bound, including the initial small-gcd count threshold and the \(r<2B\) alternative, has the form
\[
                \boxed{S\le (1+b_0+h)\,
                   \exp\big(O((1+\log(2H)+\log(2L))^2)\big).}
\]
All constants can be taken from the displayed formulas and the polynomial spacing inequality. Unlike the previous estimate, the number of real exterior labels is merely a **linear multiplier**, not inside the squared logarithm of the exponential. The remaining logarithm of physical price does not count unused decoration vertices. This is a conditional price-chain result. It still requires actual bounded-price routes and appropriate private full-star restorations. It neither supplies an unrestricted chain nor a finite counterexample ceiling.
