# What the growing-modulus test still needs

31 December 2026 UTC. This is an **arithmetic control only** for [weighted power closure](weighted_power_closure.md), inspired by the [hub difference condition](hub_difference_basis.md). It does not assign a physical graph to a menu. Its purpose is to test whether the fixed-residue conclusion, positive density, weak excess, small gaps, and many positions at one actual label by themselves suffice for the remaining stable-modulus argument.

Take \(R=2^k\) with k large and \(H=3R\). Use all positions \(i\bmod H\) of a single link type, repeated arbitrarily often with the same receiving label. Prescribed horizontal prices in the circle test between two stations i,j are positive integers l satisfying
\[
                       l\equiv \pm i\pm j\pmod R.
\]
Indeed full link prices are multiples of \(H/2\), and in the true test one must account also for their anchor potentials. At a fixed orientation with first-anchor potential \(\phi\) the corrected approach residues are \(\pm i+\phi\) modulo H. Take all copies with common \(\phi=0\). In particular the test contains actual intervening rail distances \(|i-j|\) at distinct positions. This is a relaxation, imposing **all** compatible prices modulo R even when they need not be realizable.

The set
\[
      S=\{7,10,11,12,13,14,15\}\subset\mathbb Z/16
\]
has every difference and misses its own negative. In \(\mathbb Z/R\) take B to consist of all integer residues at circular distance at most \(3R/128\) from some \(sR/16\), \(s\in S\). Again \(B\cap(-B)=\emptyset\), since a separation of \(R/16\) exceeds twice the radius. For **every** position i the set
\[
                   C_i=\{a:a+i\in B,\ a-i\in B\}
\]
contains at least \(R/64\) consecutive residues. Indeed approximate \(2i\) by a difference of centers to within \(R/32\). Intersect the two translated intervals of radius \(3R/128\). Also a full consecutive run in B has length less than \(R/16\).

Let Q be a much larger power of two, for instance \(R^{10000}\), and \(L=\lfloor Q/\log_2 Q\rfloor\). Give station i the numerical menu
\[
             A_i=\{Q\}\ \cup\
               \{a:R\le a\le Q-2L,\ a\bmod R\in C_i\}.
\]
For any two records, including at the same position in different copies, all sums of their chosen prices and a compatible \(1\le l\le L\) avoid dyadics. Without Q the sum is nonzero modulo R, being a sum of two B residues. It exceeds R. With exactly one Q it lies strictly between Q and \(2Q\). With two copies of Q it lies strictly between \(2Q\) and \(4Q\).

Each menu has a dyadic offer, a minimum between R and \(2R\), consecutive choices reaching a fixed fraction of H at prices below \(3R\), and linearly many positions of every fixed step-two run in either parity relative to maximum Q. It has nonpositive interval excess and maximum gap \(O(L+R)=o(Q)\). The exponent 10000 can be increased arbitrarily. Thus even these combined **numerical** properties allow a growing stable period. The physical comparisons of unit leads, changes within genuine full bodies, recursive opening and compatibility at other contacts are not asserted for the example.

[Checks](check_growing_h_control.py) and [receipt](check_growing_h_control.txt) enumerate the base difference set and finite thickened residue systems. These are controls on an obstruction to an inference, not counterexamples to the graph conjecture.
