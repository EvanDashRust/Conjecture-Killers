# One physical cycle from a connected even support on pentagons

1 January 2027 UTC. A finite result about **paired** sockets. The ability to complete a connected even support is special to the stated physical pieces. In particular, in an arbitrary graph a connected even subgraph of power length need not give a simple cycle of that length.

## 1. Exact routing

Take p vertex-disjoint pentagons. Pair some of their sockets (the individual corner vertices), using no socket twice. For a pair e let the allowed choices be simple paths of every length in \([a_e,b_e]\), positive integers, internal sites off all pentagons and private across the pairs. Use no edge of any pentagon in a connector. Different options for one pair can overlap. Let J be the resulting multigraph on the pentagons. Loops consume two different sockets. A loop has degree two.

For any nonempty **connected even edge set** X of J, meaning connected on the sites it uses, let j be its edge count and r its number of vertices of X-degree four. Thus \(j-2r\) sites have X-degree two. If \(\sum_{X}(b_e-a_e)\ge2\), every integer in
\[
 \boxed{\quad
   \left[\sum_X a_e+2j-r,\quad\sum_X b_e+3j-4r\right]
   \quad}                                                        \tag{1}
\]
is attained by a simple physical cycle using exactly the stated connectors. Independently of the width hypothesis, one can achieve a simple cycle with each individual turn of length one or two inside its pentagon. In particular if each connector e offers both lengths \(w_e-1,w_e-2\), there is a simple cycle of length \(\sum_X w_e\).

Start with a single Euler tour of X. At an X-degree-four vertex, number the used sockets \(1,2,3,4\) around the pentagon with the unused socket between 4 and 1. Two possible pairings are physically disjoint at the two visits:
\[
    (12)(34)\quad\text{with two single edges},\qquad
    (23)(41)\quad\text{with one edge and a two-edge arc}.
\]
Holding the other transitions fixed, deletion of the two turns of the current tour there gives two strings and hence a matching of the four loose ends. Exactly one of the three possible pairings fails to reconnect the two strings into one tour. Thus at least one of the two displayed pairings works. Commit it and continue, leaving earlier pairings unchanged. This also works when a string is a single loop edge in the multigraph. At completion every doubly visited pentagon uses disjoint physical arcs and contributes two or three edges overall. A singly visited pentagon can use either arc. For the individual prices \(w_e\), use only shorter arcs at such single visits, orient the tour and subtract the length of the turn at departure from the prescribed \(w_e\) on each edge.

For (1), the connectors themselves give an interval of width at least two. Either arc at each singly visited pentagon extends it without a gap, since the differences are one or three. The low endpoint is at most \(\sum a_e+2(j-2r)+3r\) and the high at least \(\sum b_e+3(j-2r)+2r\). All turns preserve the fixed tour. No actual corner, internal site or seam is repeated. The argument only uses a nonempty connected support. It cannot in general unite different connected components.

## 2. A finite three-price budget

Use just the following choices:
\[
       [a_e,b_e]=[1,1],\ [3,4],\ [5,7]
       \qquad\text{with respective charges } z_e=2,1,0 .
\]
Write \(Z=\sum z_e\). Let \(b_i\) count unpaired sockets on pentagon i, \(b=\sum b_i\), \(o=\#\{i:b_i\text{ odd}\}\) and c be the component count including isolates in J. In a dyadic-free assembly,
\[
                      2b+3o+6Z\ \ge\ 3p+10c .                    \tag{2}
\]
Equality requires a forest of capacity zero and \(Z=0\). For a complete pairing, if there are s short links and d direct links, this gives
\[
                         s+2d>p/2+5c/3 .                         \tag{3}
\]
For the separate positive coefficient gain see [shared pentagons](shared_pentagons.md).

With these choices put \(\ell=|X|,\ z(X)=\sum_X z_e\). The guaranteed interval (1) becomes
\[
            [\,7\ell-2z(X)-r,\quad 10\ell-3z(X)-4r\,] .         \tag{4}
\]
Its applicability test is \(2\ell-z(X)\ge2\). For a single multigraph circuit C use j for its order (one for a loop, two for a digon) and \(D_C\) for the least power of two **at least** j. Put
\[
                   A_C=8D_C-10j+3z(C).
\]
This is positive. When (4) applies, the bottom is below \(8D_C\) and the whole interval avoids it. With smaller width \(z(C)\ge2j-1\), so the assertion follows from \(10j-3z(C)\le4j+3<8D_C\).

Use the polynomial of [upper window](../astra63/upper_window.md#1-finite-inequality-and-strict-endpoint) in characteristic two with scores \(2j-D_C>0\). For families F of edge-disjoint circuits set
\[
                         P(t)=\sum_F t^{\sum_{C\in F}(2|C|-D_C)} .
\]
The rank calculation works on multigraphs. In fact every even edge set has an odd number of partitions into simple circuits, including loops and digons. For a fixed edge in a nonempty even set U, the number of circuits in U through it is odd. To see this, sum that number over even subsets containing the edge. Every such circuit contributes \(2^{r(U-C)}\), even unless \(U=C\), since the remaining set is even. For U itself a circuit the result holds. Otherwise there are an odd number of proper subsets in this sum, by the affine coordinate count, and induction proves the assertion. Choosing the circuit at the first edge now proves the partition parity by induction.

Let \(r_J\) denote cycle rank and \(M=\sum_v\lfloor d_J(v)/2\rfloor\). For \(r_J>0\), P has constant coefficient one and vanishes at one. Let F attain its degree and for W let \(\lambda(W)\) be the rank lost by deleting its edges. Use the [correction expansion](../astra63/dyadic_slack_rank.md#2-the-deletion-identity) with principal weight two per edge. Correcting C costs \(D_C\) orders since \(1+t^{D_C}=(1+t)^{D_C}\). The residual sum has order at least **twice** its rank by expanding over the edge coordinates, each restriction spending two orders. Thus some W, possibly empty, satisfies
\[
 \begin{split}
  8\deg P &=6\ell(F)+3z(F)-A(F),\\
  8\operatorname{ord}_1 P &\ge
     10r_J+6(r_J-\lambda(W))+10(\ell(W)-\lambda(W))
                                      -3z(W)+A(W),
 \end{split}
\]
where A sums the individual positive gaps. It follows that
\[
 \begin{split}
      6M+6Z-10r_J &\ge 6(M-\ell(F))+A(F)>0.                      \tag{5}
 \end{split}
\]
For rank zero the left side is nonnegative directly. Since
\[
             M=2p-(b-o)/2,\qquad r_J=(3p-b)/2+c ,
\]
this proves (2). In the complete case rank is positive. Neither P nor its correction terms are lengths of a single cycle when their circuits lie in different components. Only (1) and the actual single-circuit tests infer physical lengths.

[Finite checks](check_pentagon_smoothing.py) and [receipt](check_pentagon_smoothing.txt) include loops, parallel edges, actual double visits, transition replacements, physical lengths and rank valuations. No finite test certifies the asymptotic spacing argument in the companion note.
