# Hitting a power with independently usable pairs

This is the last arithmetic step in a [large-gap test](paired_gap_rate.md). The only independence used is the physical composition rule below. Signed sums are used to prove density and are never treated as routes.

## Assumptions

Let \(B\to\infty\), \(L=\log_2(2B)\), and take fixed \(0<a<1/10\). Use
\[
        k=\lfloor B^a\rfloor,\qquad d\gtrsim B^{1-a/100},\quad
              d\le B,\qquad h=d/k,\quad H=C B/k
\]
with C fixed. There are at least \(c k\) ordered cells, for fixed \(c>0\), with strictly increasing integer coordinates \(z_i\) in an interval of length \(O(d)\), separated by at least \(h/2\). Intermediate unlisted material stays straight. Each cell has a nonnegative straight price \(w_i\) and an integer price set \(E_i\subseteq[w_i,H]\) with \(w_i\in E_i\) and positive width. Write \(X_i=E_i-w_i\). Assume

* \(|rX_i-rX_i|\gtrsim h/L^s\) for fixed integer \(r\ge1\) and fixed \(s\ge1\), and each step \(g_i=\gcd X_i\) lies between 1 and a fixed G.
* For each cell there are two available individual end prices \(F_i,T_i\le C_1 H\), positive integers, such that
  \[
                 F_i+T_i-w_i\equiv 2^{b_i}\pmod{g_i},\qquad
                       b_i\ge v_2(g_i).                               \tag{1}
  \]
  The exponent can depend on the cell. The two end prices need never be used together there.
* For every \(i<j\), the following lengths all occur on simple physical cycles:
  \[
        z_j-z_i+T_i-w_i+F_j+\sum_{i<l<j} X_l.                        \tag{2}
  \]
  It suffices that each intervening cell is used once in either of its two allowed through matchings. Any one such total must come from a pair of disjoint paths. We must be able to concatenate the choices in all intervening cells and close them with the two end connections. Setting an increment to zero is always allowed.

Under these hypotheses some actual cycle has length a power of two at least four.

## From independent signed size to a grid

Keep at least a fixed positive fraction with common \(g_i=g\) and common residues modulo g of \(z_i,w_i,F_i,T_i\). We continue to index this ordered subsequence using increasing indices. A dropped cell is simply set to its straight price. The translation before the sum in (2) is now always the same residue R in (1).

For any consecutive t chosen indices, \(t\gtrsim B^{a/2}\), their joint increments contain **all** multiples of g between
\[
                 C_2 H^2 L^{s+3}/h
                      \quad\text{and}\quad c_2 t h/L^s              \tag{3}
\]
for fixed sufficiently large \(C_2\) and sufficiently small \(c_2>0\).

Indeed divide the menus by g. This preserves cardinalities of the signed sets. An individual width is \(\gtrsim h/L^s\) since the signed set spans at most \(2r\) times the width. Group the normalized menus into disjoint packets of \(v=\lceil 8r\log\log(4B)\rceil\) terms, using natural logarithms here and leaving an incomplete packet straight. Every packet has minimum zero and gcd one, since each constituent does. Its ordinary sumset has cardinality \(\gtrsim h/L^s\). To see this start with the singleton zero and use for a nonempty current total set Y and a fresh normalized menu X
\[
            |Y+X|\ge |Y|^{1-1/(2r)}|rX-rX|^{1/(2r)} .
\]
This is [Petridis, Theorem 1.2](https://arxiv.org/pdf/1101.3507#page=2) with the two coefficients both r and expansion ratio \(|Y+X|/|Y|\), applied once per addition. The unearned fraction of the logarithm of the lower bound is \((1-1/(2r))^v=o(1/\log B)\). Each addition uses a different physical menu.

The packet widths are at most \(vH\), their total W is between a constant times \(th/L^s\) and \(tH\), and their total excess cardinality \(K=\sum(|\text{packet}|-1)\) is at least a constant times \(th/(vL^s)\). By [the uneven sumset calculation](uneven_sumsets.md#an-uneven-sumset-test) the endpoint loss is at most
\[
                            12 v H W/K=O(v^2 H^2 L^s/h).
\]
Restore g. Since \(H/h=O(B^{a/100})\), the loss is negligible at the upper end of (3). This proves (3) without realizing any repeated use of a single menu.

## A dyadic in the required class

By (1), there are admissible exponents in an infinite arithmetic progression of fixed bounded spacing. Indeed write \(g=2^v m\) with m odd. All powers with exponents at least v agree modulo \(2^v\), and their residues modulo m repeat with period \(t_0=\operatorname{ord}_m(2)\le G\), using period one for \(m=1\). We restrict to the exponents giving R.

Thin the common class by the [forward scan](no_macro_gap.md#hitting-slightly-below-a-power). Retain \(\Omega(k)\) positions i for which every later j in the common class satisfies
\[
                  z_j-z_i\le C_3 h\cdot(\text{rank}(j)-\text{rank}(i)).
\]
Indeed at a violation skip up to but not including that later j. The rank losses total \(O(d/(C_3 h))\) since the position spans are disjoint. Use large enough fixed \(C_3\). In particular two retained positions at distance \(S\gg h\) with \(S/h\to\infty\) have \(\gtrsim S/h\) original common-class members strictly between them.

Choose N a power of \(2^{t_0}\) between \(L^{s+6}\) and \(2^G L^{s+6}\), inclusive. Start with a half-open interval, translated if necessary, of length \(2D_0=\Theta_G(d)\) containing all positions and with \(D_0\) an admissible dyadic. At each scale \(2D\) divide the occupied intervals into N equal half-open subintervals. Use every step as long as \(D\ge d B^{-a/2}\). Each tested D is admissible, since division by N preserves the exponent class and even the smallest exponent is eventually above v.

If two occupied subintervals have indices differing by \(N/2-3\), take one retained position in each. Their separation S satisfies
\[
                    4D/N\le D-S\le8D/N.                              \tag{4}
\]
Otherwise pairing the first \(N/2-3\) subintervals with the next \(N/2-3\) shows that at most \(N/2+3\) are occupied. The number of levels tends to infinity, since \(\log N=O_G(\log L)\). Without (4) the total length still occupied would be \(o(d)\), yet the last intervals have lengths at least \(2dB^{-a/2}/N\gg h\), so spacing would give only \(o(k)\) retained positions. Thus (4) must occur.

Take the earlier and later indices i,j of (4) and all t intervening common-class members, with \(t\gtrsim D/h\gtrsim B^{a/2}\). Then
\[
           D-(z_j-z_i+T_i-w_i+F_j)
\]
is divisible by g and is between \(3D/N\) and \(9D/N\) for large B. Indeed \(|T_i-w_i+F_j|=O(H)=o(D/N)\). Also
\[
       H^2L^{s+3}/h=o(D/N),\qquad D/N=o(th/L^s)
\]
because the amplification loss relative to h grows at most as \(O(B^{2a/100}L^{s+3})\), while \(D/(Nh)\gtrsim B^{a/2}/N\). Thus the desired integer is attained by (3). The price in (2) is exactly D and its cycle is simple by hypothesis. No return edge is formal. This proves the claim.

Both ends need not be the same geometric type. The role of the common residue data is to align the *actual* correction at the right of i with the *actual* one at the left of j. A congruence on interior prices with no constraint on either end would leave that alignment open.
