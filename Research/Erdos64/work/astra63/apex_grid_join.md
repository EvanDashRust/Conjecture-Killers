# Removing a large local step by positive choices on other intervals

31 December 2026 UTC. Arithmetic for [the changing entry](apex_end_banks.md). The crucial comparison is between a menu of ordinary through changes at an index and a different menu for an endpoint at **that same index**. The two are not used together. The actual corrections instead use earlier indices alone.

## 1. Ordered setup

Let H tend to infinity, \(L=\log_2(4+H)\), and let M satisfy \(H^\alpha\le M\le H^3\) for fixed \(\alpha>0\). Take parameters \(1\le S\le 2B,\ B\le H^2\). Consider at least \(M/L^{100}\) ordered sites with positions \(F_i\) in an interval of length \(4 B M\), spaced by at least B. A baseline at a site costs \(b_i\in[B,2B]\). Intervening fixed costs are included in the positions. At each site use an ordinary integer menu \(V_i\subset[1,b_i]\) including \(b_i\), with a common true difference gcd \(1\le g<2000\).

At site i the two end accesses have prices \(l_i,r_i\) of size at most \(4B\), on the left and right respectively. Assume \(F_i+l_i\bmod g\) is constant and \(l_i+r_i-b_i\bmod g\) is a common residue recurring at arbitrarily large powers. For each \(i<j\) the actual price test includes
\[
               F_j-F_i+r_i-b_i+l_j+
               \sum_{i<k<j}(V_k-b_k)
                        +\text{left access increments at j}.   \tag{1}
\]
The last increments are available together with any indicated intermediate choices. They require no variation on the right access at i. The sense of left and right can be reversed throughout before the test. Suppose we have all the following.

* In \(V_i-b_i\) we may use arbitrary subset sums of negative integers of magnitudes at most \(2S\), with summed magnitudes at least \(B/L^{180}\).
* Also there is a set \(X_i\subset(V_i-b_i)\cap[-2S,0]\) containing zero. We use either an individual element of this set or the preceding independent changes.
* On the left access at i, for some integer \(1\le d_i\le2B\), the increments include every multiple of \(d_i\) in a real interval of length \(S L^{500}\) within \([0,2B L^{510}]\). Simultaneously there are \(R=\lceil L^{80}\rceil\) extra independent increment sets \(U_{i,a}\subset[-10S,10S]\), each containing zero, with
\[
                        |(X_i-U_{i,a})\bmod d_i|
                                        \ge d_i/L^{60}.         \tag{2}
\]
Take all these sets to be integer sets.

**Claim.** For large H some test (1) attains a dyadic of size at least four. The logarithmic powers are deliberately loose.

## 2. The residue growth test

For finite nonempty integer sets \(Y,X,U\) and any integer \(d>0\),
\[
            |Y+X|\ \ge\ |Y|\,
                \frac{|(X-U)\bmod d|}{|(Y+U)\bmod d|}.          \tag{3}
\]
Here the left side and the factor \(|Y|\) count ordinary integers. In the cyclic group let \(Y_t\) be the set of residues occurring at least t times in the integer list Y. By the Ruzsa triangle inequality
\[
                 |Y_t+X|\,|Y_t+U|\ \ge\ |Y_t|\,|X-U|
\]
on residues. Indeed fix one pair representing each difference and translate it by each member of \(Y_t\). The two translated entries recover both the difference and the translation. Use the upper bound \(|(Y+U)\bmod d|\) on the second factor. Every residue in \(Y_t+X\) occurs at least t times in the integer set \(Y+X\), by translating t distinct representatives by one fixed integer of X. Summing over t proves (3).

Group the ordered sites in successive disjoint blocks of \(\lceil L^{90}\rceil\), omitting a final remainder. Find one possible **end** j in every full block in this way. Start R separate helper sums \(Y_a=\{0\}\). Scan the block. At i set \(d=d_i\) and test
\[
                           |(Y_a+U_{i,a})\bmod d|
                                  \ge d/(2L^{60})              \tag{4}
\]
for every a. If they all pass, stop with end j at i. Otherwise assign just this one site i to a failing a and replace \(Y_a\) by \(Y_a+X_i\). By (2)–(3) its integer size more than doubles. Since every sum is in \([-2S\lceil L^{90}\rceil,0]\), there can be at most \(O(L)\) assignments per a. Thus the scan succeeds within the block. In particular these helpers are all strictly earlier than j and in separate sites. No common divisor among their various \(d_i\)'s was needed.

## 3. The resulting progression and its extension

