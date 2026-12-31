# A periodic two-menu obstruction with many consecutive runs

31 December 2026 UTC. Negative result about the [near-full sum](uniform_windows.md). A local Boolean search suggested a 64-cell pattern. Interleaving eight independently translated copies yields a small integer certificate. This permits **linearly many starts of every fixed consecutive run** even in the individual high-cost caps of the [earlier arithmetic example](offset_alignment.md). There is no claimed realization by graphs. In particular no finite-order minimum is claimed.

## 1. The primary pattern

Use 512 cells indexed cyclically. Cell i has a bit \(b_i\) and a step \(h_i\) in \(\{8,16,32,64,128\}\). The [short certificate](check_periodic_primary.py) and its [output](check_periodic_primary.txt) specify and verify these four finite assertions.

1. The pairs \((i+h_i,b_i)\) are all different, as are the pairs \((i-h_i,b_i)\). The two sets F,G partition the \(512\cdot2\) possible pairs.
2. If \(1\le l\le512\) and \(b_i=b_{i+l}\), then \(l+h_i+h_{i+l}\) is neither a power of two nor divisible by 512. The same is true at any larger l, since a power over 512 is divisible by 512.
3. There are 96 full cells (both bits in F) and 96 empty cells (both bits in G).
4. Every residue modulo 512 is the sum of a full and an empty cell, with at least two representations.

For reproducibility the initial arrays on 64 cells, bits and base-two logarithms of the steps respectively, are

~~~text
1000101010011111100001110000111111001110000111101000011000001101
2400042042012134213031243121024024000420420121342130312431210240
~~~

At index \(8a+r\), \(0\le r<8\), use the old bit and eight times the old step at index \(a-t_r\bmod64\), with \(t=(3,1,8,2,3,14,12,15)\). Interleaving preserves the first assertion and the power test since a power larger than the two new steps is divisible by eight. The 64-cell pattern alone covers only 36 sums. The search giving the initial pattern is unnecessary for verification.

## 2. A row and its numeric menus

