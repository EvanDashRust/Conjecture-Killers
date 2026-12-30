# Why opposite parity prices and all four reverse spacers can persist

30 December 2026 UTC. This is an **arithmetic example**, not a graph. It concerns the data of [interrupted alignment](interrupted_alignment.md) after selecting the larger cost at a forced odd interruption. It also tests the four reverse comparisons of [folded spacers](folded_spacers.md). It shows why obtaining a constant improvement solely from those assertions would be impossible.

## Statement

There are sequences of \(n\) plain sites in equal blocks, with \(o(n)\) sites unserved and total maximum interruption charge \(o(n)\), satisfying the following conditions.

* Every interruption has charges 1 and 3. A served menu \(A_i\) has an even power \(P\ge4\), an odd \(Q_i+1\) for an even power \(Q_i\ge4\), and a consecutive pair. The minimum prices tend uniformly to infinity. The maxima are \(o(n)\).
* For **every** pair of served sites \(i<j\), every choice of one price from each, and every choice of intermediate charges, the two prices plus all advances from i inclusive to j exclusive avoid powers of two.
* For every two served sites and \(r\in\{1,2,3,4\}\), their menu sum contains a power plus r. This includes all four offsets on removing two leads at each end. In particular the reverse offset two is realized at every neighboring pair.

The basic examples have sparse menus. The last section adds **linear-sized menus and a vanishing relative mesh**. No terminal comparisons beyond the ones stated are asserted.

## Coordinate blocks

Take \(m\to\infty\), ten or larger. Each block \(b=0,\ldots,m-1\) has \(P\) sites indexed by \(y=0,\ldots,P-1\), where \(P\) is a large power of two fixed below. Put \(n=mP\). Reference coordinates are
\[
                         x(b,y)=2bP+2y+3b.
\]
From a site \(i=(b,y)\) to a later site \(j=(c,z)\) put \(k=c-b\). Every intervening charge sum is
\[
                 2kP+2(z-y)+3k-2l,\qquad 0\le l\le k.          \tag{1}
\]
Use the same four fixed prices \(P,P+2,3P+1,3P+3\) everywhere. Pair them respectively as
\[
 P+(3P+1),\qquad P+(P+2),\qquad
 P+(3P+3),\qquad (P+2)+(P+2)
\]
for the four reverse offsets. We also use three variable prices \(2q_i+\eta\), \(1\le\eta\le3\), where \(q_i\) is a power. This gives \(Q_i=2q_i\).

Discard sites within \(4m\) of either block end. No fixed-fixed pair can now fail. Indeed a fixed price has the form \((1+2e)P+r\) with \(e\in\{0,1\}\) and \(r\equiv e\bmod2\), \(0\le r\le3\). For a power the two e values and k must sum to an even number. Thus the multiple of P from the two prices and (1) is \(2P\bmod4P\). The remaining displacement is strictly between \(-2P\) and \(2P\). The total exceeds \(2P\), so cannot be a power.

## A sparse simultaneous choice of both signs

Let T be the least power at least \(m^2\), let \(d=2m^{10}+1\), and in \(\mathbb Z/d\) assign different labels \(\lambda_{b,r}=2(bT+r)\) to all block and low-residue pairs \(0\le b<m,\ 0\le r<T\). Write E for **all** differences of labels, including zero. Then \(|E|\le(mT)^2=o(d)\), E is symmetric and \(1\notin E\).

For each \(v\in(\mathbb Z/d)\setminus E\) form \(d^4\) copies, in an arbitrary list \(v_1,\ldots,v_w\), so \(w\le d^5\). Put
\[
       s_j=\log_2 T+100dj,\qquad
       P=2^{s_w+100d},\qquad
       f(y)=\sum_{j=1}^w v_j\,\operatorname{bit}_{s_j}(y)
                                      \pmod d.
\]
Bits start at zero. For uniform y in a block, even conditional on its residue modulo T, each possible value of f has probability \(O(1/d)\). Indeed the \(d^4\) copies of 1 contribute an independent binomial variable. For a nonnegative unimodal probability mass function of maximum h, the total mass at a residue modulo d is at most \(1/d+2h\). Compare each entry to the mean over its own consecutive d-block and sum the variations. Here \(h=O(d^{-2})\) by the central binomial bound.

Discard all the following exceptions, amounting to \(o(n)\).

1. The residue \(r=y\bmod T\) is below \(3m\), or \(f(y)-\lambda_{b,r}\in E\). Use \(3m/T=o(1)\) and the probability estimate.
2. Some allowed v has no occurrence j with bits \(s_j,s_j+1\) equal to \(1,0\) respectively. The probability is at most \(d(3/4)^{d^4}\).
3. Some open interval of bits strictly between successive weighted positions consists entirely of ones. The probability is at most \(w2^{1-100d}\).

