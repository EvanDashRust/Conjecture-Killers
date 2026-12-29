# A numerical control closed under arbitrary compatible binary grafts

29 December 2026 UTC. This strengthens the scope of the arithmetic control in [fresh pairs](fresh_pair_model.md), at the cost of a quadratic price range. It gives **integer menus only**. No graphs are produced. The construction does not imply failure of a graph conjecture or realization of any of the tested integer menus.

## 1. Tests

Call a pair of raw menus \(A,B\) compatible when \(A+B+4\) contains no dyadic, where dyadics are powers of two at least four. In a genuine ordinary derivation, two disjoint copies of compatible bodies can form the two branches of an ordinary parallel split. The new raw menu is
\[
                         A\star B=(A+2)\cup(B+2).
\]
Fresh copies are licensed when the order fits, in particular for any fixed finite construction when \(N=\infty\). These conditional tests therefore matter in an argument by a growing sequence.

For every sufficiently large h there is a complete plain binary tree of height h, with a menu assigned at every node, constructed by the above operation. Start afresh with all of its leaf menus. Allow arbitrary repetitions and any number of applications of \(\star\) to compatible pairs, including pairs assembled by previous such operations. **All** resulting menus have the following properties:

* Their minimum is \(\Theta(h)\), maximum \(\Theta(h^2)\), and difference gcd one. They have a unit step, a positive constant density in the whole price range, and absolute gaps \(O(h)\). For any fixed \(0<\gamma<1\) they satisfy the charged detour margin eventually.
* Each menu contains a dyadic and prices one below, two below and one above dyadics. The dyadics may differ. In particular each branch of a new compatible pair supplies a dyadic after adding its two leads.
* For any \(m\ge1\) resulting menus and \(k\ge0\) ordinary donor menus of maxima at most \(J=\lfloor h/\log_2(2h)\rfloor\) as in [the fresh comparison](fresh_pair_model.md#1-the-tests), their arithmetic sum shifted by **any** integer from 0 through \(m+k+1\) contains a dyadic. Repetitions are allowed. The donors have unit steps, the ordinary charged margin with fixed \(\gamma>0\) and the [explicit sum estimate](route_trim.md#an-explicit-interval-loss).
* No compatible graft can raise the height beyond h, even when the shapes and sizes are chosen adversarially. This is a feature of this model, not an upper bound on heights of physical trees.

## 2. Initial entries

Number levels by height above the leaves, which have height zero. A leaf carries bits \(b_r\) for \(1\le r\le h\), specifying its left or right turn leaving its ancestor of height r. There is exactly one original leaf for each bit vector.

Let \(W_0\) be the first power at least \(1024h\); let \(T=\lceil C_1 h\rceil\) with fixed \(C_1\) sufficiently large, in particular \(T>10W_0\); and let W be the first power strictly above \(64(T+W_0)\). Use the following entries in each leaf.

**Basic powers.** Use the [elementary greedy requests](plain_palette.md#2-a-numerical-control-on-any-possible-sharpening), with the fixed convention that after a requested edge its witness always goes left. Each outgoing edge of a node of height r requests one power P by placing \(P-2r\) at the specified witness leaf. The two requests at a node use different powers. Each leaf requests one power itself. Take a palette of \(\lfloor\log_2 h\rfloor+3\) consecutive powers starting at \(8W\).

For clarity, at depth d measured **from the root**, forbid the label of an ancestor edge at depth \(d-2q\), \(q\ge1\), if the current node is below that edge, the next \(q-1\) turns on its path were left and the following turn right. If \(q<r\) both give a forbidden label, then \(r\ge2q\). Indeed the right turn at step \(d-r+1\) would otherwise lie among the required left turns after the earlier edge of the q test. Thus the palette suffices. If two basic requests could sum to a dyadic after their lifts to opposite branches at a common ancestor of depth s, their powers would have to agree. Distinct powers miss every dyadic sum even after an error of \(4h\). For equal powers the request depths i,j must satisfy \(i+j=2s\). Equal depths force the two distinct labels at s. For \(i<s<j\), the earlier request's witness diverged from the later one immediately after \(s-i\) steps from depth i, so the exclusion rule applies at j. This proves that the original tree has no such collision.

At just one leaf add also \(P-2(h+1)\) for a separate power P, for the root's two-below test. Its single occurrence prevents a same-label collision on the original tree.

**Odd offsets.** At two further powers P use respectively \(P-r\) for all odd integers
\[
                -2h-1\le r\le T+2h,\qquad
              r\equiv1\quad\hbox{or respectively }3\pmod4 .
\]
Use consecutive new powers throughout these extra assignments. Thus every aggregate reached using an equal number \(j\le h\) of lifts offers all odd offsets between \(-1\) and T, one offset at a time and with the power chosen accordingly. At a true original split the two leaf prices both shift by the same even number. Equal odd labels therefore sum to two modulo four after the shifts. Distinct powers still miss by their large separation, and a pair of different parities has odd sum. Write P for the greatest power used so far. It is \(O(h^2)\).

## 3. Markers that test every graft

Number the following marker names consecutively from 1. With each name n associate \(z_n=(2n+1)W\). A marker with parameters \(n,s\) contributes the two prices
\[
                            D+z_n-s,\quad D-z_n-s,
\]
where D is the first power above \(64(P+\max_n z_n)\). Use each name with just one value of s. The insertions in a leaf are:

* For each \(1\le r\le h\), the name \((r,b_r)\) with \(s=2r\).
* Two universal names with \(s=0,2(h+1)\) respectively.
* A universal name for each odd integer \(s\in[1,2h+1]\).

There are \(O(h)\) names, hence \(D=\Theta(h^2)\). At two distinct leaves with first separation at height t, the relevant sum is the two leaf prices plus \(4t\). Two markers can give a dyadic only if they have the same name and opposite signs, by \(z_n\ge3W\), the spacing \(2W\) and the choice of D. Then \(s=2t\) is necessary. This requires equal bits at their separating height t, impossible. A marker paired with a basic entry can only approach D, but the odd multiple \(z_n\) differs from each basic power, an even multiple of W, by at least W. A marker with odd s paired with an odd-offset entry is excluded by the same spacing, including the bounded errors.

**Modular entries.** Use the residue band from [the fresh-pair model](fresh_pair_model.md#3-choosing-the-prices). Include all even prices of residue in \([3W_0/16,7W_0/16]\) modulo \(W_0\), with every multiple part from \(W_0\) through D. Also include the odd prices in the same band only at multiple part \(V=W_0\lceil2T/W_0\rceil\). Two modular entries lifted to sibling choices have nonzero residue modulo \(W_0\) and sum above \(W_0\). A modular entry with an even basic price or any marker of matching parity likewise has nonzero residue, since the subtractions at markers are at most \(2h+2\). An odd modular entry with an odd-offset price at a basic power has sum strictly above that power and below the next. This proves all original exclusions. The modular entries already give the asserted density, unit pair and gap properties on each leaf and every equal-height aggregation through height h.

## 4. The invariant under arbitrary reuse

Inductively every resulting menu of height j has the form
\[
                         2j+\bigcup_{x\in S} A_x ,
\]
where \(A_x\) are original leaf menus and the low j bits \(b_1,\ldots,b_j\) of leaves in S run exactly once over all words of length j. This starts with j zero for a leaf. The upper bits are **not** assumed fixed across S.

To graft a height i to a height j, \(i\le j\), the price shift on a pair of leaf entries is \(2(i+j+2)\). Put \(s=i+j+2\). If s is odd, the universal marker of this s gives a forbidden \(2D\). If \(i<j\) and s is even, then \(1\le r=s/2\le j\). The height-j aggregate contains both values of bit \(b_r\). Whatever bit the other aggregate supplies, a common marker \((r,b_r)\) gives \(2D\) again. Thus only equal heights can be grafted. Two aggregates at height h are incompatible by the universal \(2(h+1)\) marker.

At equal heights \(j<h\) the same-signature obstruction applies to bit \(b_{j+1}\). Hence a compatible pair must have a **uniform** next bit on each side, with opposite values on the two sides. The induction invariant follows. Other entries may impose further incompatibilities. Sufficiency of the bit criterion is unnecessary.

In particular each aggregate inherits a basic power request from the original row at height j. Indeed a prescribed suffix consisting of the requested turn followed entirely by left turns is present among the low j bits, and its own original ancestor made such a request. Likewise at \(j<h\) the all-left suffix of length j is the continuation of a request one row higher, whatever the value of its next bit. It gives two below a power. At \(j=h\) all leaf words occur and the special request serves instead. Odd offsets already supply one below and one above a power.

## 5. Serial comparisons

For two resulting menus at heights i and j, \(i\le j\), a shift of \(u=0\) or 2 gives a dyadic by a common marker with
\[
                               s=i+j+u/2 .
\]
Use a universal one when s is zero or odd. For positive even s, \(s/2\le j\), so the bit argument applies again. For a shift of one or three take a cheap even modular price in one menu and the matching odd offset in the other. Such a cheap price is at most \(3000h\) even after all the lifts.

The remaining arithmetic is included to specify the donor scope. With \(k\ge1\) donors of combined maxima B and individual maxima at most J, their endpoint loss is at most \(C_2h\) for an absolute \(C_2\). If \(B>C_3mh\) for sufficiently large fixed \(C_3\) depending on \(C_2,\gamma\), take a cheap price in each of the m model menus. After adding these and the fixed shift u, the donor interval has excess at least
\[
                      \gamma B+k-3000mh-m-k-1-3C_2h>0.
\]
Otherwise \(B\le C_3mh\), also using \(B=0\) when there are no donors. Choose \(C_1>100(C_3+3001)\). With donors and \(m\le4\), take cheap prices on all but one model menu. Their sum with u and chosen donor prices can be made odd by one donor unit step, and is at most \(3000mh+2B+m+1<T\). Use that odd offset in the remaining menu.

This leaves \(m\ge5\), and \(m=3,4\) without donors. Let X be u plus any chosen donor contribution, so \(X\le2B+m+1\). Use only modular entries, with the actual lifts \(2j_i\) of the m menus. Take the odd band at V in exactly one if X is odd, and take the even bands in all other cases and positions. The m residue intervals together cover every integer of the required parity in
\[
                  [3mW_0/16+1,\ 7mW_0/16-1] .
\]
For \(m\ge5\) choose residues to cancel \(X+2\sum j_i\) modulo \(W_0\). For \(m=3,4\) use the residue sum exactly \(W_0-X-2\sum j_i\), within the displayed interval since \(X=u\le m+1\). By varying the multiple parts, the resulting totals give consecutive multiples of \(W_0\) from at most \(X+2mh+2mW_0+V=O(mh)\) through at least \((m-1)D\). A power of two is included. This proves all the tests.

The number of feasible numerical grafts need not be small. What is controlled is the address coverage of **each** such graft. No fresh comparison using only these series lists and the indicated small donors can distinguish this family from the tested conditions. Additional physical information, for example on subgraphs reached through internal contacts rather than the two poles, remains outside the construction.

[Finite controls](check_graft_control.py) exercise the request and marker channels, all grafts through height three and the original tree at height four, including every pair at shifts zero and two. The [receipt](check_graft_control.txt) is separate from the modular and donor arguments.
