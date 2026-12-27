# Two signed comparisons for a pair of disjoint passages

Write \(D(A)=\{a-b:a,b\in A\}\). Call \(A\) adjustable if
\[
                          2\in D(A)+D(A).
\]
All quantities in \(A\) are lengths or total lengths of physical
paths. Differences may be negative. A difference of two alone works
by taking the other difference zero. A difference of one can be taken
twice. An adjustable set has gcd of differences one or two. Adjustment
does not by itself assert a single difference of one or two.

A useful elementary rule is the following. Given a common baseline
\(t\) and three attainable values \(t+\Delta_1,t+\Delta_2,t+\Delta_3\)
with \(\Delta_1+\Delta_2-\Delta_3=2\), take the two comparisons
\(\Delta_1\) and \(\Delta_2-\Delta_3\). The alternatives realizing the
three changes need not be mutually compatible in one traversal. The
second comparison uses two separate alternatives. In the application
to a chain the two comparisons will be made on different layers.

## 1. A fixed pair with at most two further bivalents

**Lemma.** Let \(K\) be a finite simple 2-connected graph without a
square. Let its distinct roots \(s,t\) have degree two. Suppose all
remaining vertices have degree three apart from at most two further
degree-two vertices, called spares. The set of lengths of simple
\(s\)-\(t\) paths is adjustable.

We first record an elementary block fact for later use. Suppose a
connected subcubic graph \(J\) has two terminals \(x,y\) of degree
at most two, and is 2-connected upon adding the edge \(xy\) and
simplifying a duplicate. Every vertex is on a simple \(x\)-\(y\)
path, by a two-fan to the terminals. The added edge cannot occur on a
path through a third vertex. Delete the bridges of \(J\). Each
nonsingleton component is 2-connected since it is bridgeless and
subcubic. The tree of components is the chain between the terminals,
as an off-chain branch would never be visited. In a nonsingleton
component the two chain ends are distinct bivalents. Each bridge
uses a separate slot on a vertex of internal degree two, and a
terminal in the component has degree at most two in \(J\). Thus
paths through that component may be varied at fixed additional cost.

Prove the lemma by induction on order. Suppose the terminal length
set has no adjustment. In particular any unequal lengths differ by
at least three. Choose a shortest \(s\)-\(t\) path \(P\). It is
induced. Each vertex on it can supply at most one off-path edge,
including the roots. A component \(F\) off \(P\) has at least two
distinct contacts on \(P\), by 2-connectivity. For an ear of length
\(h\) between contacts with gap \(x\) on \(P\), its replacement gives
an increment \(h-x\). Thus \(x\le h\), and \(h-x\) is zero or at least
three. No vertex off \(P\) meets two vertices of \(P\). That would
give \(h=2\), forcing \(x=2\) and a square.

### Middle contacts consume spares

Take any contact \(b\) of \(F\) other than its two extreme contacts,
and let \(w\in F\) be its neighbor. If \(w\) has two paths disjoint
except at \(w\) to two other contacts via \(F\), their ends may be
chosen on opposite sides of \(b\). Indeed, if both are on one side,
start from an opposite contact, enter \(F\), and walk toward \(w\)
inside \(F\) up to the first meeting with either path. Reroute that
arm from the meeting point to the new contact. If the meeting is
at \(w\), replace either arm.

Call the contacts \(a<b<c\) in path order. The arm lengths are
\(A,1,C\), with middle arm \(wb\). If the two rail gaps are \(d,e\),
the ears between \(ab,bc,ac\) give increments
\[
                  A+1-d,\qquad 1+C-e,\qquad A+C-d-e .
\]
The elementary rule gives adjustment, impossible.

Suppose now \(w\) is cubic. Adjoin the other contacts to \(F\) as
leaves using just their incident edges into \(F\). By the preceding
failure of a two-fan there is a vertex \(v\ne w\) separating \(w\)
from all these leaves. A terminal leaf cannot be such a separator,
since there are at least two and each is pendant. Hence \(v\in F\).
Write \(U\) for the component of \(F-v\) containing \(w\). Its
only exterior neighbors in \(K\) are \(b,v\). Form a graph \(J\)
on \(U,b,v\) keeping the internal edges of \(U\) and the edges
from it to the two displayed terminals. The terminal \(b\) has
one edge and \(v\) has at most two, since some other contact can
be reached from \(v\) outside \(U\).