For every remaining i choose the indicated bit pattern at one occurrence j of \(v=f(y)-\lambda_{b,r}\), and set \(q_i=2^{s_j}\). Both \(y-q_i\) and \(y+q_i\) lie in the same block range, have residue r, and have checksum \(\lambda_{b,r}\). Indeed the weighted one is cleared for either sign, with the next zero turned into an unweighted one for addition. Thus for each b, both signs together take at most \(O(P/d)\) different values, by the conditional probability bound summed over r. Write their two lists as \(a_i=y-q_i\) and \(a'_i=y+q_i\).

## The pair exclusions

If two variable prices from \(i=(b,y)\) and \(j=(c,z)\) gave a power, (1) implies \(3k+\eta+\eta'\) is even, and for a power D
\[
        a'_j=a_i+D-kP-t,\qquad
          t=(3k+\eta+\eta')/2-l,\quad 1\le t\le 3m.
\]
Here D is half the cycle price, strictly larger than either q and therefore divisible by T. The subtraction of t changes only the low bits and does not change the checksum or any gap of unweighted bits above them. The residues of \(a'_j\) and \(a_i\) differ, so their labels differ. But adding D modulo P to \(a_i-t\) changes the checksum by zero or by some \(\pm v_u\). Indeed a binary carry cannot touch two weighted bits since that would require an intervening gap of all ones. Such a gap is still excluded after **subtracting** \(q_i\), which only cleared the chosen bit, and after subtracting t. If \(D\ge P\) no bits change. No nonzero difference here belongs to E, contradicting the distinct labels.

Finally a variable price at i and a fixed price at any other site can sum with their advances to a power only between P and \((2m+10)P\). There are \(O(\log m)\) powers in this range. For each order, variable-price offset, fixed price, target power, and one of at most \(m+1\) reductions \(2l\), the **reference coordinate** of the fixed-price site is determined by
\[
              x_i\pm(2q_i+\eta)
                        =2bP+3b+2(y\pm q_i)\pm\eta.
\]
Over all i these take only \(O(n/d)\) values. Delete every potential fixed-price site in this list of collisions. This costs \(O(nm\log m/d)=o(n)\) further sites, since reference coordinates are injective. Deleting sites means declaring them unserved and retaining their advances. All pair tests now hold simultaneously, with \(3P+3=o(n)\) and \(3(m-1)=o(n)\).

## Extension with large menus

Here we also achieve \(|A_i|\ge c\max A_i\) with one absolute \(c>0\) and maximum consecutive gap, including the initial gap from zero, uniformly \(o(\max A_i)\). No half-density bound is claimed.

Subdivide the reference period \(4P\) into 16 cells of width \(h=P/4\). Take the word
\[
                       w=0000010011111011,
\]
periodically extended as a function of integer cell indices. It has \(w_{j+8}=1-w_j\) and no reflection symmetry. For clarity, the counts of \(j\bmod16\) with \(w_j\ne w_{a-j}\), for \(a=0,\ldots,15\), are
\[
               10,8,10,4,2,8,6,4,6,8,6,12,14,8,10,12.
\]
Keep the \(mP\) sites indexed as before. Starting at the unshifted coordinate \(u=2bP+2y\), put a 1-or-3 interruption exactly when passing between successive cells of different letters. With \(d_i\) the number of preceding switches the reference coordinate is now \(x_i=u+3d_i\), with parity \(w_{\lfloor u/h\rfloor}\). Delete the sites at unshifted distance below \(100m\) from any cell boundary, costing \(o(n)\). The cell and checksum parameters are integers for all sufficiently large m.

The simultaneous choice and proof for variable-variable prices remain unchanged with these replacements:

* The term \(2kP\) in (1) is \(2(c-b)P\), and now \(k=d_j-d_i\le8m\) in \(3k-2l\).
* Discard residues below \(20m\) instead of \(3m\). The positive t in the pair test satisfies \(t\le20m\), and the formula for \(a'_j\) uses \(-(c-b)P\) instead of \(-kP\).
* In the sparse sign lists replace \(3b\) by \(3d_i\), using at most eight values per b. The deletion for fixed-variable pairs still costs \(O(nm\log m/d)\).

Every nonvariable price a at i, fixed or added below, will have the property
\[
   x_i+a\in U,\qquad x_i-a\in V,\qquad
   U=\{t\in\mathbb Z:t\bmod 2=w_{\lfloor(t-P)/h\rfloor}\},\quad
   V=\mathbb Z\setminus U.
\]
Moreover each of these two integers is at distance at least \(20m\) from the grid of cell boundaries. The four fixed prices have this property. At \(P,P+2\) the plus position reads the original letter, the minus position its complement. At \(3P+1,3P+3\) the parity is flipped and the two letters exchange roles. The boundary trim absorbs all shifts. Thus all nonvariable pairs are safe. A power would exceed \(2P\) and hence be divisible by \(4P\). For a tested pair in order this would give
\[
                       x_j-a_j \equiv x_i+a_i+2l\pmod{4P}.
\]
The right side is still in U since \(2l\le16m\) and is even, whereas the left side is in V.

At every served site add **all** integers a in
\[
                 [4P,\ 4P(1+\lfloor\sqrt m\rfloor))
\]
with the two required memberships and the \(20m\) buffer. There are \(\Omega(P)\) of them per complete period for each i. Indeed for a real position \(s=(x_i+a-P)/h\) the reflected position is \(s'=(2x_i-2P)/h-s\). The measure of s in one period with \(w_{\lfloor s\rfloor}\ne w_{\lfloor s'\rfloor}\) is at least two. As the reflection parameter varies between consecutive integers that measure interpolates linearly between two entries of the displayed count list. This follows by dividing each unit cell according to the two possible reflected cells. On each of the boundedly many resulting intervals with unequal letters, one parity of the integer a gives the two required memberships. The intervals together have length at least \(2h\) in the a coordinate. Rounding and imposing the buffers cost \(O(m+1)=o(P)\) entries.

Finally delete every **added** a giving a possible collision with any variable price. For any fixed i the two signs of a are determined up to translation by the old sparse sign lists and choices of order, target power, and reduction. A target must lie in \([4P,(3m+20)P]\) for large m. Thus at most \(O(nm\log m/d)=o(P)\) prices are deleted at each i, retaining \(\Omega(P)\) per period. These estimates do not require the deleted price lists to agree at different sites. The variable prices and the four reverse solutions are still present. The new maximum is \(O(P\sqrt m)=o(n)\), and all gaps are \(O(P)\), as asserted.

This arithmetic construction therefore retains substantial regularity at large prices. An argument using denser service of cheap odd prices, comparisons with more pieces, or the actual geometry of a parity-changing interruption would impose extra conditions not tested here.
