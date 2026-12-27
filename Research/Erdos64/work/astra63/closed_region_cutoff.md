# An effective bound on a nearly closed region with its original stars

This uses the [stable modulus theorem](stable_expander.md), its [elementary skeleton](trunc_skeleton.md), [routing proof](prescribed_anchors.md) and [explicit stable budget](explicit_core_cutoff.md). Only the **stable** part of that budget is used. We count a site with *any* lost incidence, even if its remaining degree is still very large. This is needed when taking a finite induced graph back to its original ambient graph.

## Finite lemma

Fix integers \(s\ge128,\ \Delta\ge3\). Put
\[
       \theta=s^{-3},\quad f(t)=\frac{t}{s\log_2(2t)},
       \quad g(t)=\theta t+f(t),\quad
       T=\max(2^{70},s^4,\Delta),\quad K=2^T.
\]
Let J be a nonempty finite simple dyadic-free graph of maximum degree at most \(\Delta\) with a set B of at most \(\theta |J|\) damaged sites. Sites off B have degree at least three. For \(W\subseteq V(J)\) write
\[
      D(W)=(B\cap W)\ \cup\
             \{v\in W:N_J(v)\not\subseteq W\},\quad c(W)=|D(W)|.
\]
Assume either of these conditions.

* **Three neighbors.** Every nonempty set disjoint from B with at least three other sites in J has at least three outside neighbors in J.
* **Small comparisons.** No one-defect witness of order at most \(s^2+1\) embeds in \(J-B\) after at most one deletion from the witness.

Then J has a nonempty induced region on a set W of order at most K with
\[
                       c(W)\le g(|W|)\le 2|W|/s .                    \tag{1}
\]
In the first case \(J[W]\) satisfies the three-neighbor condition off \(D(W)\). Every star away from \(D(W)\) is a full J star. Thus if the undamaged stars of J were full in a larger graph, those same interior stars are full in that graph. No edge or vertex has been added to obtain W.

## Expansion and the affected pieces

Minimize by inclusion among the nonempty sets satisfying the first inequality of (1), starting with \(V(J)\). Write \(n=|W|\). Suppose \(n>K\), and put \(L=\lceil\log_2(2n)\rceil\), \(R=100s(L+2)\). Thus \(L\ge T\), \(\Delta\le L\), \(s\le L^{1/4}\), \(R\ge2^{71}\), \(\log_2 R\le2\log_2 L\), and \(n\ge2^{L-2}\ge R^{1000}\).

