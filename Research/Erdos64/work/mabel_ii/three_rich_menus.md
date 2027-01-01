# All triples fill, yet the clock only permits pairs

1 January 2027 UTC. This is a numerical obstruction extending [checksum alignment](../astra63/checksum_alignment.md). It uses a new circular list of powers, independently rotated copies and a test at six specified positions. It addresses the distinction between an excellent **three-term** estimate and access to all three terms on one circuit. The [subcubic realization](two_rail_model.md) supplies actual graphs. Their slot interiors have degree losses, so the spectra need not come from ordinary bodies.

## 1. Result

There are increasing integer coordinates \(x_i\) of n plain positions, with the increment two plus certain intervening interruptions. There are \(o(n)\) interruptions, each permitting **every odd price through \(6m+1\)**, where \(m\to\infty\) and even the sum of the maximum interruption prices is \(o(n)\). All but \(o(n)\) positions are served with a menu \(A_i\) of positive integers of minimum \(d_i\to\infty\) and maximum \(b_i=(1+o(1))B\), where \(B\to\infty,\ B=o(n)\). All estimates are uniform. They have these properties.

1. Each menu offers an even power and an odd price one above an even power. For every two served positions \(i<j\),
\[
                   A_i+A_j+x_j-x_i-2l
\]
misses all powers of two at least four for **every** \(0\le l\le 3mk\), with k the number of interruptions between them. The x coordinates use all the larger prices. In contrast, \(A_i+A_j\) contains a dyadic plus each of \(1,2,3,4\), permitting different dyadics.
2. For every fixed \(r\ge1\) and fixed \(\epsilon>0\), **every** interval I of at least \(\epsilon B\) integer sites inside \([1,b_i]\) contains at least \(c|I|\) starts of r consecutive prices entirely inside I, for a positive absolute c. This includes either prescribed parity of the starts, decreasing c if necessary. Every gap including the initial one is \(o(B)\). At the low end each menu even contains m consecutive prices beginning at its minimum, all of size \(B^{o(1)}\).
3. Nevertheless every prefix through an integer \(a\ge1\) has fewer than \(a/3\) prices for sufficiently large members of the sequence. The longest consecutive interval has width \(o(B)\).
4. For **any** list of at least three served positions, the ordinary sum of their menus contains every integer between the summed extremes except for an \(o(B)\) allowance at each end, independent of the list length. In particular it includes a dyadic plus every prescribed offset between zero and four times the number of terms, even allowing a different choice for each offset.

Thus the four reverse spacer tests and even the analogous many-term reverse tests do not settle the one-row obstruction. In a real parallel hierarchy the two opposing terms give one cycle by the intervening movement. A third opposing branch at an intervening step is not an additional independent term in that same cycle.

## 2. A finite 64-cell calculation

Use [the explicit table](sign_cells.py) of pairs \(p_i,c_i\) at positions \(i\bmod64\), with \(p_i\in\{1,2,4,8,16\}\) and \(c_i\in\{0,1\}\). Define
\[
 F_e=\{i+p_i:c_i=e\},\qquad G_e=\{i-p_i:c_i=e\}
                          \quad\text{in }\mathbb Z/64.
\]
The finite checks are these.

* For each bit e these two sets are complementary of size 32 each. Both \(F_0\cap F_1\) and \(G_0\cap G_1\) have size 10.
* For any i,j with \(c_i=c_j\) there is no positive d with \(i+d=j\bmod64\) and \(d+p_i+p_j\) a power. Test the powers through 64. All larger powers give the same residue as 64 and 64 exceeds \(p_i+p_j\).
* For \(F_e\) and \(F_f\) and any shift d except \(d=0,\ e=f\), at least eight members of \(F_e+d\) lie outside \(F_f\).

Each item is a direct loop on at most 64 sites per coordinate in the displayed code. The last property is stronger than just aperiodicity of each bit separately.

## 3. A fixed periodic list with simultaneous signs

