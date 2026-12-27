# A degree profile independent of the largest opposite hub

Continue with [the simultaneous star proof](capacity_stars.md), on disjoint physical incidences at the unrestricted order minimum. In a relation of exact weighted equality suppose every high middle has only cubic neighboring branches and these neighborhoods are disjoint. Let \(d_1\le\cdots\le d_h\) be the degrees of the high branches, \(h\ge1\). Order the high middle degrees **decreasingly** as \(b_1,b_2,\ldots\), padding by zero. Then for every \(0\le k<h\),
\[
  \boxed{\quad b_{h-k}\le 2^{2+s_k},\qquad
       s_k=\sum_{i=1}^k(\lceil\log_2(d_i+1)\rceil-2).\quad}       \tag{1}
\]
In particular the bound on the largest middle degree does not use \(d_h\). For example if all but one of the high branches have degree four, then at most \(h-1\) middles exceed four, at most \(h-2\) exceed eight, at most \(h-3\) exceed sixteen, and the largest is at most \(2^{h+1}\). An unbounded last high branch does not change these tests.

There is a stronger test via the actual incidence vectors below. The contribution of a high branch is changed from a quadratic to binary labels, using the [tag idea](incidence_packing.md#tags-at-arbitrary-degrees). We only require a one-defect comparison in the final physical projection.

## Trading a selected set of high branches for linear columns

Choose any k high branches to convert and one **different** high branch as free p. Use \(s\) defined by the same sum over the chosen k. At a converted branch i put distinct nonzero vectors of \(\mathbb F_2^{l_i}\) on its incidences, where \(l_i=\lceil\log_2(d_i+1)\rceil\). Choose them to span and impose that the sum of the selected vectors vanish. This linear system permits no weight one or two because the labels are nonzero and different. It leaves exactly \(d_i-l_i\) variables in place of \(d_i\) unconstrained incidence bits and one quadratic. Thus it costs \(l_i-2\) units in the dimension balance.

Use the cubic and bivalent branch rules of [the rank calculation](capacity_stars.md#two-linear-consequences-of-the-polynomial), with p free. The space of dependences of the middle parity equations must now have dimension at most s. Indeed the dimension of the underlying variable space minus the number of equations minus the degree cost of the remaining quadratics is exactly \(-s\). A dependence space of dimension exceeding s therefore gives the same nonzero selection and exact physical descent. A valid dependence assigns zero at neighbors of every unconverted high branch. At a converted high branch it can instead have any vector in the row space of its label matrix, since this space is precisely the annihilator of the local code.

Suppose \(\Gamma\) consists of r high middles, deleting these and fixing arbitrary retained triples at other high middles. On the remaining middle sites let V be the system of bit assignments with the following restrictions:

* There is even parity at the cubic branches not affected by trimming or deletion.
* Every unconverted high branch requires zero on all its neighbors.
* Each converted high branch allows the indicated local row space.

Let s and \(l_i\) be as above. With the notation of the ordinary rank count, there are \(c-r\) coordinates, u cubic constraints, and at most \(D-\sum l_i\) high-branch constraints. Here D is the sum of all high branch degrees. Since different high middles have disjoint sets of cubic neighbors, deleting or trimming them creates no branch of degree less than two. Thus
\[
                     \dim V\ge 2(r-h+1)+\sum l_i
                                      = 2(r-h+k+1)+s .        \tag{2}
\]
For each neighbor v of \(z\in\Gamma\), let \(t_v\) be the sum of its two remaining bits, a linear form on V. On **every** \((s+1)\)-dimensional subspace of V there must be a z for which no three of its \(t_v\)'s agree on that subspace. Otherwise restore a triple of equal forms at every z and extend the bit assignments to those middles by their common values. These are \(s+1\) independent dependencies, impossible by the dimension comparison. If all the r middle degrees exceed \(2^{s+2}\), every one has three equal forms on every such subspace by the number of binary forms. Thus \(r<h-k\), proving (1) by choosing the k smallest branch degrees.

This test can be used without the coarse threshold. For instance if \(k=1,\ d_i\le7\), two independent bit assignments already suffice, and their common four colors may have a triple at every large star even when some have only five neighbors. Testing a particular subspace does not require finding one that works for all trimmings. Only a single successful choice of triples is needed to force a strict descent.

## Stronger saturation test on a single hub

Suppose \(g\), the number of degree-at-least-five middles, equals \(h-1\), and \(h\ge2\). Take \(\Gamma\) to be exactly those g middles. Fix the degree-four middle trims. Before any conversion the ordinary incidence matrix in [the matching theorem](capacity_patterns.md#a-physical-matching-even-when-every-very-high-star-is-ignored) is square and invertible.

Choose one high branch i of degree \(4\le d\le7\). Prescribe arbitrary bits on its d adjacent middle sites, zero at the other high neighborhoods. All these middle sites are different. There is a **unique** extension to all remaining rows satisfying the surviving ordinary cubic constraints, by invertibility of that matrix. Identify the space of extensions with \(\mathbb F_2^d\). Thus the \(t_v\) of (2) give actual vectors in the d-coordinate space, read by dot product.

Take any two-dimensional subspace S of the bit assignments with the following elementary label test: its two coordinate evaluations on the d positions have no more than one simultaneous zero and no other repeated value more than twice. Then one can append a third bit at each position to give d distinct nonzero three-bit vectors, still spanning, since \(d\ge4\). The label matrix's row space contains S. Consequently for **every** such S, some \(z\in\Gamma\) of degree five through eight must avoid a triple coincidence of the forms \(t_v|_S\). One can also test this by choosing any spanning set of d distinct nonzero vectors in three bits and any two-dimensional subspace of its row space. The conclusion concerns only physical incidences after the fixed trims.

The next test gives the exact form of the obstruction whenever only one middle has sufficiently small degree to block.

## A sole blocking middle must give a star

Keep the saturation \(g=h-1\), with \(h\ge2\). Now choose **any** high branch of degree d, take \(l=\lceil\log_2(d+1)\rceil\) and \(N_0=2^l\). Suppose that all but one of the members of \(\Gamma\) have degree greater than \(N_0\). Let z be the remaining middle. Use the same unique extensions from the d coordinates at this branch. Denote by \(v_j\in\mathbb F_2^d\) the forms at its neighbors, evaluated on these extensions. For every two distinct neighbors j,k we must have
\[
                       |v_j+v_k|\in\{1,2,N_0-3,N_0-2\},       \tag{3}
\]
where bars count ones. If \(d\le N_0-4\) this gives the sharper
\[
                                 d_z\le d+1.                  \tag{4}
\]
In particular if a branch has degree four and just one of the degree-at-least-five middles has degree at most eight, that middle has degree **exactly five**. The degree-five branch version forces the sole blocking middle to have degree at most six. This can matter with arbitrarily many larger high vertices on both sides.

To prove (3), take an l-row tag matrix T with d distinct nonzero columns. It automatically has row rank l since \(d>N_0/2-1\). Suppose \(T(v_j+v_k)=0\). The two forms agree on the entire l-dimensional row space of T. Choose any third neighbor. There is a subspace of dimension \(l-1\) of this row space where the third agrees as well, since it imposes only one more homogeneous linear equality. Every other member of \(\Gamma\) has three equal forms on that same subspace by the number of possible colors. This contradicts the converted-branch test with \(s=l-2\). Thus no such T exists.

The possible sizes of a subset of the \(N_0-1\) nonzero l-bit vectors with sum zero are precisely
\[
                      \{0,N_0-1\}\cup[3,N_0-4].
\]
The missing sizes follow by distinctness and complementation, since the sum of the whole set is zero. For \(3\le k\le(N_0-1)/2\) choose \(k-2\) distinct nonzero vectors with nonzero sum w, choosing the last to avoid at most one additional value. The pairs \(x,x+w\) partition the entire vector space. Fewer than \(N_0/2\) pairs meet zero or the previously chosen vectors, so a remaining pair completes the required set. Complement for the other sizes. A set of the required size would give the columns of T on the support of the difference, filling all other positions with distinct remaining vectors. This proves (3).

Translate the first neighbor form to zero. If \(d\le N_0-4\), identify a nonzero difference of weight one or two with an edge on \(d+1\) symbols, by adjoining the extra symbol when the weight is one. All such edges intersect pairwise, since disjoint edges sum to four symbols. There are at least four edges, so they are a star, proving (4). Even when d is larger, interpret the differences as even subsets of \(N_0\) symbols by adjoining one parity bit and padding with zeros. After quotienting by complements the four permitted weights in (3) again give actual edges. Distinct differences do not become identical in this quotient, since their sum would have weight \(N_0\) after adding parity. Two disjoint edges cannot have an allowed sum, since \(4\notin\{2,N_0-2\}\). Thus the forms again give a star, now on \(N_0\) symbols. In both versions the star condition concerns all neighbors, not just one selected triple.

## Several blocking middles at once

Continue at \(g=h-1\) and choose any \(1\le k<h\) branches to convert. Write \(l_i=\lceil\log_2(d_i+1)\rceil,\ N_i=2^{l_i}\) on these branches and \(s=\sum(l_i-2)\). Suppose that exactly k members of \(\Gamma\) have degree at most \(2^{s+2}\), forming a set Z. Fewer than k is already excluded by the rank test. Then
\[
       \prod_{z\in Z}d_z\le \prod_{i=1}^k R_*(d_i),
       \qquad
       R_*(d_i)=\begin{cases}
           R(d_i)& d_i\le N_i-4,\\
           N_i & d_i> N_i-4 ,
        \end{cases}
\]
with R from [the all-degree product test](capacity_product.md). For example, with two degree-four conversions, if just two of the degree-at-least-five middles have degree at most sixteen, their degrees have product at most 36.

To verify this, prescribe arbitrary bits on the combined high neighborhoods of the k chosen branches, zero at the other high neighborhoods. The square ordinary matrix at saturation again gives a unique extension. The neighbor forms \(v_j\) of the middles in Z may therefore be read as vectors in the direct sum of the k coordinate spaces. Restrict the assignments to the row spaces of arbitrary tag matrices as above. This leaves dimension \(\sum l_i=s+2k\). At each member of Z choose any triple. The resulting \(2k\) equal-value conditions must be linearly independent on that space. Otherwise the kernel contains an \((s+1)\)-dimensional subspace, and every remaining member of \(\Gamma\) can choose its three same-color neighbors there.

Select one neighbor at each member of Z, giving a tuple, and sum their forms in the direct sum. For two different tuples the sums remain different after **every** choice of tag matrices. Indeed choose triples containing the two different positions wherever the tuples differ. The difference of sums is a nonempty sum of the independent conditions, by using the indicated difference as the first condition in each of those triples. Consequently each nonzero tuple difference has a block i of weight in \(\{1,2,N_i-3,N_i-2\}\). Otherwise the zero-sum construction in each block independently could kill that difference.

For \(d_i\le N_i-4\) use the independent sign distribution of the product test in that block. For larger \(d_i\) use a uniform random word in the row space of one fixed full-rank tag matrix. This gives zero character mean on the four indicated weights by the zero-sum calculation, with probability \(1/N_i\) of the zero word. Independent choices across blocks give orthogonal signs for distinct tuples. The same squared-sum proof as in the product test gives the bound. These are auxiliary sign averages on linear forms. No additional graph comparison or new use of a physical vertex is needed.

## Scope

These comparisons cost no order beyond the original physical projection. They apply in both orientations of any [tight four-deficit relation](capacity_stars.md#application-to-four-units-of-deficit) with independent high sites. A graph with many high sites all of degree four can evade the large-degree tests. The rank and matching conditions in the companion note apply in that case as well.
