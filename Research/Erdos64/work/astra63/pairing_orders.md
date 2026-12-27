# Binary orders with changing boundary pairings

This gives a finite sufficient condition for a **single** simple cycle of power length. The power test is [the binary order calculation](binary_prices.md). The connectivity input is a linear version of [changing the inside pairing](finite_descent.md#a-criterion-allowing-different-pairings) and [Vivian's connected carrier](https://github.com/EvanDashRust/Conjecture-Killers/blob/440f78b75a08d47bfc6b04ab954af4ec376087c6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-244.md).

A piece need not have a single price feasible against every exterior pairing. We work with binary **vectors** of the pairings that an internal choice can connect. Cancellation of a lower coefficient between *different* local pairings is allowed. The example below gives one missing index for every fixed local pairing and no common price at all, yet the required index for a single physical cycle survives the gluing.

## Physical data and the connection space

Take a connected loopless Eulerian multigraph K with at least one edge. Realize its vertices by vertex-disjoint pieces of a simple graph G. Realize its edges by distinct simple paths of positive length, internally disjoint from the pieces and from one another, with endpoints in the prescribed pieces. Incidences at a piece are labelled separately. Let c be the sum of these connector lengths. All other edges of G can be ignored.

For each piece v use **all** the incidences of K there. For a perfect matching P of its labels let \(L_v(P)\) be the attainable sums of internal edge lengths in families of vertex-disjoint simple paths with exactly these pairs. Two labels at the same site may be paired by the singleton there, of price zero. No other path may use that site in this system. One can take any certified sublists of these prices. There must be at least one price at each piece.

For an even label set write \(b_P\) for the binary row indexed by perfect matchings Q of that set, given by
\[
                  b_P(Q)=[P\cup Q\text{ is connected}].
\]
Coincident pairs count with multiplicity, so the unique two-label row is one. Let B be the span of these rows. This uses the usual matching connectivity matrix, with no need for a general formula for its rank.

There is a multilinear functional \(\Lambda\) on the local row spaces, with value on a tuple of rows equal to one just when their transition pairings turn the edges of K into **one** circuit. To see that it is well-defined, first extend by linearity on formal matchings at every site. Fix all matching choices except at v. If an exterior closed component has formed, no choice at v can give one circuit, so this functional is zero. Otherwise the exterior arcs pair all its labels by a Q and the functional is evaluation at Q. Either way it kills every linear dependence among the rows at v. Apply this separately at each v.

## Local coefficients and the forcing theorem

In the polynomial space \(B_v[z]\) take the binary span
\[
          \mathcal P_v=\operatorname{span}\{z^a b_P:a\in L_v(P)\}.
\]
For \(h\ge0\) let \(V_v(h)\) consist of the possible coefficients at \(y^h\) in \(F(1+y)\) for \(F\in\mathcal P_v\) with all lower coefficients zero. This includes zero. These spaces can be found by binary elimination, sorting the coefficient blocks by increasing h. As in the scalar argument, retaining monomials whose exponents contain a fixed bit submask j of h gives \(V_v(h)\subseteq V_v(h-j)\). The number of available dimensions satisfies
\[
            \sum_h \dim V_v(h)
             =\sum_a \dim\operatorname{span}
                        \{b_P:a\in L_v(P)\}.
\]
Indeed either side is the dimension of the polynomial space, by taking successive quotients of the filtration on the left and separate monomial coefficients on the right.

**Theorem.** Choose indices \(h_v\) and vectors \(x_v\in V_v(h_v)\) with \(\Lambda((x_v))=1\). Put \(h=\sum h_v\). Then h is an attainable binary order for lengths of simple cycles in G that use every connector. In particular if \([L,U]\), \(L\ge3\), encloses the connected totals in question and \(h=m_D\) from [the power test](binary_prices.md#the-test), a physical simple cycle of length D or \(2D\) exists. If \(h=p-1\) for any power p then the connected totals attain **every** residue modulo p.

Take local polynomials \(F_v\) witnessing the chosen vectors. Extend the functional to coefficients in the polynomial ring and form
\[
                      z^c\Lambda((F_v(z))).
\]
On expansion each nonzero monomial has at least one realizing tuple of actual path systems with connected transitions. The physical paths within a piece are disjoint, and distinct connectors have disjoint interiors. Thus the resulting tour is one simple cycle, visiting physical sites at most once even if a piece is visited repeatedly. At a zero turn the meeting site is used once. Simplicity of G and distinctness of the connectors exclude a degenerate two-edge walk. At \(z=1+y\) all coefficients below h vanish and that at h is exactly \(\Lambda((x_v))=1\). This proves the result. One may tighten \([L,U]\) by retaining just the prices occurring in the chosen polynomial representatives.

The same argument works if an order is certified with just one fixed pairing per piece, but the spaces here can be larger. A formal leading row does not say that the indicated pairing itself has a path family at every price. The guarantee comes from expansion of the entire connected expression.

## Concrete rules at four incidences

There are three perfect matchings. Their rows are the three nonzero vectors of a plane, with sum zero. At any h with \(V_v(h)\ne0\), either one transition is forced at the leading coefficient or all three are possible. For a connected carrier with degrees two and four, split the degree-four vertices with a forced transition according to those pairs. Provided no chosen space is zero, the required vectors exist **if and only if** the graph after splitting is connected. An Euler tour of the split graph supplies the choices at all flexible vertices. Conversely a disconnected split could never produce a single tour. The test is on the leading rows. The actual path family recovered at the end can use different transitions.

For an explicit class of examples take a tetrahedron with vertices \(0,1,2,3\) in cyclic order. On each rim edge insert a separate port \(s_i\) between i and \(i+1\bmod 4\). List the lengths of the eight consecutive pieces of the rim starting at 0 and then the lengths of the diagonals \(02,13\). Every length is realized by a path with a private interior. In the following price tables number the matchings \(1,2,3\) according as \(s_0\) is paired to \(s_1,s_2,s_3\).

### A full plane where every individual list misses

The lengths
\[
                        1,1,1,3,1,1,2,2,1,1
\]
give the three price lists
\[
                     \{5,6,8\},\quad\{7,9\},\quad\{6,7,8\}.
\]
Their individual index sets are \(\{0,1,2\},\{0,2\},\{0,1,2\}\). The prices working against every exterior matching are \(\{6,7,8\}\), also missing index three. Nevertheless \(V(3)\) is the full plane. At price seven, rows two and three sum to row one. At six and eight, rows one and three sum to row two. We can therefore form
\[
             b_1 z^5(1+z)^3,\qquad b_2 z^6(1+z)^3 .
\]
This gain also follows by using common prices and a prescribed pairing together, choosing the mode separately at each price.

### No common prices, with a new leading row

The lengths
\[
                        1,1,1,1,1,2,2,2,2,4
\]
give a piece R with
\[
                     L(1)=\{6,7,8\},\quad
                     L(2)=\{11,12\},\quad
                     L(3)=\{5,9,10\}.
\]
These price lists are pairwise disjoint. A price working against every exterior matching would need to occur on at least two lists, so there is none. The ordinary index sets are
\[
                     \{0,1,2\},\quad\{0,1\},\quad\{0,1,4\}.
\]
Yet \(b_3\in V(3)\). Indeed take
\[
           b_1(z^7+z^8)+b_2(z^{11}+z^{12})+b_3(z^9+z^{10}).
\]
The coefficient at zero in its expansion at one vanishes. Those at one and two are each \(b_1+b_2+b_3=0\), and that at three is \(b_1+b_2=b_3\). Also \(b_3\in V(4)\) simply from \(b_3(z^5+z^9)\).

## An infinite family where the missing index is required on the full window

Take a connected loopless 4-regular multigraph on t vertices, with \(t\ge2\) a power of two. It has \(2t\) edges. Fix any Euler circuit. At every vertex put R, assigning its ports so that matching three is the local transition of the fixed circuit. Use private connector paths of length four except for one of length three. This realizes a simple graph even with parallel logical edges.

Take the index-three polynomial at one site and the index-four polynomial at all others. Their leading transitions form the fixed circuit. Thus the physical circuit lengths using all connectors attain order \(4t-1\). All possible totals using the complete price lists lie in
\[
                         [13t-1,20t-1].
\]
Since the modulus \(4t\) is a power, all residues occur. The only multiple of \(4t\) in this interval is \(16t\). Equivalently for \(D=16t\) the offset is \(D-L=3t+1\) and the width is \(7t\), giving \(m_D=4t-1\). Thus there is **one simple physical cycle of length \(16t\) using every connector**.

No sum of ordinary indices from fixed local matching lists can equal \(4t-1\), since the maximum is four per site and three is unavailable. There are no common prices. This is a separation for the specified index criterion on the full window. It is not a claim that every other way of finding the same power fails. In particular once a successful system of routes is known, its costs can be tested directly.

## Replay and scope

[The verifier](check_pairing_orders.py) enumerates the physical local paths and checks their disjointness, computes all leading rows by binary elimination and tests the displayed polynomial representatives. On small connected carriers it expands the formal expression by actual matching choices, counts the surviving prices modulo two and constructs a physical simple cycle of the predicted length. See the [receipt](check_pairing_orders.txt).

~~~sh
python -B check_pairing_orders.py
~~~

The examples may contain bivalent internal sites. The theorem needs an actual supply of modules with the stated disjoint transit families. A general way to find a suitable connected carrier and enough leading rows at a least graph remains missing.
