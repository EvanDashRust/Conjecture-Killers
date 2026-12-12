# Connecting the bivalent vertices by small path differences

Let \(X\) be a finite simple 2-connected graph with at least
two bivalent vertices. Form a graph \(J\) on its bivalents.
Join \(w,w'\) if two simple \(w,w'\) paths in \(X\) differ
in length by one or two.

**Theorem.** The graph \(J\) is connected unless \(X\) is
a cycle of length \(2\bmod 4\). In the exception, \(J\)
has exactly two components, the two parity classes around
the cycle.

We use the cycle decomposition and piece reduction in
[movable_step.md](movable_step.md). In a cycle of length \(n\)
the edges of \(J\) are precisely the pairs at cyclic distance
\[
        h=\begin{cases}
              (n-1)/2& n\text{ odd},\\
              n/2-1& n\text{ even}.
           \end{cases}
\]
Thus the cycle case follows by taking \(\gcd(h,n)\).

Suppose now \(X\) is not a cycle, and color its bivalents red
and blue, using both colors, with no edge of \(J\) between
different colors. Call vertices of degree at least three
original vertices, as these survive suppression.

## A cycle restriction

Consider any cycle \(D\) with an original vertex. Suppose a
red bivalent off \(D\) can reach every original vertex of
\(D\) by a path meeting \(D\) just at that vertex. These
approaches can be chosen separately.

If \(D\) contains a blue bivalent, then **the blue positions
are exactly one parity class** and \(n=|D|\equiv2\bmod4\).
Indeed both positions at distance \(h\) from a blue position
must be blue. A red position there gives an edge of \(J\)
by the two arcs alone. An original vertex there gives such
an edge by prefixing the two arcs with the approach from
the exterior red vertex. Thus the blue positions are closed
under addition of \(h\) modulo \(n\), giving the assertion
since at least one position is uncolored.

In particular every strand on \(D\) between consecutive original
vertices has even length and contains blue. If an exterior blue
vertex has the same approach property, there cannot be any red
on \(D\). Otherwise the red positions too would form a whole
parity class, leaving no room for an original vertex. When \(D\)
contains blue but no red, each strand has length exactly two
because positions in the other parity class are all original.

## Parallel strands

Suppress the bivalents, retaining every strand between original
vertices. The cycle of any two parallel strands contains a
bivalent by simplicity. Every exterior bivalent can reach
either original end avoiding the other, by 2-connectivity,
and the approach necessarily misses both strand interiors.

If the exterior contains red, the cycle must contain red too.
Otherwise it contains blue only, so both strands have length
two by the cycle restriction. This gives length four instead
of two modulo four. Similarly any exterior blue requires blue
on the cycle. Hence under our two-color assumption every
parallel pair has both colors on its cycle, and its exterior
cannot contain both colors by the cycle restriction.

There cannot be two edge-disjoint parallel pairs of strands,
since one pair would put both colors outside the other.
This leaves at most one parallel class of size above one.
If there are only two original vertices, they have at least
three parallel strands, hence exactly three. Each strand is
monochromatic on its interior when nonempty, being outside
the other two. Each color must occur in at least two strands
since every pair contains both colors. This is impossible.

## A simple 3-connected piece

There are now at least three original vertices. If there
is a parallel class, designate a strand with a bivalent in
that class as virtual, dropping the other members of the
class from the suppressed graph. Otherwise designate any
strand with a bivalent as virtual. Apply the
[piece reduction](movable_step.md#the-piece-containing-the-switch).
Only the poles of the initial virtual edge could have lost
degree, so all the hypotheses there hold. Write \(R\) for
the resulting simple 3-connected graph, \(uv\) for its virtual
edge, and \(H\) for the physical expansion of its nonvirtual
edges.

At least one bivalent lies outside \(H\), on the initially
designated strand. Every bivalent outside \(H\) has an approach
to each pole meeting \(H\) only at that pole. In particular
there is a physical \(u,v\) path with interior outside \(H\)
by joining two such approaches from the same exterior bivalent
and discarding repetitions. Every exterior bivalent can reach
all original vertices of any expanded peripheral cycle avoiding
at least one pole, as shown in
[movable_step.md](movable_step.md#peripheral-cycles-force-uniform-strand-lengths).

**Claim.** No bivalent of \(H\) has the opposite color to
a bivalent outside \(H\). To see this take a red bivalent \(s\)
outside and suppose blue occurs inside. Color the nonvirtual
edges of \(R\) according as their strands contain blue or do
not. By the cycle restriction, every peripheral cycle avoiding
at least one pole is monochromatic in this edge coloring.
The [cycle decomposition](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided)
therefore forces **every nonvirtual edge to contain blue**.

Take a peripheral cycle \(C\) of \(R\) through \(u\) avoiding
\(v\), which exists by the same decomposition. Each vertex
\(z\ne u\) on \(C\) has an edge to \(R-V(C)\) since \(C\)
is induced and \(R\) has minimum degree at least three. Choose
one such edge and a blue bivalent in its strand. This blue
bivalent can reach all original vertices of the expanded
cycle \(C^*\) privately. Reach its own end on \(C\) directly.
For any other vertex different from \(u\), use the connected
\(R-V(C)\) and that vertex's own incident strand to the
complement. To reach \(u\), pass through this complement to
\(v\) then use the exterior \(v,u\) path.

The cycle contains blue and has exterior approaches in both
colors. Hence it has no red, all its strands have length two,
and \(n=|C^*|\equiv2\bmod4\). Choose the original vertex
\(z\) at distance \(n/2-1\) from \(u\) around \(C^*\).
Reach \(u\) from \(s\) outside \(H\), take either arc to \(z\),
and append the same section of a strand going off the cycle
from \(z\) to a blue bivalent. This gives a red-blue pair
with difference two, a contradiction. This proves the claim.

If any bivalent were inside \(H\), the claim would force
all bivalents to have the same color. Thus all its strands
have length one. As in the
[unit case](movable_step.md#both-uniform-cases-give-a-switch),
the peripheral cycle through \(u\) avoiding \(v\) supplies
two simple \(u,v\) paths in \(H\) differing by one or two.
Pick a red and a blue bivalent, both outside \(H\). Disjoint
links to \(u,v\) exist by 2-connectivity and meet \(H\)
only at their ends. Appending them gives the forbidden edge
of \(J\), proving the theorem.