The completion \(J+bv\) is 2-connected. After any vertex deletion,
connectivity follows by taking paths in \(K\) with that deletion and
replacing passages through the omitted part by the added edge, or
erasing a return to the same terminal. If a terminal itself is deleted,
all omitted passages can return only to the one remaining terminal.
The graph \(J\) contains a cycle, since otherwise all leaves of its
tree would be terminals and no interior vertex such as \(w\) could
have degree three. A nonsingleton block on its terminal chain is a
strictly smaller instance of the lemma. Its only possible extra
bivalents are original spares. Its comparisons lift first to \(J\)
and then to \(P\) by fixing a path from \(v\) to another contact through
\(F\) outside \(U\). This is a contradiction. Thus every nonextreme
contact has its neighbor at a spare, which is a leaf in \(F\).

### Excluding the rest of the component

If \(F\) has \(m\) contacts, its \(m-2\) nonextreme ones have spent
distinct spares. Suppose deleting bridges in \(F\) leaves a nonsingleton
block \(B\). Each incidence leaving \(B\) leads to a different contact
on \(P\), directly or down a disjoint bridge branch. A branch without
a contact would give a bridge of \(K\). There are at least two such
incidences, since \(K\) is 2-connected. Each uses a distinct bivalent
of \(B\). Every other bivalent in \(B\) is an original spare, different
from the spare leaves already counted. Thus \(B\) has at most
\(m+2-(m-2)=4\) bivalents. Two actual entrance vertices can be used as
roots. Their paths lift by fixing the two disjoint approaches to \(P\),
contradicting induction.

Thus \(F\) is a tree. It cannot be a singleton since each vertex has
at most one contact. Every leaf needs a contact, so is a spare. There
are at most two such leaves. Hence \(F\) is a path with both spares at
its ends, and every vertex of \(F\) has a contact. Adjacent vertices
give \(h=3\), so their contact gap is three. Three consecutive vertices
would have extreme contacts at gap six since the three contacts are
distinct. Their ear length four contradicts minimality of \(P\).
Only one two-vertex component could remain, using both spares. Every
site on \(P\) would then need an off-path contact, forcing \(P\) to have
just two sites, incompatible with gap three. No off-path component is
also impossible because \(P\) is induced and \(K\) is 2-connected.
This proves the lemma.

## 2. A prescribed root with the second port movable

Let \(B\) be simple and 2-connected with a set \(D\) of at least
three bivalents and all other sites cubic. Suppose every nonempty
set avoiding \(D\) has boundary at least three in \(B\). Fix
\(u\in D\). There are two signed comparisons summing to two, each
comparison between simple paths from \(u\) to one other port. The
other port need not be the same in the two comparisons.

Add an apex \(z\) adjacent to \(D\). A cut viewed from its side
excluding \(z\) has at least three edges. This follows from the
boundary assumption for port-free sets, bridgelessness plus one
apex edge for proper sets meeting \(D\), and \(|D|\ge3\) for all of
\(B\). The augmented graph is 3-connected. A separator containing
\(z\) is impossible by 2-connectivity of \(B\). Any other separator
of at most two vertices has degree sum at most six, so would need
exactly two cubic vertices and two components of cut three. Adding
one separator vertex to the component receiving at least two of
its edges gives a cut at most two.

Take a shortest path \(P\) from another port \(x\) to \(u\), oriented
toward \(u\), and close it through \(z\). Some component \(U\) is
outside this cycle because \(P\) is induced and \(x\) has degree two
in \(B\). Its contacts on the cycle number at least three. If \(z\)
is not a contact, choose a middle contact \(b\) along \(P\). Use a
three-fan from a neighbor \(w\in U\) to the cycle, stopping at first
contacts. Force one arm to be \(wb\) by replacing the arm ending at
\(b\), or any arm if none ends there. As in §1 reroute one of the
remaining arms if necessary to straddle \(b\). The same three ears
give the two comparisons, both with root \(u\).

If \(z\) is a contact, choose \(b\) to be the **first** contact of \(U\)
along \(P\). Again force \(wb\), then force another arm to end at \(z\)
if needed by the first-meeting reroute through \(U\). The third arm
ends at \(c\) strictly after \(b\), so the terminal \(u\) remains fixed.
Write \(A\) for the arm length to \(c\), \(d=|P[b,c]|\), and \(v\)
for the last vertex before \(z\) on its arm. It is a port outside \(P\)
and may be \(w\). Replacing \(P[b,c]\) through \(w\) gives the change
\(1+A-d\). For the \(v\)-\(u\) comparison start with the common arm
from \(v\) back to \(w\), then use the arm to \(c\) or the edge to \(b\)
and finish along \(P\). This gives \(1+d-A\). Both paths are simple,
and the sum is two.

