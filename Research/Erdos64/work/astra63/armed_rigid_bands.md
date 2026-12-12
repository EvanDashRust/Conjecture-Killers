# Rigid bands with powered arms and holes

Require the **entire decorated expansion** (not only its clean links)
to be dyadic-cycle-free. All maxima of excess below use only arms
of power length at most \(L\) and disjoint as in the slot theorem.

Use the [band decomposition](clean_strands.md#decomposition-and-clean-pieces)
in a rigid node R, with congruence modulus \(g=4L\) for a
power of two \(L\ge4\). Open the skeleton at its parent edge.
Call \(k\) links holes. Each remaining link is a clean
[armed slot](armed_slots.md), of constant positive length less
than \(2g^2\). We use the following consequences of the slot
hypotheses.

* A bare edge has excess \(-1\). A nonbare link of length
  two has a route of excess zero. At length at least three
  some route has excess at least one, at least two for
  even length. Excess counts twice the number of internally
  marked sites with private power arms to the common exterior
  vertex \(z\), minus route length. The arms have length at
  most \(L\).
* On a cycle of length at least \(4L\) the total excess
  cannot be positive by the cycle placement bound. It is
  strictly negative for lengths two modulo four. Markings
  in different links have disjoint private interiors.
* For the one-hole refinement and the expansion count use
  the clean series-parallel decomposition. Every parallel
  node has length less than \(g/2\) and two nonbare
  alternatives of degree one at both poles. An unused
  alternative can give a power arm from either chosen pole
  to \(z\) avoiding the other pole. We do not require this
  of general series links.

Then \(k\ge1\), there are at most \(2k-1\) bands, and their
total number of nonterminal skeleton vertices is at most
\(6k-4\). For \(k=1\) there is a single \(K_4\) band, with the
hole on the internal rung. Writing \(v,u\) for the hole and
whole-node residues, respectively, we obtain the following restrictions
\[
   v=0,\qquad u=a+b<2L,\qquad a+b\text{ is not a power of two}.
\]
Here the two arms of the first terminal have equal actual
length \(a\) and those of the second have equal actual length
\(b\). In particular \(u\ge3\). There is a route of length
\(u\) avoiding the hole, and outside the hole there are two
internally disjoint routes of lengths \(2a,2b\) between the
hole poles.

## The clean forest and terminal contacts

An internal link of a band has doubled residue zero by the
[interior-link lemma](interior_weights.md) and the shore
contractions of the band decomposition. Thus every clean
internal link has length a positive multiple of \(2L\)
and excess at least two.
The clean internal links of a band form a forest. A cycle
in them would already have length at least \(4L\) and strictly
positive excess. This assertion uses the original links in
the band, without any contracted shore in the cycle.

For each **original** terminal of the R node occurring at
a band, each tree of that forest receives at most one clean
link from that terminal. To prove this, suppose two such
contacts are joined by a forest path of \(j\ge1\) links.
Let their terminal arm lengths be \(a,b\). For \(j\ge2\)
the cycle through the terminal has length at least \(4L\)
and excess at least \(2j-2>0\).

For \(j=1\), choose a continuation from the opposite local
terminal to the first of the two contacts it reaches,
avoiding the original terminal and the other contact.
Such a path exists by connectedness after deleting the
original terminal, stopping at the first contact. Writing \(w\)
for the intervening link length, comparing the two ways to
finish at the original terminal gives
\(a-b\equiv w\pmod{4L}\), since \(2w\equiv0\). The continuation can use a
contracted shore since this calculation uses only congruence.
If \(w=2L\), then \(|a-b|\ge2L\)
and the physical cycle using the two arms and the internal
link has length at least \(4L+2\) and excess at least
\(1-1+2>0\), impossible. If \(w\ge4L\), this cycle has
positive excess unless both arms are bare. In that case
\(w\equiv0\pmod{4L}\), and the cycle length is two modulo
four with excess at least zero, again impossible.

## Counting all bands

In one band let \(n\) be its number of interior vertices,
\(t\ge1\) the number of trees in its clean forest, including
isolated vertices, \(i\) its internal holes, and \(b\) its
holes from original terminals. Let \(c\in\{0,1,2\}\) count
the local terminals that are contracted shores. Such terminals
each have two links into the band. The interior degree sum
in the local skeleton gives
\[
      3n\le 2(n-t+i)+(2-c)t+b+2c,
      \qquad n\le 2i+b+c(2-t).
\]
For a single band this gives \(2\le n\le2i+b\).
For an end band of a multiband node it gives
\(2\le n\le2i+b+1\), so each end band must contain an
internal hole or a hole to an original terminal. In
particular a single seam hole cannot pay for either end.

Call a band marked if \(i+b>0\). In a multiband node
every unmarked band is internal. It has \(c=2\) and
\(2\le n\le 4-2t\), so \(n=2,t=1\) and its clean rung
has length at least \(2L\). Two such consecutive bands need a hole
in the seam between them. Otherwise both seam links and
both rungs form a physical cycle of length at least \(4L+2\)
and excess at least \(2+2-1-1>0\).

If there are \(p\) marked bands and \(s\) seam holes,
there are consequently at most \(p-1+s\) unmarked bands
between the two marked ends. Since \(p\le k-s\), the band
count \(B\) is at most \(2k-1\), also true for a single
band. Summing the degree bound and using
\(\sum c=2(B-1)\) gives
\[
                  \sum n\le 2k+2(B-1)\le 6k-4.
\]
For example the nonparent link count is at most
\(3\sum n+k+2(B-1)\), by counting the internal forest
and holes, the links to original terminals by simplicity,
and two links per seam. This is linear in \(k\) with an
absolute constant.

## A single hole

Here \(B=1\) and \(2\le n\le 2i+b\) require an internal
hole and \(n=2\). The capped skeleton is \(K_4\). Write the
arm lengths from the first terminal as \(a_1,a_2\), and the
corresponding lengths from the second as \(b_1,b_2\). Then
\[
 2v=0,\qquad a_1-a_2\equiv b_1-b_2\equiv v\pmod{4L}
\]
by the internal weight and the prefix and suffix comparisons.

We need a small refinement of the excess argument for the
four-arm cycle. Call the maximum excess of a link its best
attainable excess over all physical routes and private marks
inside that link.

### Changing a mark in a saturated cycle

Consider a marked cycle of length \(N\ge g\) with total
excess zero. The two placements at each mark use up all
residues modulo \(N\), since there are \(N/2\) marks.
If one mark at position \(j\) can be moved while leaving
all other marks and arm lengths unchanged, its two placements
must fill exactly the same pair of remaining residues. Their
sum modulo \(N\) is \(2j+g\), independent of its arm length.
So a move of positive distance strictly less than \(N/2\)
is impossible.

For a long clean link of length \(l\ge g/2\), its top node is
series. Write \(r\) for its number of parallel children,
\(b\) for its number of bare edges and \(f\) for the number of
bare-bare junctions. Each parallel child has length at least
three and less than \(g/2\). For \(r=0\) the excess is at
least \(l-2\). For \(b=0\) one has \(r\ge2\) and the excess
is at least \(r+2(r-1)\) by marking each junction from the
preceding parallel child. For \(b,r\ge1\), the anchor
construction of [the series proof](armed_slots.md#induction-through-series-and-parallel-nodes)
gives excess at least
\[
                  3r-b+2f,\qquad f\ge\max(0,b-r-1).
\]
In particular this is at least \(2r-1\). The same estimates
apply to \(l=g/2-1\) if the top node is series. If the top node
at this shorter length is parallel, choose one of its series
alternatives with the same length. Any markings inside that
alternative work in the original link as well.

Two consequences will be used.

1. A clean link with \(l\ge g/2-1\) and maximum excess one
   must have \(r=1,b=2,f=0\) in the chosen series expression.
   Indeed \(l\ge7\), and the displayed lower bound at \(r=1\)
   permits only these values. Thus it is a bare edge, a
   parallel child and a bare edge, with \(l\le g/2+1\).
2. A clean link with \(l\ge g+1\) and maximum excess at most
   three requires \(r=2,b=3,f=0\). Indeed \(r=0\) is
   impossible, as is \(b=0\) by the preceding estimates.
   With \(r=1\) we have \(b\ge g/2+2\) and the excess is
   at least \(b-1>3\). With \(r\ge3\) the bound \(2r-1\)
   suffices. With \(r=2\) one needs at least three bare
   edges by the length bound on parallel children, and the
   displayed bound gives precisely the stated possibility.
   The series expression is a bare edge, parallel child,
   bare edge, parallel child, bare edge. Its length is
   \(g+1\) and the maximum excess is three.

In either case use the marking just described, fixing the
route and internal marks through each parallel child.
One unused alternative of a parallel child can mark either
of its two junctions. Both are between a bare edge and
that child, so there is no competing mark. The two
markings have the same maximum excess and differ in the
position of just one mark, by the child's length, strictly
between zero and \(g/2\). Therefore neither case is possible
on a saturated cycle of length at least \(g\).

### The arm lengths

For \(v=2L\), the lengths in each pair of arms differ by
at least \(2L\). The four-arm cycle has length at least
\(4L+4\), and each larger arm contributes at least one to
the excess. Both smaller arms must therefore be bare and
each larger arm has maximum excess exactly one. This gives
a saturated cycle with long links of the first forbidden
type above.

Now take \(v=0\). If either pair is unequal, one arm has
length at least \(g+1\). Its maximum excess must be at most
three since the other three arms each contribute at least
\(-1\). By the second consequence its maximum excess is
three and the cycle is saturated, again impossible.

Hence the two actual lengths at each terminal agree, say
\(a,b\). The physical four-arm cycle has length \(2(a+b)\),
so \(a+b\) is not a power of two. If \(a+b\ge 2L\) and both
are nonunit, at least one exceeds two, so total excess is
positive. If one length is one, the other, say \(a\), is
at least \(2L-1\). Both longer links must have maximum excess
one to avoid positive excess. Again a link of the first
forbidden type would lie on a saturated cycle. Thus
\(a+b<2L\), as claimed.

## Size after clean expansions

The same linear bound with a constant depending on \(L\)
holds for the underlying network after expanding the clean
links, excluding the decorations themselves. Each parallel
node has exactly two alternatives. Each clean series node
has fewer than \(2g^2\) links, each of strictly smaller
length. With parallel nodes merged and no clean rigid nodes,
both the depth and the branching are bounded in terms of
\(L\).