Put \(K=2^{36},\ N_0=64K\). In this construction only, K is the number of rotations. At cell \(i=s+Kj\), \(0\le s<K\), take the pair
\[
                 P_i=Kp_{j+\tau_s},\qquad c_i=c_{j+\tau_s}
\]
from the small table, indices modulo 64 on the right. On the left all indices are modulo \(N_0\). Define F and G again by the same formula using \(P_i\). The sign sets are just independent rotations on the separate residues s, so have the same complementary and density conclusions. The no-power test still holds on the new circle. Indeed any such power is larger than K, so the positive cell difference must be a multiple of K. Divide by K to get the old test on one rotated copy.

We can choose rotations with both following properties. Write \(F_*=F_0\cap F_1,\ G_*=G_0\cap G_1\).

* Given **any six** cells \(a_j,b_j,\ 1\le j\le3\), some \(0\le z<K\) gives, with \((l_1,l_2,l_3)=(1,2,-3)\),
\[
                      a_j+l_jz\in F_*,\qquad b_j-l_jz\in G_*
                          \qquad(1\le j\le3).                   \tag{1}
\]
* Given a,b and bits e,f with \((a,e)\ne(b,f)\), there is \(0\le z<K\) with
\[
              a+z\in F_e,\quad b+z\in G_f,\quad
              a-z\in G_e,\quad b-z\in F_f .                     \tag{2}
\]

Take the rotations independently uniform modulo 64. For (1) discard the z for which any two of the six positions coincide modulo K. There are at most 90 such z, since the slopes are different with differences of magnitude at most six. Greedily choose at least \(K/256\) remaining z with the sets of six residues disjoint from one another. Each selection spoils at most \(6\cdot6\cdot2\), since each slope has gcd at most two with K. The six tests then have joint probability \((10/64)^6>2^{-17}\) per independent trial. For (2), when a,b are distinct modulo K use the same reasoning with four residues and probability \(1/16\), ignoring pairs of parallel distinct lines which cannot meet. When a,b agree modulo K, use two independent residues for the two signs. The two positions in each have fixed mutual difference in the small table, so each joint test passes with probability at least \(8/64\) by §2, also when a=b and \(e\ne f\). Thus \(K/256\) independent trials with the same lower bound \(2^{-17}\) suffice in every case. The probability of any failure is at most
\[
             (N_0^6+4N_0^2)\exp(-K\,2^{-25})<1 .
\]
Fix a successful list. Complement both bits globally if necessary so that the initial bit is zero. The very large period is an absolute constant. No infinite random choices will be required.

## 4. The large and the fixed prices

Let \(m\to\infty\) count cells on the line, each of width \(L=2P\), P a power of two chosen in §5. Use coordinates for \(n=mP\) sites
\[
               x(b,y)=bL+2y+(6m+1)d_b,\qquad
               0\le b<m,\quad 0\le y<P .
\]
Here \(d_b\) counts changes in c from the beginning through cell b. Insert an interruption at each such change. Thus \(x\bmod2=c_b\). Omit sites with \(2y<L/m\) or \(2y>L-L/m\). The displacement from the unshifted cell is \(O(m^2)\), negligible at this trim.

The fixed prices at this position are \(P_b L,\ P_b L+2\). The common upper parameter is
\[
                             B=N_0 L\lfloor\sqrt m\rfloor .
\]
The fixed prices are below \(N_0 L\). For an integer cost t use \(c(x,t)=(x+t)\bmod2\) and \(\iota(u)=\lfloor u/L\rfloor\bmod N_0\). The sign conditions are
\[
          \iota(x+t)\in F_{c(x,t)},\qquad
          \iota(x-t)\in G_{c(x,t)} .                              \tag{3}
\]
Require both arguments farther than \(m^{100}\) from all cell boundaries. The fixed prices satisfy these tests by the definition of the translated sets and the trim.

Add all integers \(t\in[N_0 L,B]\) satisfying the buffers and either of the following.

* The two sites in (3) belong respectively to \(F_*,G_*\), so (3) holds in both parities.
* The price is within \(L/(4m)\) of a multiple of L and satisfies (3).