## 3. A pair of disjoint passages

Under the hypotheses of paired_shore.md the set of attainable totals is
adjustable. In particular the choices may reverse the matching of the
two rails. Here is the argument using the same local geometry but
without the external fixed-pair or movable-root lemmas.

Choose a minimum pair of disjoint rails \(P,Q\) from the left pair to
the right pair, using Menger's theorem. Orient them left to right.
Suppose their menu is not adjustable. Any two distinct totals must
differ by at least three. The same-rail ear and opposite-order rung
tests of paired_shore.md now have the following form.

* An ear of length \(h\) joining two sites on the same rail at gap
  \(d\) has \(d\le h\) and \(h-d\) is an attainable increment.
  Moreover \(d+h\notin\{4,8\}\).
* For two disjoint rungs, let \(h\) be their total length and \(d\)
  the sum of the two rail gaps. Then \(d+h\notin\{4,8\}\). In opposite
  order, exchanging the pairing through the two rungs gives disjoint
  paths and an attainable increment \(h-d\ge0\).

These are separate alternative linkages. Consequently **any two**
increments from these tests, including zero, must be equal or differ
by at least three. The rail sites each have one spare incidence and
there are no chords of one rail. No outside vertex contacts a rail
twice, since \(h=2\) would force gap two and a square.

Take a component \(F\) outside the rails and delete all bridges. A
nonsingleton remaining block \(B\) is 2-connected. Each bivalent of
\(B\) supplies one incidence outside \(B\), since every vertex of
\(F\) is cubic in the physical piece. There are at least three by the
boundary condition, since the original ports lie on the rails. Also
every set in \(B\) avoiding its bivalents meets the boundary condition
of §2.

No such block can have three direct contacts on one rail. For three
in order, take a simple path in \(B\) between the outer entrance
vertices passing through the middle one, using 2-connectivity. The
two subpaths and the whole path yield three ears via the three contact
edges, giving the elementary rule of §1. If \(F=B\) there are thus at
most four bivalents. Two meet the same rail. Apply §1 and use their
fixed contact edges for both alternatives. This is impossible.

If \(F\) has a bridge, each side contains contacts to both rails.
Indeed it contains a leaf of the tree of bridgeless blocks. A singleton
leaf needs two rail contacts, one on each. A nonsingleton leaf has
at least two direct contacts. Three on the same rail were excluded.
If it has exactly two and they meet the same rail, §1 applies with
the bridge end as the only remaining bivalent.

Now fix a nonsingleton \(B\) in this tree. Choose a bivalent \(u\)
at a bridge. For any other bivalent \(v\) choose a rail foot on its
branch or use the direct contact. Via the bridge at \(u\) choose a
contact on the same rail. The two approaches are disjoint because
distinct bridge branches are disjoint and direct contacts have no
external branch interiors. All \(u\)-\(v\) paths give rail-ear
replacements with the same additive constant. Apply §2, fixing these
approaches separately in each of its two comparisons. Thus both
differences lift to the global menu even if the two choices of \(v\)
differ. This excludes every cyclic block.

### The trees

As in paired_shore.md, mark a leaf B, a unary vertex by the rail P or Q
it contacts, and a branch X. A singleton component cannot supply three
contacts. Number positions from a leaf along a tree path, setting both
initial rail coordinates to zero. A later contact at position \(i\)
has absolute coordinate at most \(i+2\). For two positions \(i,j\)
with contacts on the same rail, apply the first test at
\(h=|i-j|+2\). Every interval joining a P and Q contact supplies a rung
of that length, including a singleton interval at a leaf. Disjoint
closed intervals satisfy the second test.

The small local calculation in check_chain.py uses the same 64 words
as the paired-shore check. It uses the attainable increments themselves
instead of a modulus. It excludes a leaf followed by any three unary
vertices. Hence a path component has at most two internal vertices,
and a last branch rooted from a leaf has two pendant arms with at most
two unary vertices each. Among the seven path words and 49 branch words
only BB and BXB survive. For transparency, comparing only with zero
would also leave BPXB, BQXB, BXPB, BXQB. Each has both 3 and 4 as
attainable increments, a unit difference.

In BXB the two leaf coordinates are consecutive on each rail. A third
branch leads to a third leaf. Its paths to those two leaves have equal
length but its gaps to their P feet differ by one. The two same-rail
ear increments therefore differ by one. Thus all tree components
are single edges, the case BB. The two feet on either rail of a BB
are at distance three.

### Final permutation