Work at end j with \(d=d_j\). In \(\mathbb Z/d\), the sum of the R sets in (4) contains the subgroup of all multiples of some \(e\mid d\) with \(e\le 4 L^{60}\). To see this, let e be the index of its stabilizer. The sum contains zero. If e is larger, each set projects to at least \(e/(2L^{60})>2\) classes modulo e. The projected sum is aperiodic and [Kneser's inequality](https://arxiv.org/abs/1303.3539) gives at least \(1+R e/(4L^{60})\) classes, impossible.

Actual representatives of these residues cost in absolute value \(O(S L^{90})\). Use the full progression at j independently. After clipping by this much on either side, every multiple of e in the clipped interval is a true increment with the selected helpers. In particular the interval has length at least \(S L^{499}\). The required integer for each target is obtained by subtracting the genuine helper and extra-menu contributions, and only then choosing a multiple of d.

Retain all the chosen ends, in order. For two such ends \(i<j\) at **retained rank difference** h at least \(L^{1000}\), all intervening chosen ends are in other complete blocks than j. None of their ordinary menus is used by the helpers at j. Take e such intermediate indices aside, using their whole \(V_k-b_k\) later. In the others use the independent savings from the first bullet of §1. Their combined positive magnitude is at least \((h-e-1)B/L^{180}\).

Partition these savings into groups of at most e terms with summed magnitude divisible by e, apart from fewer than e unused terms. This is possible by finding a nonempty zero sum among any e remaining terms using the e initial partial sums with zero also included. Each such group can independently be taken or omitted. Its change has magnitude at most \(2Se\), smaller than the available progression width. Thus adjoining them extends the grid of multiples of e downwards by at least
\[
                      (h-e-1)B/L^{180}-2Se .
\]
This shift is negative in the physical price. The e reserved full menus together represent every multiple of g modulo e. Indeed each contains zero and generates the subgroup of multiples of g. Before complete coverage, each addition increases occupancy, since otherwise the old sum would be invariant under all the generators. The cost of a representative is between \(-2Be\) and zero.

The initial grid was inside \([0,2B L^{510}]\), and \(|r_i-b_i+l_j|\le10B\). Consequently (1) contains **every** price in the common recurring residue modulo g throughout
\[
              [F_j-F_i-h B/L^{182},\quad F_j-F_i-B L^{511}].
                                                                   \tag{5}
\]
Indeed the unadjusted base in (1) has that residue, by the two congruence assumptions. Choose the reserved model of the required increment modulo e, with g-divisible target increment. The resulting multiple of e is strictly inside the extended grid by the displayed margins. This argument uses only the ordinary menus of intermediate sites, some of them just as fixed zeros.

## 4. Spacing on the original axis

There are at least \(M/L^{192}\) retained ends for large H. Put them in a translated dyadic interval of length \(P_0\asymp BM\), using \(P_0\ge4BM\). Use a power K between \(L^{500}\) and \(2L^{500}\). At a tested parent of length \(4P\), where P itself is a power of the required residue, split into K consecutive equal children of length \(t=4P/K\).

In each quarter discard the last
\[
                         \lceil 5t L^{182}/B\rceil
\]
currently retained points or all if fewer. Pair each child of the first quarter to the child \(K/4+2\) places later. If both have surviving points, their separation lies in \([P+t,P+3t]\) and their original retained rank gap is at least \(5t L^{182}/B\) by the discard in the first quarter. Whenever \(t\ge B L^{1200}\), (5) supplies P, impossible. Thus the occupied length drops by at least a quarter.

For the first round take the largest eligible \(P\le P_0/4\), splitting the initial dyadic interval at this scale. For subsequent rounds take the largest eligible \(P'\le t/4\), splitting the surviving children into such parents. These are exact partitions by divisibility. After the bounded initial threshold the exponents giving the chosen residue are recurrent with bounded gaps, uniformly since \(g<2000\). So the scale ratio per round is at most \(C_3 K\). Take \(C_4\log L\) rounds, rounded up, with a sufficiently large fixed \(C_4\). Even the smallest children satisfy \(t\ge B L^{1200}\), since \(M\ge H^\alpha\) and the total scale loss is \(\exp(O((\log L)^2))\).

Total discards are \(O((\log L)M L^{182}/K)=o(M/L^{192})\). But by spacing the final points number at most \(2P_0(3/4)^{C_4\log L}/B=o(M/L^{192})\), with the coefficient chosen sufficiently large. This proves the claim.

No restrictions on a shared exterior target in (1) were used. The actual graph application must ensure that each test is either a cycle or a private passage between different actual exterior sites.
