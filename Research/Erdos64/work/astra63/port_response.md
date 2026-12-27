# A degree bound and exact transfer at two, three and four ports

The [two-color sum](support_quota.md) has a small interface at any fixed number of ports. This holds at the actual finite order, independently of the internal path spectra. A reason that some two-color proofs cannot close by treating a full donor as a black box is that **every full two-pole has identically zero response**, even if its actual graph has dyadic cycles.

## Arbitrary boundary conditions

Let G be a connected loopless graph on n sites with m ordinary unit edges. Allow parallel edges in these algebraic tests. Write \(r=m-n+1\). For any two sets of sites A,B, not necessarily disjoint, put
\[
  Z_G(A,B)=
       \sum_{\substack{\partial U=A,\ \partial V=B\\ U\cap V=\varnothing}}
                            t^{|U|}(1+t)^{|V|}\in\mathbb F_2[t],
  \qquad u=t(1+t).
\]
Here \(\partial U\) records the odd vertices. These sets can be prescribed at any sites. The value is zero when either set is odd in size. The union of selected edges need not be an even set. We have
\[
                    Z_G(A,B)=u^r Q_G(A,B),\qquad
                    \deg Q_G(A,B)\le n-1-2r.                       \tag{1}
\]
A negative bound forces the zero polynomial.

Indeed when an edge set U of size j is fixed, the possible choices of V form an affine translate of the even sets of G with U deleted, or are empty. Their sum of \((1+t)^{|V|}\) has a zero of order at least \(r-j\) at t zero. Each coefficient below that degree counts the choices using a specified list of fewer than \(r-j\) edges, summed over such lists. The positive dimension of the residual cycle space leaves an even number in each count. Thus the factor \(t^j\) gives vanishing to order r. Interchanging colors gives the other root.

For degree at infinity fix the union S. Choices of V in S are again affine or absent, since \(\partial S=A\triangle B\) is required. The sum on S is
\[
               t^{|S|}\sum_{V}(1+1/t)^{|V|}.
\]
The same affine argument bounds the degree by \(|S|-r(S)=n-c(S)\le n-1\), counting isolates. This proves (1). For positive integer edge weights the same proof gives the endpoints \(R(G)\) and degree at most the maximum of \(w(S)-R(S)\) over the indicated boundary, with R as in the weighted note. In particular the root costs in this assertion are actual costs.

If the total deficit below three is b and the total excess above three is \(\sigma\), the bound in (1) reads
\[
                         b-3-\sigma .                            \tag{2}
\]
For a k-port with k bivalents and all other degrees at least three use \(b=k\). Attach one outside edge at each port. The relevant states for gluing into a closed two-color sum have disjoint A,B contained in the ports. Indeed each outside edge is either unused or bears one color. All its charges are counted outside the local response.

## A matching interpretation

For each matching M put \(F=G-M\). Require F to be a forest, and every component of F to contain evenly many sites of \(\partial E(G)\triangle A\triangle B\). Require also \(A\cap B\subseteq V(M)\). Then the response is exactly the sum, over matchings satisfying these rules, of
\[
          u^{|M|}\,t^{|A-(B\cup V(M))|}
                        (1+t)^{|B-(A\cup V(M))|}.                \tag{3}
\]
In particular \(r\le |M|\le n/2\) is a genuine combinatorial condition for nonzero response, not just a degree bound.

To prove this use commuting variables with \(X_i^2=Y_i^2=1\). The response is the coefficient of \(X^AY^B\) in
\[
                  \prod_{ij\in E(G)}(1+tX_iX_j+(1+t)Y_iY_j).
\]
Put \(W_i=tX_i+(1+t)Y_i,\ L_i=X_i+Y_i\), so \(W_i^2=1\), \(L_i^2=0\), \(W_iL_i=1+X_iY_i\). Each factor is \(1+W_iW_j+uL_iL_j\). Choosing the last term forces a matching M. For the remaining edges the sum \(\sum_{R\subseteq F} W^{\partial R}\) is zero if F has a cycle, by toggling it. For a forest each achievable boundary occurs just once. At unmatched vertices the required local term uses W precisely when one of A,B is requested, and simultaneous membership is impossible there. At matched sites the required term uses W precisely when zero or two are requested. Thus
\(\partial R=V(M)\triangle A\triangle B\), whose component condition is the displayed one since \(\partial F\) is even on each F component. The scalar is exactly (3).