The rail sites now correspond bijectively by direct rungs of length
one and leaf rungs of length two. In an inversion, \(h\le4,\ d\ge2\),
so \(h=d\). Equal rung lengths would give a forbidden four or eight.
Thus every inversion joins unlike costs and its gap sum is three.
The two mates from a BB have the same order on both rails, so their
permutation displacements are equal.

As in paired_shore.md the permutation decomposes into fixed points and
consecutive blocks 231 or 312. Indeed for the first moved position the
place of the smallest remaining value is one or two steps later. Its
inversion with the first position forces their values. If the place
is two steps later, the middle position inverts with it as well. If
one step later, the position carrying the second smallest value inverts
with the first. The gap-sum-three rule fixes the third entry in each case.

In a three-block the noninverting pair is adjacent on both rails and
has equal cost, necessarily two to avoid a square. Its displacement is
\(+1\) for 231 and \(-1\) for 312. In the first three-block the first
such cost-two position has no earlier mate of equal displacement.
A mate three positions later forces the next block to be of the same
type. The second cost-two position of the first block and the first of
the next then have gap two on both rails, an octagon. Thus the
permutation is the identity. A BB pair then forces both intermediate
positions to have cost one by octagon exclusion, giving a square.
Without a BB there is a square at once since the four distinct ports
give at least two positions per rail. This contradiction proves the
signed two-comparison assertion.

## Appendix. A hand check of the short tree words

The finite calculation can be replaced by the following case split.
For contacts on one rail at tree distances 1, 2, 3, 4 the possible
absolute rail gaps by the first test are respectively
\[
              \{3\},\quad\{1\},\quad\{1,2,5\},\quad\{1,3,6\}.
\]
Three consecutive contacts on the same rail are impossible. So are
three contacts on one rail at positions \(0,1,4\). Normalize the first
two coordinates to 0,3. The last coordinate must be 1 by the table,
giving gains 5 and 3. Positions \(0,2,4\) on one rail are also
impossible, since two successive gaps one give overall gap zero or two.

For an initial leaf and three unary positions we need only consider
\(BPQ*\) after interchanging rail names. Reverse both coordinate systems
if needed to make \(P_1=3\). Then \(Q_2=1\), since \(-1\) would give
opposite rungs on intervals \([0]\) and \([1,2]\) with cost 5 and gap
sum 4. If the last letter supplies P, then \(P_3=2\), and the rungs on
\([0]\) and \([2,3]\) give a cycle of length \(5+3=8\). If it supplies
Q, then \(Q_3=-2\), and the opposite rungs on \([0]\) and \([1,3]\)
give cost 6 and gap sum 5. This excludes a leaf followed by three
unary positions. It also excludes \(BPQB\). A path component containing
one unary position or two identical unary positions has three
successive contacts on one rail. Thus only BB remains for paths.

At a last branch X, let \(i\le j\) be the numbers of unary positions
on its two pendant arms, each at most two. Start at the leaf of the
shorter arm.

* \((0,1)\) gives BXPB up to exchanging rails. Normalize \(P_2=1\).
  Then \(P_3=-2\). The magnitude of \(Q_3\) cannot be 1, giving gain
  4 against gain 3, or 2, giving a cycle of length
  \(4+4=8\) on the two leaf rungs. If \(Q_3=5\) the leaf rungs are
  opposite with cost 4 and gap sum 7. If \(Q_3=-5\) the rungs on
  \([0]\) and \([2,3]\) are opposite with cost 5 and gap sum 6.
* \((0,2)\) gives BXPQB. The alternative repeated rail on the final
  arm is excluded by consecutive contacts. Here \(P_2\) gives gain 3,
  so \(|Q_3|\) is 2 or 5, since 1 would give gain 4. A gap of 3 to
  \(Q_4\) now forces \(|Q_4|=1\) by the table, giving gain 5.
* \((1,1)\) is excluded by contacts at \(0,1,4\) on one rail.
* \((1,2)\) starts BPX. Position 4 cannot supply P, so the word must
  be BPXPQB. With \(P_1=3\) we have \(P_3=2\) and \(P_5=1\), since
  3 was used. The gap from positions 1 to 5 is two, forbidden.
* \((2,2)\) starts BPQX. Position 4 could use neither P nor Q by the
  exclusions for \(0,1,4\) and \(0,2,4\).

This leaves just \((0,0)\), the word BXB already excluded above by
the third leaf. All the opposing-order comparisons keep the original
left-right orientations of both rails. The only coordinate normalizations
reverse both at once or exchange the two rail names.