For \(U\subset W\) of size \(1\le u\le n/2\) and its y distinct outside neighbors Y in \(J[W]\), suppose \(y\le u/2\). In the split into \(U\cup Y\) and \(W-U\), away from Y every undamaged site retains its entire star. Thus
\[
 c(U\cup Y)+c(W-U)\le c(W)+2y.
\]
Both sets are proper and nonempty. As in the [ordinary expansion calculation](truncated_transfer.md#put-the-lost-incidences-in-the-induced-host),
\[
 2y> g(u+y)+g(n-u)-g(n)
           \ge \frac{u\log_2(4/3)}{sL^2}.
\]
For the last inequality keep u units with denominator \(\log_2(2(u+y))\), use \(u+y\le3n/4\), and use denominator \(\log_2(2n)\) on the remaining \(n-u\) units. The linear term contributes \(\theta y\). Consequently expansion is at least \(1/R^2\).

Use the stable graph E with deleted set Q of order at most \(R^{325}\), simple 3-connected skeleton and a anchors, \(a>R^{490}\). Its modulus has an odd factor. Otherwise a single slot traversal and a complementary prescribed path would give a dyadic by [the physical interval argument](outside_residues.md#fixed-returns-and-the-cycle-spectrum). Hence no unit edge or any other power-length path joins two distinct anchors in E. In particular each skeleton link has a nonempty private interior.

Partition the nonanchor vertices of E into pieces as in [the skeleton construction](trunc_skeleton.md#two-rounds-of-maximal-small-sets). A link interior includes all attachments at its internal vertices. Components attached at one anchor are separate pieces. Each piece has order at most \(20R^2\), with at most two exterior neighbors in E. Set aside Q and every piece seeing Q. Their total order e satisfies
\[
          e\le(1+20R^2\Delta)R^{325}<R^{330}.
\]
This is the only upper-degree use.

## The charge with no cost-free link

For a remaining piece P of order p put \(d=|D(W)\cap P|\). Its exterior neighbors in \(J[W]\) are at most two anchors. Adjoin them, making a proper subset, to obtain
\[
                         d+2>g(p).                              \tag{2}
\]
Every site of P outside \(D(W)\) keeps its full star and at most two new sites are charged. The function g is nondecreasing on the positive integers.

For \(p\le s^2\), d is at least one. If d vanished, all P stars would be full in J. This violates the first hypothesis when using three neighbors. Under the alternative hypothesis there would be a power-length path between the two anchors, as follows. A single site seeing both already suffices. If no site does, merge just the P contact edges at a fresh center. With at most one edge out of P use P alone. Otherwise the center has degree at least two, every P site is full and the test applies by deleting the center for the embedding. Any dyadic must use that center and opens between different actual anchors, since equal ends give a physical dyadic in J. This is impossible in E. The test uses at most \(s^2+1\) vertices.

Write \(h=\log_2(40R^2)\). For all remaining pieces
\[
                   d-\theta p \ge \tfrac12+p/(s^2 h).
\]
For \(p\le s^2\), use \(1-1/s\) as a lower bound. For \(p>s^2\) use (2) and \(f(p)\ge s/\log_2(2s^2)>6\), with the latter ratio increasing for \(s\ge128\). Half of \(f(p)\) more than pays \(2+1/2\). The other half covers the order term by the bound on p.

Let j be the number of remaining pieces. Since every link costs a distinct piece and the skeleton has minimum degree at least three, \(j\ge3a/2-e\ge a\). Summation yields
\[
             j/2+(n-a-e)/(s^2 h)\le f(n)+\theta(a+e).
\]
Here \(e<a/2\). Thus \(n/(s^2 h)\le f(n)\), since
\((a+e)(\theta+1/(s^2 h))<a/2\). But \(f(n)\le2n/(sL)\) and \(2sh<L\), using \(h\le5\log_2 L\) and \(s\le L^{1/4}\). This contradiction proves (1).

## From arbitrary degrees to one such bounded region

Use the [finite certificate](boundary_certificate.md) at \(\rho=s^{-3}\), with a supplied sparsity parameter A. Call its outputs C and k. In a dyadic-free X of order n satisfying that sparsity, take a set Z containing the low sites. Require the one-defect exclusion through k off Z. Either
\[
                       n\le2C |Z|
\]
or there is a nonempty set U with its closed neighborhood outside Z, every vertex in that neighborhood of degree at most \(\Delta=\max(3,4AC)\), and
\[
                         |\partial_X U|\le\theta |U|.
\]
Indeed add all vertices above \(\Delta\) to Z, at cost at most \(2An/\Delta\le n/(2C)\). If the expansion test held off this enlarged boundary, the certificate would give the first inequality. A violating set gives the second conclusion.

Take \(J=X[U\cup\partial_X U]\) with \(B=\partial_X U\). All its sites count toward the maximum-degree test, and each U site keeps its actual X star. In the three-neighbor setting off Z the same condition holds off B in J. Otherwise a comparison through \(s^2+1\) off Z suffices. In either case the finite lemma applies. This **first fixes s**, then obtains C, and **only then** chooses the degree bound in K. There is no dependence of the required input ratio \(\theta\) on that degree bound.

In particular with the comparison through \(\max(k,s^2+1)\), a maximal family of vertex-disjoint regions satisfying (1), counted with all the sites whose original X stars are incomplete marked as damaged, has union P with
\[
              n\le 2C\big(|P|+\#\{v:d_X(v)<3\}\big).
\]
Use P and all original low sites as Z. This is an actual physical packing with at most \(2/s\) of the vertices of each region allowed to lack any original incidence, regardless of the size of that incidence loss. It does not bound the number of edges at a damaged site.
