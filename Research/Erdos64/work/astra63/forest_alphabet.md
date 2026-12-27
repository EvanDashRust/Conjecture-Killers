# Removing chord conditions and prescribing allowed orders

The [peeled partition test](full_partition.md#peeling-the-endpoints-of-all-paths-simultaneously) on a cubic graph has a second version. Keep the spanning linear forest D on component orders
\[
                 1,2,5,6,13,14,29,30,\ldots .
\]
Require only that its edge complement F be a spanning forest **with every component even**. The parity of these D again counts all edge-disjoint collections of dyadic cycles including the empty collection. There is no chord test in this version. It is a statement about total parity. The same D need not pass both tests.

To see this, first allow open trails in the full-edge partitions. They use distinct edges and have two distinct ends, but a vertex may recur. Nonsimple ones cancel by the closing-edge argument in [the forest proof](forest_turns.md#removal-of-nonsimple-trails). Even when one end is revisited internally, that end gets degree at least four after closing. The transition count is even, and no ends of other trails are changed.

In a cubic graph the peeled sequence of internal vertices of any such trail still has no repetition. Each site occurs exactly once internally and once as an end in the whole decomposition. Each component of D is therefore a genuine simple path, including singletons. Any permitted orientation in [the peeled calculation](full_partition.md#peeling-the-endpoints-of-all-paths-simultaneously) now works, including a singly directed chord into one's own path. The new tips are distinct because a vertex cannot send twice. Every unicyclic component of F has two choices, cancelling. A tree of order v has \(v-1\) choices for its unique bidirectional edge. Thus it contributes exactly when v is even.

## Simultaneous numerical restrictions

Here is a more general form, which also works in the subcubic case with a defect. Let G have maximum degree three. For a spanning linear forest D (each component a path or a singleton), let \(n_i\) count sites in its ith component. Keep D exactly when \(F=G-E(D)\) is a forest and each of its components has an even number of sites that were odd in G. Work over a commutative ring of characteristic two. For arbitrary coefficients \(x_i\), with \(x_0=1\), define
\[
       a_{2i+1}=x_i,\qquad
       a_{2i}=x_i+\sum_{2^j\le i,\ j\ge0} x_{i-2^j}\quad(i\ge1).
\]
Then
\[
          \sum_D \prod_i a_{n_i}
            =\#\{\text{dyadic cycle packings in G}\}\pmod2 .     \tag{1}
\]
This equality is polynomial, also for independent indeterminates. In particular every nonconstant coefficient vanishes, whether or not G avoids dyadics.

Indeed let \(L(z)=\sum_{r\ge1}a_r z^r,\ T(z)=\sum_{j\ge0}z^{2^j}\). Then
\[
                 1+L=(1+T)\sum_{i\ge0}x_i z^{2i},\qquad
                 zL'/(1+L)=T .
\]
The forest condition on F equals modulo two the number of subsets of F whose union with D is even, by the boundary test. Fix that union, a disjoint collection of simple cycles at subcubic degree. On each cycle mark the edges outside D. At least one mark is required. Between successive marks, a gap of r edges measured from one mark to the next contains a D path of **order r**, also for consecutive marks. The weighted cyclic count at length b is the coefficient of \(z^b\) in \(zL'/(1+L)\), by distinguishing the block containing one fixed reference edge. All isolates off the union have weight one. Thus the surviving unions are just dyadic packings. This proves (1) directly.

The peeled orders above correspond to \(L=(1+z)T^4/z^3\). Indeed \(T^4=T+z+z^2\), and \(1+T+zT=(1+T)^3\) gives the required logarithmic derivative. More usefully, put
\[
              \sum_{i\ge0}x_i z^{2i}=\frac{1+t z^2}{1+T(z^2)}.
\]
Then \(1+L=(1+t z^2)/(1+T(z))\) and the nonzero weights by **component order** are

| order | weight |
|---|---|
| 1 | 1 |
| 2 | \(t\) |
| 3 | \(1+t\) |
| \(2^j+1,\ j\ge2\) | \(t\) |
| \(2^j-1,\ j\ge3\) | 1 |

For example at \(t=1\), a subcubic graph without dyadics admits an odd number of such decompositions where every D component other than a singleton or a dimer has **edge length** \(4,6,8,14,16,30,32,\ldots\). If G is cubic or has just one bivalent and is otherwise cubic, each nonsingleton tree of F contains a leaf internal to one of these long components. Indeed it needs two leaves, with at most one at the defect. An isolated F vertex is impossible at cubic degree. At a bivalent this last assertion requires care, since the bivalent itself may be an isolated tree of F. In that case it is internal to a long component of D, and the conclusion for nonsingleton trees is unchanged.

At \(t=0\) the nontrivial components have edge lengths \(2,6,14,\ldots\). More generally let b count the triples of D, and a its dimers and components of orders \(2^j+1\), \(j\ge2\). On the union of the two lists every system contributes \(t^a(1+t)^b\). Thus for each positive integer k the sum of \(\binom b{k-a}\) over these systems is even, with out-of-range terms zero. No choice of the series alone has been shown to make the constant on the right of (1) vanish at a minimum.

## Testing the exact terminal length with the same list

Keep two distinct terminals s,t of degree at most two in a dyadic-free subcubic graph B. Change the component parity for F by toggling membership of s,t in the set of odd sites. Call the left side of (1) with this change and the displayed t-parameter list \(Z(B;s,t)\), using the same symbol t for the terminal only within the pair notation. Write u for the polynomial parameter below. Every contributing union now has one simple terminal path and cycles. The terminal sites have degree one there. Every cubic site is still forbidden to be isolated in F. Thus D is linear and the same marking proof works, with the open path allowing no mark as one option. Its weight at length l is
\[
          P_l=[z^{l+1}]\,\frac{1+T(z)}{1+u z^2} .
\]
Indeed its \(l+1\) vertices are partitioned in order by the marks. The closed dyadic cycles are absent by hypothesis.

Assume s,t are nonadjacent. Append a fresh leaf r at s to make \(B^+\), or delete s to make \(B^-\). Then
\[
 Z(B^+;r,t)+u\sum_{w\in N_B(s)} Z(B^-;w,t)
   = \#\{\text{simple }s,t\text{ paths of length }2^j-2\}\pmod2 .   \tag{2}
\]
Every new terminal in (2) has degree at most two. The extension and first-edge deletion give exactly \(P_{l+1}+uP_{l-1}\), which is the coefficient of \(z^{l+2}\) in \(1+T\). All other terms cancel. This test applies after **any** erasure, recomputing odd sites and neighbors. It does not supply an erasure with odd right side.

The [independent control](check_forest_alphabet.py) enumerates the actual forests, counts cycle packings and terminal paths separately and computes binary polynomials by coefficient arithmetic. Run \`python -B check_forest_alphabet.py\` with assertions. See [receipt](check_forest_alphabet.txt).
