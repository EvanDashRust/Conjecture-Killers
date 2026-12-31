# A direct arithmetic check of the rotation exit thresholds

31 December 2026 UTC. Optional independent replacement for §5 of [the cyclic normal-direction argument](cyclic_normal_directions.md). This uses its §4 subset-sum construction and the following inequalities only. No table or computer calculation is needed for the two stated thresholds.

For every integer \(r\ge121\) and
\[
                8r<M\le\max(8r+8,r^2/32)
\]
write \(D=M-4r\). We verify the two conditions \(W\ge M,\ 3W\ge(r+3)(M+2)\). The latter implies the former in this range.

## Neighboring indices

Start at \(i=w=1\), set \(v=w+1\), and while \(w<r+2i\) obtain successive disjoint pairs as in §4. The occupancy bound in that test satisfies
\[
 u\lfloor2r/(u+v)\rfloor+\min(u,2r\bmod(u+v))
                  \ \le\ (2r+v)u/(u+v).
\]
Indeed if the remainder is z then \(\min(u,z)-zu/(u+v)\le uv/(u+v)\).

For \(i=1,\ldots,9\) choose \(u=\lceil v/2\rceil\), incrementing w by u and i by one. The successive v values before the increments are
\[
                  2,3,5,8,12,18,27,41,62.
\]
At \(r=121\) the displayed upper bound on this list is at most \(304/3<103\). Each coefficient of r is at most \(4/5\), so the bound stays below \(r-2i\) for \(r\ge121\). At \(i=10\), \(v=93\).

For subsequent pairs take \(u=\lfloor v/4\rfloor\). Until stopping or reaching \(i=\lfloor r/9\rfloor\), we have \(v\le r+2i\le 11r/9<2r-1\). Thus the displayed upper bound is at most \(29r/45<7r/9\le r-2i\), as required. At \(i=13\) the continued sequence would have \(v=181\), from \(93,116,145,181\). At every further step v would increase by at least 45. Consequently for \(j=\lfloor r/9\rfloor\ge13\), the continued value at j exceeds \(11j+9\ge r+2j+1\). The stopping condition must have been attained by then.

There are \(a=r-2i\ge7r/9\) remaining indices, and \(w\ge r\). Put \(q=\lfloor r/9\rfloor,\ J=q+1\). Clearly \(2J\le a\), and
\[
       (q+2)(a-q)\ge 2r^2/27>M+2 .
\]
This gives the required join bound \(M-(q+2)a+q^2+2q+2\le w+1\). The width estimate from §4 now yields
\[
 \begin{aligned}
 W&\ge 2w+(a-2J)D+a(a-1)-2J(J-1)\\
  &\ge 2r+(5r/9-2)(M-4r)+47r^2/81-r .
 \end{aligned}
\]
At \(M=8r\), three times this last quantity minus \((r+3)(M+2)\) is \(11r^2/27-47r-6>0\) for \(r\ge121\), and it increases with M.

## Non-neighboring indices

Use a progression of \(a=\lceil r/2\rceil\) gains at difference four. Put \(q=\max(21,\lfloor r/8\rfloor)\), \(J=q+3\). We have \(a-2J\ge12\). The function \((q+4)(a-q)\) is increasing up to \(q=a/2-2\), a range containing both candidate values. Consequently
\[
    (q+4)(a-q)\ge\max\{25(r/2-21),\,3r^2/64\}\ge M+8 .
\]
Here \(25(r/2-21)\ge 8r+16\) already at \(r=121\), and \(3r^2/64\ge r^2/32+8\). Thus the difference-four join bound \(M-(q+4)a+q^2+4q+9\le1\) holds. The initial progression width exceeds M because \(D>M/2\) and \(2a(a-1)-4J(J-1)\ge0\).

Use the resulting full-list width
\[
                  W\ge (r-2J)M-2r^2-2r .
\]
For \(q=21\), at \(M=8r\) three times this bound minus the target \((r+3)(M+2)\) equals \(10r^2-1184r-6>0\). For \(q=\lfloor r/8\rfloor\) the same difference is at least \(4r^2-176r-6>0\) there. Both improve with M. This proves the required centered width for all r and M above.

## Applying the thresholds

When \(M\ge969\), choose \(r=\lfloor(M-1)/8\rfloor\) so \(r\ge121\) and \(M\le8r+8\). For \(h\le2\), \(8r<M\) gives the strict separation inequality for either parity of k. When \(M\ge3200\) and \(h\le\sqrt{k}/50\), choose \(r=\lceil\sqrt{32M}\rceil\) as in the original proof. Then \(8r<M\le r^2/32\) and \(8r<50\sqrt k\), which more than suffices for the separation. The original geometry and parity argument now prove both criteria without using the finite threshold computation.
