# Long returns with distinct starting sites at the deleted root

A return to a prescribed path P has distinct ends on P and
nonempty interior off it. For \(L\ge2\) let \(r_L\) be the
maximum number of returns of length **at least L edges** that
can be oriented with pairwise disjoint interiors, different
starting sites and no arrival site used as a start. Arrival
sites may repeat within this family.

**Theorem.** Let H be a least one-defect obstruction of order N,
minimizing edge count second. Delete its bivalent q if present,
otherwise any q, to form \(G=H-q\). For any pair of different
neighbors s,t of q and any P in G longest between them in its
own parity, with m vertices, for each fixed L there exist
\(c_L>0\) and a threshold \(m_L\) such that
\[
                   m\ge m_L\quad\Longrightarrow\quad
                   r_L\ge c_L m .                             \tag{1}
\]
This works for **either** starting parity, when available. It
does not require a bounded maximum degree, a girth bound,
or any ratio between m and N. For large N at least one choice
of pair and parity has large m, as quantified below.

Here N is the [one-defect minimum](terminal_comparison.md),
**not** the minimum with two allowed bivalents. The theorem is a
written deduction with a computer-assisted input via
[the terminal budget](terminal_budget_and_escape.md) and no
effective threshold or Lean check. In contrast with the
[shorter proof for unrestricted lengths](linear_returns.md),
it forces arbitrarily large **fixed** minimum lengths in the
packing. The constants may decay with L. It does not force
one positive density as L tends to infinity.

## The two cuts for long returns

We give a separate finite argument on any graph. It needs
neither longestness nor cycle exclusion. For any set A of tips,
a return means an A-path with at least one interior site. There
exist X outside A and T in A with
\[
    |X|+|T|\le4L(r_L+1)+r_L
\]
such that in the graph minus X every return of length greater
than a constant depending only on L has both ends in T. For
the first cut delete edges within A and use [Bruhn, Heinlein
and Joos, *Frames, A-paths and the Erdős-Pósa property*,
Theorem 6](https://arxiv.org/pdf/1707.02918v3#page=5).
A vertex-disjoint packing of \(r_L+1\) long A-paths would be
admissible after arbitrary orientations. Thus \(X_0\) off A
and \(T_0\) on A of total size at most \(4L(r_L+1)\) hit them
all.

In the graph after deleting \(X_0\cup T_0\), use the remaining
tips \(A'=A-T_0\). Keep just the components reaching them.
Form the induced core D on \(A'\) and all sites of returns to
\(A'\). Every such return has length less than L. Hence, by
[the core argument](return_layers.md#the-core-and-its-private-branches),

* each component outside D in the kept graph has a unique joint
  in D,
* every simple path in \(D-A'\) has at most \(k=k(L)\) sites.

These two facts use no degree conditions. They include the case
of a lone tip with nothing else in its core.

Mark a joint x in D if it has a path of length at least L to
a member of \(T_0\), with the whole interior inside one private
component at x. The last edge, restored for this test, is a real
edge to \(T_0\). Take a maximum disjoint linkage inside D from
\(A'\) to marked joints, allowing zero lengths. Trim each link
to its last \(A'\) site. Append the witnessing route to \(T_0\)
at each end. This gives an admissible family for \(r_L\), since
distinct joints have disjoint private components and any shared
arrival tips are outside \(A'\). Thus Menger gives a second cut
of at most \(r_L\) sites in D. Add these sites to X or T
according to membership off or on A, starting at \(X_0,T_0\).

Now take a surviving return starting outside T. If its other tip
is outside \(T_0\), the first cut already bounds its length.
If the other tip is in \(T_0\), it first travels through D, then
uses a single edge to \(T_0\) or a final segment through one
private component. An intermediate visit to a private component
would have to repeat its joint. The initial portion inside D
has length at most k. The last segment has length less than L,
since otherwise we reached a marked joint without using either
cut. This proves the assertion with bound \(k+L\).

### Visits to a prescribed set

The same argument works with a requirement of visiting a set
B disjoint from A in place of the lower length bound. Write r
for the oriented packing number with this requirement. By
[Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=4)
the first cut needs at most \(2r\) vertices. No surviving
fresh-to-fresh return can visit B, so D now misses B. Mark
a joint when its private route to \(T_0\) visits B. The second
cut still costs at most r and leaves no return **visiting B**
with an end outside T. There is no increase of the prescribed
set. This version alone says nothing about the lengths of paths
outside B.

## The offset alternative and (1)

More generally, in any dyadic-free graph G of order below N on
a path P as in the theorem, suppose a length \(D-r\), allowing
any dyadic D, is missing between its ends. For each fixed L
and sufficiently large m, at least one of
\[
  r,\qquad \#\{v\in G:d_G(v)<3\},\qquad r_L
\]
is at least a positive constant times m, where r is a positive
integer. Indeed if all were \(o(m)\), apply the two cuts with
\(A=V(P)\), giving \(|X|+|T|=o(m)\). The threshold \(k+L\)
is fixed. Apply [the long-return cut theorem](long_return_cut.md)
to get the missing path, a contradiction.

In the theorem's application, G has order \(N-1\), is connected,
and has only two or three sites below degree three. This follows
from the [tie-break and neighbor argument](terminal_comparison.md#exact-reduction).
Any length \(D-2\) between s and t in G would close with the
original two edges at q to a simple dyadic in H. Thus take
\(r=2\). This proves (1). Even if the original path is odd,
the offset theorem seeks an **even** path in that case. The
input there is the whole small subgraph with a low number of
degree losses.

## A terminal pair must have a long route at large order

Take the maximum number m of sites of a path in G between any
two different neighbors of q, with no parity constraint. Then
the largest cycle through q in H has \(m+1\) edges. The whole
circumference of H is at most \(2(m+1)\). Indeed to any cycle
missing q there are two paths from q disjoint except at q and
ending at distinct first contacts with the cycle, by
2-connectivity. Use its longer arc.

By [the elementary vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits)
all simple paths in H and hence G have length at most
\(4(m+1)^2\). The [depth-first order bound](terminal_budget_and_escape.md#few-external-neighbors-and-bounded-internal-path-length-imply-small-order)
in G with empty boundary and at most three deficient sites bounds
\(N-1\) by a function of m. Thus any fixed threshold for m holds
for this maximum at sufficiently large N. The maximizing pair
and its parity are available in (1). We have made no assertion
about the sizes of distinct global minima.

## The gap

The theorem forces many long passages with distinct sources.
They could return to a sparse set of high-degree sites on the
path. Even with distinct destinations, independently chosen
lengths need not be compatible with a single simple cycle.
The proofs give no fixed positive density uniform over growing
L, no upper bound on the unknown finite minimum, and no solution
of the unrestricted problem.
