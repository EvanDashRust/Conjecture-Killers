# A price-set obstruction at a single repeated target

31 December 2026 UTC. This is an **abstract control**, not a graph satisfying the degree conditions. It concerns a star of private menus \(A_i\) from consecutive positions \(1\le i\le n\) on a unit path to one fixed outside site. Even very strong individual price tests and arbitrary **bounded** offset tests on pairs do not prevent a fully occupied star in the numerical model.

## 1. Statement

For every fixed integer \(k\ge2\), there are sequences \(n\to\infty\), \(r\to\infty\), \(P=n^{1+o(1)}\), with \(r=\Theta_k((\log n)^{1/10})\) and \(P/n\to\infty\), and integer menus \(A_i\subset[1,P]\) satisfying the following.

1. Every interval of \(C_k r^2\) integers in \([1,P]\) contains at least a fixed positive fraction of its length in each menu, and a run of at least r consecutive entries of that menu. Thus even the maximum gap with 0 and P adjoined is \(O_k(r^2)\).
2. Each menu contains **all** \(D-r,\ldots,D+r\) for one power of two D above \(10n\), which may depend on the position. In particular a power is present even after any bounded shift. For the true pair closure at different positions,
\[
          (A_i+A_j+|i-j|)\ \cap\ \{4,8,16,\ldots\}
                         =\varnothing \qquad(i\ne j).           \tag{1}
\]
3. Let \(Q=\Theta_k(r^2)\) be the period of the menus used in the proof. For every i,j, even when equal, all shifts \(b\in[-r,0]\) satisfy
\[
                  (A_i+A_j+b)\cap\{4,8,16,\ldots\}\ne\varnothing .
\]
The same holds for \(1\le b\le r\) unless \(b\equiv\pm(i-j)\pmod Q\). This exception is forced by (1) for a periodic construction with \(n\gg Q\).

4. Let \(Z=\bigcup_i ((A_i+i)\cup(A_i-i))\). The union of its first k positive sumsets misses a residue modulo some \(h=O_k(r)\). Consequently any one translate of this whole union has consecutive width \(O_k(r)\). This even holds after adjoining the two signs of each coordinate shift independently. The signs on the **prices** are positive.

The comparison in item 3 includes the negative offsets arising from replacing short endpoint leads or identifying poles of different two-lead arms. It also obstructs the strategy of using an arbitrary permutation of a short interval's spokes to form a small rim. The displacement tests do not assume that both choices at one position are simultaneously realizable.

## 2. Two small moduli