## Consequences for actual ports

Here \(Q\) denotes a normalized response from (1). Use disjoint even A,B contained in the ports. The following algebraic devices include adding an artificial edge or two-edge path for the identity alone. No cycle in these devices is presumed to lift.

* **At most two ports.** Every response is zero, including for arbitrary prescriptions away from the ports. In particular at two ports adding any other network and then computing a closed two-color sum cannot reveal the two-pole, since the sum over every compatible boundary state gives zero.
* **Three ports.** All responses are the same constant h. They vanish if there is any excess. Otherwise h is the parity of the number of Hamiltonian cycles in the port graph. To see the equality, add an edge between two ports i,j. The new graph has just one bivalent, hence zero response. Dividing by the old \(u^r\) gives
\[
             Q(\varnothing,\varnothing)
             +tQ(ij,\varnothing)+(1+t)Q(\varnothing,ij)=0 .
\]
The two single-color values are constants equal by color exchange. This proves the assertion for all choices of i,j. In the subcubic case \(2r=n-1\) with n odd. For the empty boundary, only connected spanning even supports can contribute at degree \(n-1\). Each of them is a Hamiltonian cycle and contributes \(p_n(t)\) with leading coefficient one. The normalizing factor also has that degree and leading coefficient one, proving the parity description.
* **Four ports.** All responses vanish at \(\sigma\ge2\). At \(\sigma=0,1\) put \(h=Q(\varnothing,\varnothing)\), a constant since the degree is at most one and the value is invariant under \(t\leftrightarrow1+t\). For each port pair let \(h_{ij}\) be the parity of Hamiltonian paths with ends i,j in the subcubic case and zero in the case of excess one. With \(y=1+t\), the normalized responses are
\[
\begin{aligned}
 Q(ij,\varnothing)&=h+y h_{ij},&
 Q(\varnothing,ij)&=h+t h_{ij},\\
 Q(ijkl,\varnothing)&=h+y(h_{ij}+h_{kl}),&
 Q(ij,kl)&=h+y h_{ij}+t h_{kl}.
\end{aligned}                                                     \tag{4}
\]
Here i,j,k,l are all distinct in the second line. Other states follow by exchanging colors and permuting the ports. In particular \(h_{ij}+h_{kl}\) is the same for all three pairings.

For (4), the slope of \(Q(ij,\varnothing)\) counts connected spanning supports with that boundary in the case of zero excess, since \(2r=n-2\). Every such support is a Hamiltonian path. The port ends have degree one there because their original degree is two, and all other sites have degree two. Its unique coloring with the second boundary empty uses only the first color. With one excess the slope is zero by (2). Add one edge ij in a separate comparison to obtain the same vanishing equation as at three ports, since two bivalents remain. It gives the first line.

For the second line add paths of lengths \(a,b\in\{1,2\}\) between i,j and k,l respectively. The at most two new bivalents give zero in all four trials. A whole added path must be unused or receive one common color by parity at its new interior site. Write \(v_a=(t^a,y^a)\), so \(v_a(1,1)^\top=1\). The matrix with rows \(v_1,v_2\) has determinant u and is invertible over the rational function field. In each vanishing sum the joint matrix of responses on both pairs is tested against \(v_a,v_b\). Hence its entry for colors c,d must equal h plus the individual response of the first pair in color c and the individual response of the second pair in color d. Indeed this assignment satisfies all four equations and is unique. This gives (4).

### Relation to the physical length question

These are exact transfer states for the particular complementary-color probes. They do not identify all prices of a through path, and nonzero Hamiltonian parity is not by itself a dyadic. The vanishing at two ports holds on ordinary physical donors with all their internal degrees, irrespective of order or the behavior of the surrounding graph. A successful use of these probes on a smaller chosen graph must avoid leaving one of those entire zero-response donors in place. For a different identity retaining the individual dyadic target \(2^j-2\) itself see [complementary forests](forest_turns.md).

Run `python -B check_port_response.py` for the [receipt](check_port_response.txt). The [checker](check_port_response.py) enumerates the two active edge sets and compares against the matching and forest formula and the three- and four-port predictions.
