# Two failed leaves below one parent

This treats the bridge-leaf setting of [failed depth projection](failed_depth_projection.md), not clean exact pieces. In particular a W opening with a **rigid** terminal may be present. The two-site tree comparison still controls groups of such leaves. A single pair can survive the menu tests, even with all ordinary ring comparisons between the poles used below.

## What the short comparison forces

Take two failed bridge-tree leaves v,w with common parent p. Use the simultaneous pair exclusions at fixed bare distances from the mixed-entry test. In the following notation W is a successful child with a unit change to **each specified label**. It gives a full pole with at most one lead. V is a nonbare direct slot. D is a bare direct edge. Pairwise power openings through two W's, through W and V, or between any two directly exposed contacts are excluded. W and D do not have that joint exclusion.

At each leaf keep the W and either D or an R. Here R has a bare edge to an extra site u, then two exits there, one D and one V. The R fold alone succeeds and has bounded maximum. Expose the exits at u separately. Use distinct actual contacts when unfolding a choice. The fixed-price projections and the two adjustable-end tests of the original application are needed for these assumptions.

* D,D is impossible by distance two. Thus some leaf uses R. Its V must have two paid leads, since any smaller lead count would put its two-pole total with the adjacent W at most three. Both W's also have exactly one lead by the same test at distance two.
* At p, each R leaf offers a **bounded power** by walking to u and taking V. Indeed if S is the charged V menu, then \(S+1\) has no dyadic by the R fold. The [triangle comparison](pole_phases.md#two-poles-in-one-comparison) gives a dyadic in \(S+\{1,2\}\). Hence \(S+2\) supplies the assertion, of cost at least eight. A D leaf supplies two. The two selected powers at p are different, since equal ones would close through p by the direct-contact rule.
* No third W at distance at most two, nor V at distance at most one, can lie on any other side of p. The one-site [terminal-tree comparison](terminal_trees.md) uses two arms each with one lead and one step, then a third with at most three paid units, spending at most one bivalent. Two such fork centers joined along their free sides are at distance at least **four**. Take the two-site tree with the two W arms at each end. Each arm has cost two besides its pole, so a connecting link of up to three steps spends at most one bivalent in total. All resulting pairs are W,W.

The obstruction to excluding one fork by the same method is exact in the budget. With R,R the four adjustable arms in order are V,W,W,V with consecutive gaps \(1,2,1\). Both extreme V's cost one excess bivalent. In the R,D case retaining the three adjustable arms leaves the remote W two steps away from the middle W. Both the V and the remote W cost one excess. Taking only two arms does not help, as their total is at least four besides the poles. A comparison using a rigid arm also has to avoid cashing out at one of the permitted W,D openings.

## Price control with all ordinary rings

Here is a degree-relaxed family for those **local tests**. This is not a full graph counterexample. Take \(K,b\) powers of two with \(K\ge2^{22}\), \(b\ge64K\), and K growing. Use menus A and B for charged V prices,
\[
\begin{split}
 A&=[64,72]\cup[192,200]\cup\{116,122,126,137\},\\
 B&=[1024,1152]\cup[3072,3200]\cup
 \{2046,2044,2042,1984,1919,1916,1856,1792\}.
\end{split}
\]
All intervals are integer intervals. These V prices are at most 3200. The first leaf has R using A and a W with charged menu X. The second leaf has either D or R using B, and a W with charged menu Y.

Construct a finite set I of small offsets. Start with \(64,128,132,1024,2048,2052\). For each \(i,j\ge0\) with \(m=i+j\ge2,\ M=i+16j<256\), choose
\[
 64M+m+1+v \ \le d\le\ 72M-2m-4+v,\qquad
 d\notin (A\cup B)+\{1,3\}.
\]
Use \(v=0\) or, if \(i>0\), also allow \(v=128\). Add d to I. The [checker](check_failed_forks.py) takes the first eligible d, trying zero first, and verifies all 2,173 pairs. There are 2,074 distinct offsets including the seeds and all are below 32768. Put
\[
\begin{split}
 I'&=I\cup\{3,4,6\}\cup\{2^j:16384\le2^j\le b\},\\
 T&=[b,b+K/256]\cup[3b,3b+K/256]
       \cup\{5b/4,11b/4-1\}\cup\{2b-d:d\in I'\},\\
 \rho&=5K/16,\qquad H=7K/16,\qquad
 T'=T\cup\{jK+\rho:1\le j\le4b/K\},\\
 X_0&=T'\cup\{2b-1,4b-2\},\qquad
 Y_0=T'\cup\{2b,2b-2,4b-1\},\\
 X&=X_0\cup(X_0+H),\qquad Y=Y_0\cup(Y_0+H).
\end{split}
\]
Use a fresh set of actual exterior labels for each contact. No comparison across different examples is asserted.

The following are the required exclusions.

1. \(A+1,B+1,A+4,A+5,B+5,A+B+4\) have no power. This is a direct finite test. D,D costs across leaves are five or six. These are all the direct and R cases, including within each R.
2. \(X+Y+2\) has no power. Ignoring the grids and H shift first, the only candidate is \(4b\), since the upper sum is \(8b-1\). A low and a high band already sum to at least \(4b\). The two intermediate isolated levels sum to \(4b-1\), and neither meets the needed complement in any other band. The centers \(2b-d\) cannot have offsets summing to two, since X has only 1 among offsets \(0,1,2\), and Y has just 0 and 2. A center with \(d\ne b\) is at least \(3b/2\), separating the other cases.
3. No sum of one A or B, one X or Y and shift 1 or 3 is a power. At a center this is exactly the exclusion in constructing I. The remaining offsets in \(I'\) and the added small offsets or high isolated terms miss it too.
4. To include grids and shifts in 2 and 3, measure residues modulo K in units of \(K/1024\). Every term of \(X_0,Y_0\) lies within 16 of \(J=\{0,-512,-256,-128,-64,-32,320\}\) modulo 1024. The distances of \(-H,-2H\) from \(J+J\) and of \(-\rho,-\rho-H\) from J are at least 64 in these units. Even 3209 costs less than one unit. All tested sums exceed K. Thus the extra cases are excluded.
5. Each W plus either one or two does contain a power. In particular the last failure at the first leaf uses \(4b\) via R, and at the second uses \(4b\) via D or \(2b\) via R. No adjusted path to the other R label replaces this rigid terminal.

The six **uncharged** pole menus to test are
\[
                      A-2,\ B-2,\ A\cup\{1\},\ B\cup\{1\},\
                      X-1,\ Y-1 .
\]
The middle two are the actual folded R poles. The single and two-pole tests of [pole phases](pole_phases.md), allowing a terminal edge as the price-two alternative at shift one, are checked in the script. For the same tests at growing b the witnesses scale. For either W use its low band for nonpositive shifts in charged prices, and the offsets \(1,2,3,4,6\) for the positive shifts, using the isolated high term for 1 or 2 if needed. For W with an A or B use the offsets \(64,128,132\) or \(1024,2048,2052\) giving the nonpositive shifts through −3 and charges 2 and 6. For W with an R use also its direct edge, in particular for raw offsets 2 and 4. For two W's the two isolated intermediate levels give charge 1. At raw offsets 4 or 5 use charges 2 or 3 from center offsets \(1+1,\ 1+2,\ 0+2\) as appropriate, and at offsets 6 to 9 use charge 6 by taking both center offsets 3.

## Ring proof

Take m copies among the first four types and n among the last two with \(m+n\ge2\). Let i count A types and j count B types and put \(M=i+16j\). Write r for the number of R types. At prescribed raw shift \(0\le t\le m+n+1\), taking the S option at each R, where S denotes its A or B, the required total is the sum of the charged A,B,X,Y terms minus
\[
                  c=2(m-r)+n-t,\qquad
                   -m-1\le c\le2m+n .
\]

**No W.** If \(M\ge256\), the A,B bands fill \([64M,200M]\). Each interval has width \(8M\) and successive starts, raising one chosen band at a time, differ by at most 2048. Subtracting c still leaves a dyadic. Below 256 the script tests the full range of signed shifts from \(-2m\) to \(m+1\). For the four incomplete rows it directly tries the individual R counts with the price-one alternatives. This is a finite bitset sum, not a search for graph realizations.

**At least one W.** For the common arrangement let u be a power in \([n+1,3n-1]\). Express \(ub\) by a designated \(2b\) and \(n-1\) more terms from \(b,2b,3b\), using at most one more \(2b\). This is possible by parity. The latter \(2b\) can be paid with shortfall \(\epsilon\le1\), using \(2b-1\) at X and \(2b\) at Y. There remain at least \((n-2)_+\) bands each permitting all increments through \(K/256\).

* For \(m\ge2,M<256\), pay the designated term with shortfall d chosen in the finite construction. The small slots supply \([64M+v,72M+v]\), changing one A band if \(v=128\). Their required total is \(d+\epsilon+c\). By the choice of d this is at least the lower end and exceeds the upper end by at most \((n-3)_+\), paid by the W bands.
* For \(256\le M<b/128\) take d the least power at least \(64M+m+1\). It belongs to \(I'\), since \(d\le b\) and \(d\ge16384\). The required total is again \(d+\epsilon+c\), at least \(64M\) and at most \(132M+n+3\). Use the full band sum and any needed W increments.
* For \(M\ge b/128\) use W base sums from \(nb\) through \(3nb\) in steps of b, allowing at most one unit of shortfall per total by the same parity argument. The intervals of width \(136M\) overlap. The two extremes need no shortfall, and the resulting range contains a dyadic.
* For \(m=1\), if \(c\ge0\) use the designated shortfall 64 or 1024. The small slot has width at least eight, enough for \(c+\epsilon\le n+3\) with the W increments. If \(c<0\) this is an R. When \(n=2\) use the same designated shortfall at \(ub=4b\) and use shortfall 3 at the other W, so the small increment is \(c+3\). Otherwise take the direct 1 at R, leaving a W sum plus 2 or 3. For \(n=1\) use the corresponding W offset. For \(n\ge3\) use designated shortfall 6 and pay the remaining correction on a W band.
* For \(m=0,n\ge3\) the same designated shortfall 6 works since \(-1\le c\le n\). The case \(n=2\) was checked directly above.

These tests cover all ordinary rings using the six poles in one scale. The two arms of a single R are never asserted to be independent choices in an actual through path.

## Degree-relaxed realization

Use [the two-stem construction](failed_contact_word.md#degree-relaxed-realizations-and-fine-meshes). For A and B take the uncharged menus \(A-2,B-2\) with designated lengths and total common stems \((67,16),(1027,128)\) respectively. Both are checked literally. For X or Y take \(X_0-1\) or \(Y_0-1\), designated length \(K+\rho-1\), stem total \(9K/32\), and the displayed H for the bypass of the two inward label sockets. The internal cycle exclusions use exactly the same residue checks as there, including distance 64 from \(2(9K/32)\) to \(J+J\). The three socket menus have consecutive runs of length at least \(K/256\) and every gap including the first is at most \(4K\). The scale b can grow arbitrarily fast relative to K. Add the bare D of each R, which preserves its folded dyadic exclusion since S plus one misses every power.

The [script](check_failed_forks.py) and [receipt](check_failed_forks.txt) verify the finite claims and sample large parameters. The many additional bivalents in these constructions are essential limitations. This is a control on the displayed pricing rules even when tested together. It says nothing about the existence of a full host, multiple such forks with repeated real labels, or their extension to an unbounded tree. An extra one-defect comparison on another geometry could still disallow the pair.