Use the Haight–Ruzsa difference basis in [Nathanson, Section 6, Example 1](https://arxiv.org/pdf/1604.03015#page=9). Take m and a subset C modulo m such that
\[
 C-C=\mathbb Z/m,\qquad |kC|< m/(10000 k^3).
\]
Thus \(|jC|\le |kC|\) for \(1\le j\le k\) by translation using fixed terms. This m is fixed throughout.

For any sufficiently large integer l take the set E of residues t modulo l with \(t/l\) within circle distance \(2/m\) of \(c/m\) for some \(c\in C\). Then
\[
               |jE|\le (4jl/m+2)|jC| \qquad(1\le j\le k).
\]
After a suitable common translation of E, all these sumsets miss zero. Indeed each forbidden sum rules out at most j shifts, and their total count with these factors is less than l.

For each residue i modulo l there is an interval of at least \(\lfloor l/(2m)\rfloor\) consecutive residues t with both \(t+i\) and \(t-i\) in this translated E, denoted \(E_l\). Before translating, choose c,d in C with \((c-d)/m\) within \(1/(2m)\) of \(2i/l\). Take \(t+i\) near \(lc/m\) by rounding and allow up to \(l/(2m)\) further steps. The separate translation of the two shifted images is the same translation of t.

Take \(r=\lfloor(\log_2 n)^{1/10}\rfloor\), q the least power of two above \(1000mr\) and h the least power of three above \(1000mr\). Put \(Q=qh\) and use the Q position classes. For each class i fix such intervals \(I_i\bmod q\) and \(J_i\bmod h\) of 400r residues. Each \(t\in I_i\) therefore has \(t\pm i\bmod q\) in \(E_q\), and likewise for \(J_i,E_h\). The modulus q will exclude collisions with a dyadic. The modulus h will control width even after the addition of special prices.

The powers of two exhaust the units modulo h. Indeed \(v_3(4^{3^j}-1)=j+1\) by cubing and the binomial theorem. Thus the order modulo \(3^b\) is \(2\cdot 3^{b-1}\) using also the order two at 3.

## 3. Special offers

Make one event per class for item 2, then one per unordered pair of classes and admissible b in item 3. Assign events successively increasing powers D. Require the first D at least \(2^{20}n\) and each next D at least \(2^{12}\) times the preceding one. Any one required unit residue modulo h may be imposed on D by increasing the exponent by at most h more steps. The count of events is \(O(Q^2r)\), hence the largest D has
\[
                   \log_2 D\le \log_2 n+O_k(r^6).
\]
Set \(P=3D_{\rm last}\).

* For a single class i choose D with residue in the middle third of \(J_i\). Put the block \(D+[-r,r]\) in its menu. Such a residue coprime to three exists by length.
* For an event \(i,j,b\), choose residues \(a\in J_i,\ a'\in J_j\) with \(a+a'+b\) coprime to three, and prescribe that residue for D. Take an integer \(p\equiv a\bmod h\) within h of \(3D/8\), and put \(p\) in the menu at i and \(p'=D-b-p\) in the menu at j.

These prices have both coordinate shifts in \(E_h\) modulo h. The two classes may coincide. For a single-class event regard all prices in its block as one type, of center D and deviations at most r. A pair event gives two singleton types with centers p and \(p'\).

Check (1) between special offers. At different events the smaller price is still much greater than \(n+r+h\), but is below \(1/1000\) of the larger event's D. If the large term comes from a single-class event, the result is strictly between D and \(2D\). Otherwise it is near \(3D/8\) or \(5D/8\), strictly between consecutive powers in either case. At a single-class event two distinct positions have gap at least \(Q>2r\), giving a sum strictly between \(2D\) and \(4D\). Two uses of the same type from a pair event give a sum near \(3D/4\) or \(5D/4\). The remaining possibility, different types from the same pair event, gives \(D-b+|i'-j'|\), where the actual positions \(i',j'\) are distinct. This cannot be D by the period and the admissibility condition on b. No other power is close.

## 4. Ordinary offers and the only deletions

Begin with all prices in \([q,P]\) belonging to \(I_i\) modulo q and \(J_i\) modulo h at class i. Two such ordinary prices at separate positions satisfy (1): the sum including the separation lies in \(2E_q\) modulo q, and every power above q is zero modulo q.

To compare with a special type of center p belonging to class i, we need only consider ordinary prices in a window
\[
                    [D'-p-2n,\ D'-p+2n]                       \tag{2}
\]
for a power \(D'>p\). In fact a collision requires an ordinary price equal to \(D'-p\) less the position gap and the special deviation. Since ordinary prices start at q and \(q>r\), the smaller powers and equality \(D'=p\) are impossible.

All the windows (2), over the types and D', are disjoint with gaps much larger than Q. To see this first replace the pair centers by the exact fractions \(3D/8,5D/8\). For the single-class type the resulting positive integer \(D'-D\) has 2-adic valuation \(\log_2 D\). For either fractional type the valuation is \(\log_2 D-3\), since \(D'\) is at least \(D/2\) or D respectively. Valuations therefore separate different events. Within a pair event the two exact fractions differ by \(D/4\), which cannot be a difference of two powers both at least \(D/2\). Within one type distinct powers give distinct differences. Thus all ideal centers are distinct multiples of \(D_{\rm first}/8\). Moving back to the integers changes them by at most \(h+r\), still leaving the claimed separation.

In menu class j, within (2), discard ordinary prices in the residues
\[
                      -p\ \pm (i-j)+[-r,r]\pmod q.
\]
This suffices since the power \(D'\) is divisible by q. Each window involves just one such type. The deletion depends only on the position class and does not affect any special offer. This proves the remaining mixed comparisons in (1).

## 5. Density, width and scope

In a whole Q-period of prices with one fixed deletion rule or no rule, at least \((400r-4r-2)400r\) residues survive by the Chinese remainder theorem. The surviving portion of the q interval contains a consecutive subinterval of at least r residues, since at most two cyclic intervals of \(2r+1\) residues were cut from its length \(400r\ll q\). Choose r successive residues of \(J_j\) too and lift their first points together. This gives r successive ordinary prices modulo Q. Every interval of \(10Q\) integers in \([1,P]\) contains a subinterval of length \(2Q\) above the initial cutoff q under one deletion rule or no deletion, by the separation of (2). This proves the positive density and long runs in §1.

Every retained price at position i, ordinary or special, has both coordinate shifts in \(E_h\) modulo h. This proves the final width assertion by the construction of \(E_h\).

There is no realization of the stated menus by genuine full-star slots in this argument. Paths in the model can be represented by separate pipes only by allowing new bivalent sites, and such a representation might have **additional** cycles not tested here. The point of the construction is that simply forcing a growing run, a very fine mesh, several small shifts of powers and all these pair tests is insufficient to exclude even a single repeated hub. Further structure of the actual physical bodies is needed.

The [finite control](check_high_fan_price_barrier.py) and [receipt](check_high_fan_price_barrier.txt) use explicit small masks with \(k=2\) in place of the asymptotic difference-basis construction. They check all residue classes for the initial masks, then a sample of six period classes and 102 required pair events. No graph generation is involved.
