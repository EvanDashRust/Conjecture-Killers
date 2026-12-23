# Long returns cannot all be blocked cheaply

Let G be a finite simple dyadic-free graph of order below the
[one-defect minimum](terminal_comparison.md) N. Let P be a path
on m vertices between fixed ends, longest among paths of its
own parity between those ends. A return joins two distinct P
sites with nonempty interior off P. All lengths count physical
edges and \(D\) in an offset \(D-r\) denotes a power of two at
least four.

**Theorem.** Fix L. Suppose \(m\to\infty\), only \(o(m)\) sites
of G have degree below three, and for some \(X\subseteq V(G)-V(P)\)
and \(T\subseteq V(P)\) of total size \(o(m)\) the following holds.

> Every return of length greater than L in G−X has **both**
> ends in T.

Then for every integer \(1\le r=o(m)\) a simple path between the given
ends of length \(D-r\) exists in G. It need not have the original
parity. The theorem has no maximum degree or ambient order ratio
restriction. Equivalently for each fixed L there is an
\(\epsilon_L>0\) for which the conclusion holds at sufficiently
large m if the low-degree count and \(|X|+|T|\) are each at most
\(\epsilon_L m\), for every \(1\le r\le\epsilon_L m\). Negate
with \(\epsilon_L=1/i\) and threshold i to get the sequence
formulation.

This is a written argument with a computer-assisted input at the
last step through [the terminal budget](terminal_budget_and_escape.md).
The use of the order budget N is explicit. It gives no exclusion
at a specific finite N under an unknown threshold.

## From the layers to a physical subgraph

Use [the core and layer count](return_layers.md), first enlarging
X and T to include the low-degree sites off and on P, respectively.
Write \(A=V(P)\). Retain the bare graph on \(U_J\) from that proof,
including its path labels and the one selected private branch at
each site where one exists. Thus
\[
       |A-U_J|=o(m),\qquad m-o(m)\le |U_J|\le C_Lm.
\]
The sites of \(U_J\) seeing a deleted core neighbor can be numerous,
but the deleted neighbors themselves all lie in \(Z_J\) of size
\(o(m)\). Branch labels are tight at uniform bare sites.

Remove also the bare sites Y above a slowly increasing degree
threshold in the **bare** graph. As in [the original construction](apex_limit.md#choosing-the-thresholds)
use the linear edge bound and a degree-frequency subsequence
so that \(|Y|=o(m)\) and surviving bare degrees are uniformly
integrable. Drop the decorations of removed sites. Call the
remaining bare graph F. Mark direct incidences to \(X\cup Z_J\cup Y\)
as well as incidences to X inside the kept decorations. Multiple
incidences at one physical site cost just \(o(m)\) such sites
by charging two-edge paths between distinct actual hubs. This
also bounds the number of affected decorations.

Apply [the decorated line theorem and its finite transfer](decorated_lines.md).
For clarity the hypotheses hold as follows.

* There are only \(o(m)\) breaks in the surviving directed
  path, whose sites comprise a positive proportion of F.
  The labels at a uniform bare site are tight and remain tight
  throughout fixed-radius neighborhoods by uniform integrability
  of the bare degrees. The same applies to avoiding the exceptional
  sites, including T, both ends, breaks, and coincidences.
* Counting marks as one extra edge, every physical site away
  from these exceptions has degree at least three. In the core
  before removing bare neighbors, an ordinary site had two core
  neighbors and a third incidence there, to X, or in a selected
  branch. Branch sites retain all incidences. Every chosen
  nontrivial branch has a mark.
* There are \(o(m)\) actual hubs. Every dyadic avoiding hubs
  in the represented graph would already be physical. The
  fixed-price argument in the transfer thus gives common-apex
  exclusion in the limit. All finite one-defect comparisons
  apply eventually at each fixed order since \(N>|G|\ge m\).

Retain in F just the components reaching a surviving A site.
**Every** site in them is within k edges of such a site, by
trimming any approach at the first hit and using the simple
path bound in the original core off A. Thus only \(o(m)\)
sites in these components carry a direct mark or a branch,
by the fixed-radius conclusion. Components separated from
all path sites by Y need not satisfy that conclusion.

Keep these components without their decorations, and restore
all of the original physical P, including its missing sites.
We have a connected subgraph of G of order \(O_L(m)\), with
only \(o(m)\) sites of degree below three. Indeed every loss
outside the exceptions, restored path sites and branches
is covered by a direct mark, since discarding a whole component
of F removes no edge from a surviving one. The
[linear physical budget theorem](terminal_budget_and_escape.md#a-linear-physical-budget-forces-every-small-return-offset)
now gives the required path in this subgraph. In its notation
the path length is \(m-1\), making no difference to the order
or loss estimates.

## Replacing the global order comparison by local tests

In the theorem one may replace \(|G|<N\) by the following conditions
in any proposed sequence of failures at \(r=o(m)\).

1. G is inside a 2-connected host of minimum degree at least three
   with \(o(m)\) sites of G missing an incidence. Alternatively
   require that every nonempty set disjoint from the path and
   a designated set of \(o(m)\) exceptions has at least two
   outside neighbors in G.
2. Close P with a path of r edges with fresh interior outside G, using
   the existing end edge if \(r=1\) and it is already present.
   The resulting graph passes [the two hereditary tests](perimeter_exits.md#adding-sites-of-low-total-deficiency)
   through every fixed order eventually.

Put all exceptions or missing-incidence sites into X off P and T
on P. This supplies the private piece conditions by the host
deletion test, with another P site surviving. The first hereditary
test supplies all fixed-order DFS and marked comparisons. It
remains to justify the component charge in (3) of
[the layer argument](return_layers.md#counting-the-layers).
At fixed j every component in question has longest path at most
\(l=k+16\cdot4^j\). With at most one incidence to the boundary
it would be a one-defect example, and otherwise a simple boundary
fold would have at most one bivalent, since all component degrees
are retained. If either comparison were dyadic-free its longest
path would be at most \(2l+2\). Root a depth-first tree at the
folded vertex if present, otherwise anywhere. The
[order argument](large_congruent.md#degrees-and-the-short-diameter-test)
uses bounded comparisons on physical child subtrees with at most
one added vertex. Thus the first test bounds this graph's order
by a constant depending on j and L alone. The same test at that
bound rules it out since deleting the folded vertex if present
leaves a physical subgraph. A duplicate still supplies price two.
This proves the component count at each fixed j. Choose J tending
to infinity sufficiently slowly that all required tests through
that level hold, also imposing the growth condition there.
The summation is unchanged.

Finally the graph with the r-edge return is dyadic-free under
the missing-length hypothesis. For a new return, any new cycle
would use the whole return and a simple path in G. The restored
\(O_L(m)\)-site subgraph above and the return now include a
simple cycle of length \(m-1+r\), with only \(o(m)\) deficient
vertices in total. Taking the induced graph on the entire restored vertex set and
the closing path does not increase deficiencies. This contradicts
[the local perimeter theorem](perimeter_exits.md#adding-sites-of-low-total-deficiency)
at that order ratio. This version needs no numerical margin
replay once both tests are imposed explicitly.