Let m tend through even integers. Take a power of two H as large as desired after m, and put \(J=512H\). Use unshifted positions u at every even integer of \([0,mJ)\), with absolute cell \(i=\lfloor u/H\rfloor\). Write
\[
          x=u+b_0+3d_i,
\]
where \(d_i\) counts the preceding bit switches, including the switch into i. Thus x has parity \(b_i\). At any switch one may independently replace 3 by 1. The ordinary step is two, so the advances under the reference choice total \(mJ+O(m)\). In a pair test use \(x'-x-2l\) with l any integer between zero and the number of intervening switches. Trim positions within \(10^5m\) of cell boundaries, without changing any advances.

At each served position put the two prices
\[
                           P=h_i H,\quad P+2.
\]
For any integer t define its state by \((\lfloor t/H\rfloor\bmod512,t\bmod2)\). Both \(x+a\) have state in F, both \(x-a\) in G. This persists after any of the permitted even adjustments. At positions \(x<x'\) these prices never give a dyadic or a positive multiple of J when added to the forward separation. In fact either target is a multiple of H, and the offsets in the cell interiors differ by strictly less than H even with drift, corrections and both increments. Thus the cell index difference plus the two h values would have to give that target divided by H. Equal absolute cells are impossible by positive corrected separation and nonnegative increments. The bits have to agree by parity. Use assertion 2 of §1.

Now offer every integer a in \([J,J(1+\lfloor\sqrt m\rfloor))\) with \(x+a\) in a full cell and \(x-a\) in an empty cell, each at distance at least \(10^4m\) from the nearest cell boundary. This time **both parities** of a work throughout each untrimmed interval. In every period of J consecutive integers the usable set has size \(\Omega(H)\), with a bounded number of intervals before any further deletions. Indeed write \(2x/H=d+\beta\), \(0\le\beta<1\). As the fractional part of \((x+a)/H\) varies within each cell, the reflected cell index is d minus the first cell index, or that number minus one. These two ranges have lengths \(\beta\) and \(1-\beta\). On the longer one use assertion 4 for the corresponding sum. Trimming and rounding lose \(O(m+1)=o(H)\) entries. A pair using at least one added price and otherwise only the prices so far has total above J. Either forbidden target is a multiple of J, which would identify a forward F state with a backward G state after the even correction. This is impossible.

Each price list therefore has maximum \(\Theta(J\sqrt m)\), largest gap including the initial one \(O(J)\), and a linear count of starts for every fixed consecutive run. Since no new price is used below J in this last addition, this does not give a dense initial segment at the scale of the cell width.

## 3. Including the odd powers and the reverse tests

This section is optional for the two-menu obstruction. It checks that using an odd price one above a power and the four comparison offsets is compatible with the new full cells. Use the [two-band construction §§3–6](offset_alignment.md#3-tags-and-two-bands) with the following substitutions.

* Use \(512m\) absolute cells and \(y=u/2\). In each band keep the same tags \((i,y\bmod T_a,\eta,\ell)\), checks and roles. The offsets belong to \(\{-m,\ldots,-1,1,2,3\}\). Forbid joint labels by the very same congruence (1) there. At distinct absolute cells enforce it only in the second band. Replace the drift bound \(20m\) by \(10^4m\) and take \(T_1\) above \(10^5m^2\). The low residues, bit repetitions and gaps can all be chosen as in that proof since these are still finite specifications at each m. Choose H only afterwards, much larger than \(m^2 2^{R_2+10}\). Use variable prices \(2q+\eta\) as there.
* The two-band forward proof is unchanged, including at positive multiples of J. Indeed for such a target its half is zero modulo the two complete bit ranges. It changes no weighted bit. For a dyadic the half changes at most one weighted bit as in that proof. At distinct cells the boundary trim puts any possible target for a first-band pair above both bands. For different bands the larger power and the half target are zero modulo the first bit range, so the original cross-band residue discard suffices.
* The positive offset tests \(A_i+A_j+t\) for \(1\le t\le m\), a single \(D-t\) and the odd \(Q+1\) use exactly the old proof. To obtain **each** \(D+r\) in a menu sum at \(r=1,2,3,4\), at different cells use offset pairs \((-1,2),(1,1),(1,2),(2,2)\), using the two roles. Again if the second-band tags are incompatible, the two y residues are within \(10^4m\) circularly modulo \(T_2\), so the first-band bit test agrees on both words by the low-residue discard. At the same cell odd sums have compatible second-band tags by parity. Even sums 2 and 4 use the fixed prices P and \(P+2\) directly. This avoids requiring two different cell powers to coincide.
* As in the earlier construction the variable image sets \(x\pm a\) have total size \(O(mJ\cdot m^2/m^{10})\), using the union of zero private coordinates, the \(O(m)\) drifts and the \(O(m)\) offsets. Only targets above H need be considered against fixed or added prices. There are \(O(m)\) such dyadics or multiples of J in the possible range, and \(O(m)\) reductions. For fixed prices remove the sites giving any such collision, losing \(o(H)\) sites since there are just ten candidate fixed prices in total. For added prices at a site remove the prices giving such a collision, losing \(o(H)\) per site. All earlier low-residue, gap and word discards lose \(o(mJ)\) sites. The latter price deletion costs \(o(H)\) starts of each fixed run per site, so the gap and linear run conclusions of §2 survive.

The resulting row admits all forward choices and the reverse comparisons stated above. As in the earlier examples \(o(mJ)\) origins may be unserved. The construction supplies numerical responses, without the lower-level structure of a real mark or a real degree-three piece.

## 4. Two long menus

Split the row at the start of its second half, using the actual reference coordinate z of that position. For each served origin x on the right form all \(x-z+a\) with a its cap price, allowing any internal reductions on that half. On the left form \(z-x+a\) with all internal reductions on the left, assigning the final switch into z on the left. Call the two resulting sets A and B. **Every** element of their sum is a forward comparison. In particular
\[
              (A+B)\cap J\mathbb Z=\varnothing,\qquad
                                  w(A+B)<J.
\]
Both maxima are \(mJ/2+o(mJ)\), so even the width of the sum is sublinear. Each separate set is half dense up to vanishing fractional errors on every interval of length comparable to \(mJ\) inside its range. For the lower bound use the fixed powers alone, which give the F or reflected G pattern after the fixed translation by the splitting coordinate, up to \(o(mJ)\) errors. Indeed inside a cell the displaced sites cover the intended parity apart from the two trimmed ends, deleted origins and a drift of \(O(m)\), and there are \(O(m)\) cells. At the outer endpoints a bounded number of cells may be lost. For the upper bound, use that all nonvariable prices preserve those states after every correction, and that the variable image sets even with the \(O(m)\) possible reductions have size \(o(mJ)\). The full and empty cells give linearly many starts of every fixed consecutive run in both menus, also on each such long interval.

These menus have a positive fraction of positions that change membership upon moving one. They therefore fail the [additional odd-step condition](power_chains.md). This is a limitation of the numerical approach using only two terms. It does not defeat the independent third-term test, nor the missing requirement to treat every site in an actual finite graph.