All tests of two such large or fixed prices avoid dyadics. With one added price any prospective power must be a multiple of \(N_0 L\). It would imply
\[
                          x_j+t_j\equiv x_i-t_i+2l\bmod N_0 L.
\]
The two sides have the same parity and stay in the indicated cells despite \(2l\le6m^2\), contradicting their opposite designated signs. With two fixed prices, the difference of their origin bits must vanish for a power since both prices are even. For a pair in different cells, the trim ensures the deviation from
\[
                         L(P_b+P_{b'}+b'-b)
\]
is strictly less than L even after all interruptions. Since a power is a multiple of L, exact equality to the principal term is necessary, excluded in §3. In one cell the remaining displacement is strictly positive and less than L, impossible as well.

## 5. The small exceptional prices

We spell out the [checksum choice](../astra63/checksum_alignment.md#a-sparse-simultaneous-choice-of-both-signs) to make the price scales and the number of deletions explicit. Set \(T\) to be the least power at least \(m^3\), \(d=2m^{12}+1\), and give each cell and low residue the label \(\lambda_{b,r}=2(bT+r)\bmod d\). Let E be the set of all differences of these labels. Then \(|E|\le(mT)^2=o(d)\) and \(1\notin E\). For each \(v\notin E\) use \(d^4\) copies in a list \(v_1,\ldots,v_w\) of length at most \(d^5\). Set
\[
    s_j=\log_2 T+100dj,\qquad
    P=2^{m s_w},\qquad
    f(y)=\sum_{j=1}^w v_j\,{\rm bit}_{s_j}(y)\bmod d .
\]
Thus \(m^C=o(P)\) at every fixed C. Each individual value of f, conditional on \(y\bmod T\), has probability \(O(1/d)\) under uniform y. Indeed the \(d^4\) copies of one supply an independent binomial of maximum mass \(O(1/d^2)\). The sum of masses in each residue class is at most \(1/d\) plus the total variation of the binomial, by comparison with means on consecutive d-blocks. That variation is at most twice its maximum mass.

Omit sites with \(r=y\bmod T<6m^2\), or \(f(y)-\lambda_{b,r}\in E\), or where any gap of bits strictly between consecutive designated positions is all ones. Also omit any site missing the bit pattern \(1,0\) at positions \(s_j,s_j+1\) for all copies of some \(v\notin E\). These losses are \(o(n)\), by the conditional bound, a union bound \(w2^{1-100d}\) and \(d(3/4)^{d^4}\) respectively.

At each remaining site i choose an occurrence with those bits of \(v=f(y)-\lambda_{b,r}\), and put \(q_i=2^{s_j}\). Then \(q_i\le P^{1/m}\le P\,2^{-100d}\) and \(y\pm q_i\) both have checksum \(\lambda_{b,r}\) and the same low residue r. Add the m prices \(2q_i+\eta\), \(1\le\eta\le m\). At any one offset \(\eta\), the values of \(x_i\pm(2q_i+\eta)\), over **all** retained i, occupy \(O(n/d)\) distinct integers for each sign. This follows by the conditional probability bound in each cell and each low residue.

Two small prices cannot give a power. Indeed let the sites be \((b,y),(b',z)\) in order and let k count their interruptions. At half a proposed power D the equality would imply
\[
             z+q_j=y-q_i+D-(b'-b)P-u,\qquad
             u=((6m+1)k+\eta+\eta')/2-l .
\]
Here \(1\le u\le 4m^2\) at large m and D is a power divisible by T, since it exceeds both \(q_i,q_j\). The resulting low residues are different. Subtracting u from \(y-q_i\) changes only low bits, and adding D modulo P changes at most one designated bit. Indeed the gaps of ones were excluded, and clearing the selected bit cannot fill any such gap. The checksum change is therefore zero or \(\pm v_j\) for a list value. Neither can give this nonzero difference of labels, by the definition of E. This includes both sites being in the same cell.

Delete every site whose fixed prices could collide with any small price. At each remaining site delete any **added** large price that could collide with any small price. The first cost in sites and the second cost in entries at each individual site are at most
\[
                            O_{N_0}(m^3\log(2m)\,n/d)=o(L/m).       \tag{4}
\]
Indeed the relevant powers lie between L and \(O_{N_0}(mL)\). Given such a power, the orientation, l, the small offset and an entry of a small signed image list, a fixed price type determines the other reference coordinate, and at a fixed site the other price is determined. The number of possible fixed types is at most ten. Also at each site delete any added price b with \(a+b-4\) a dyadic for a small price a of that very site. This costs just \(O(m\log B)=o(L/m)\) entries and is included in the allowance (4) by taking P as specified. The lists of small prices at retained sites remain unchanged. This proves all forward exclusions.

## 6. What still survives on these menus

**Reverse pairs.** For two sites in cells a,b and any \(\delta\in\{1,2,3,4\}\), prescribe even parity for a new price at the first, and parity \(\delta\bmod2\) at the second. The required bits in (3) are \(e=c_a,\ f=c_b+\delta\bmod2\). If \((a,e)=(b,f)\) modulo the period, then the two fixed powers agree and \(\delta\) is even. Use those fixed prices with increments 0 and 2 or 2 and 2. Otherwise choose z by (2). The two prices
\[
          2N_0 L+zL+u,\qquad 2N_0 L-zL+\delta-u
\]
are admissible before (4) for all even \(|u|\le L/(8m)\), by the second option of §4 and the original site trim. They sum to \(4N_0 L+\delta\). Each lost price excludes at most one u for its role, so (4) leaves a choice. In particular even the price-one reverse offset is covered.

**Runs and the upper bound on density.** At one site, take a fractional price displacement \(0\le v<L\) for which both \(x\pm v\) are farther than \(m^{100}+r+1\) from the cell boundaries. All but \(O(m^{100}+r)\) integer v qualify. Test (1) on the two cells they determine, using arbitrary repeated data for the other two pairs. Some \(0\le z<K\) places \(x+(v+zL)\) and \(x-(v+zL)\) in the two required double signs. Therefore the r consecutive prices starting there are individually admissible throughout each complete period in the high range, ignoring the last r boundary sites if necessary. The candidate starts for distinct v are distinct, and of the same parity as v. Each loss in (4) spoils at most r starts. In every interval of length at least \(\epsilon B\), at most \(O(N_0 L)\) sites are outside complete high periods. This proves the linear start count, e.g. with \(c=1/(10N_0)\). It also yields \(b_i=B-O(N_0L)\) and the gap bound.

In a high period of \(N_0 L\) sites only \(10/64\) of the sites have the first double sign, and the narrow extra regions around multiples cost \(O(1/m)\) in density. No prefix ending below \(N_0 L\) has more than \(m+2\) prices, and their minimum divided by m tends to infinity. For a prefix ending at or above \(N_0 L\), the number of periods touched in the high range is at most its total length divided by \(N_0 L\), with a harmless one-site allowance for integral boundaries. Thus the asserted \(1/3\) bound follows. Since every complete period has omissions, the largest width is \(O(N_0 L)=o(B)\).

**Triple filling.** For any integer \(T'\in[6N_0L,3B-6N_0L]\) choose integers \(u_1,u_2\) within L of \(T'/3\) and put \(u_3=T'-u_1-u_2\). There are \(\Omega(L^2)\) choices for which all six arguments \(x_j\pm u_j\) at the three prescribed sites are farther than \(m^{100}\) from boundaries. Indeed each of the six exclusions costs \(O(m^{100} L)\) choices. By (1), for each such choice take a z and use
\[
                             u_j+l_j z L,\qquad j=1,2,3 .
\]
Their sum is unchanged. All three lie in the high range since \(3K<N_0\), and they meet the double-sign rule. Any deleted price in one role rules out at most \(O(L)\) choices of the two initial integers since it fixes that role's residue modulo L. So (4) preserves the sum. This supplies the whole displayed interval for **every** triple. It already has width above B for large m. Each further menu therefore adds its entire hull by overlap of translates. Thus the losses relative to the full extremes stay at most \(6N_0L\). Since all minima are \(o(B)\), the central interval reaches more than twice its lower endpoint even after subtracting any offset up to four per term.

[Finite checks](check_sign_cells.py) and [receipt](check_sign_cells.txt) verify the small table, the rotation probabilities, local assignments to six positions, and sampled clocks and carries. The full list uses the union bound of §3. These checks do not enumerate its entire period.

The construction has true simultaneous arithmetic for every forward pair, with all indicated interruptions adjustable. It makes no assertion that these sets can be assembled into ordinary physical slots. In particular the displayed triple gain is unavailable to a forward test that can only use two positions.
