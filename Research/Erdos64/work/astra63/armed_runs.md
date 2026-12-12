# Bounding a run of nodes with one hole

Use the reduced SPQR tree and the clean-link hypotheses of
[armed slots](armed_slots.md), with \(g=4L\), \(L\ge4\) a power
of two, and \(h=g/2\). The terminal paths have a common residue
modulo \(g\). In a run, every node has one retained child, called
its hole, and introduces no exceptional vertex. All other links
are clean. The arms end at the same external vertex \(z\), with
disjoint resources in separate links. The whole decorated graph
is assumed to have no simple dyadic cycle, including at the hub.

**Claim.** Such a run has at most \(16g+51\) nodes. The proof does
not require clean links to have length below \(g\), or that an
unused clean link can supply an arm at a prescribed pole.

## Clean links and flanks

Write \(D\) for the excess of a chosen clean route, twice its
number of private internal arms minus its length. We use the
following lower bounds, also for any nonempty series flank between
the hole and an outer pole. Its internal junctions are clean by
the run assumption. A missing flank has length and excess zero.

* A bare edge has \(D=-1\), a two-edge link has \(D=0\), and
  a link of length at least three has \(D\ge1\), hence \(D\ge2\)
  at even length.
* Length greater than \(h+1\) gives \(D\ge2\), and length at least
  \(g-4\) gives \(D\ge3\).

Indeed use the [series count](armed_slots.md#induction-through-series-and-parallel-nodes).
An initial clean parallel node has length less than \(h\). For a
series node of \(k\) parallel links and \(a\) bare links, \(k=0\)
gives excess equal to length minus two. For \(k\ge2,\ a>0\)
the count gives \(D\ge2k-1\). If \(a=0,\ k\ge2\), mark all
\(k-1\) junctions by unused alternatives in the preceding parallel
links, giving \(D\ge k+2(k-1)\). For \(k=1\) the count gives
\(D\ge3-a+2\max(0,a-2)\), so \(D\le1\) requires \(a\le2\),
and \(D\le2\) requires \(a\le3\). The parallel link has length
at most \(h-1\) and \(h+2<g-4\). These inequalities prove the
assertions by taking the indicated markings.

An unused nonbare clean link can supply a private arm from **at
least one** of its poles, avoiding the other. If a pole has degree
one in the link, take the arm from the opposite pole by the
[spare-arm argument](armed_slots.md#boundary-degrees-and-spare-arms).
Otherwise an initial parallel node, or the first parallel child
at the start of its series decomposition, supplies an arm through
one alternative, which has degree one at both ends. Indeed a series
decomposition starting with a bare edge has first pole of degree
one. A two-edge link permits either choice.

We use the cycle placement bound also for several arms at a common
site, whenever their interiors are private. Equal lengths at the
same site give a dyadic cycle, or a duplicated edge for length one.
Different lengths at that site give distinct same-side placements,
and the cross-placement distance \(g-r_i-r_j\) lies strictly
between zero and the cycle length for lengths at least \(g\).
Thus the [cycle injection and its parity refinement](armed_slots.md#two-placement-bounds)
still give excess at most zero, and at most \(-2\) for a cycle of
length \(2\bmod4\). No link below supplies two spare arms at once.

## The form of a rigid entry

We need only the \(K_4\) conclusion of the
[band count](armed_rigid_bands.md#counting-all-bands).
Here is the check allowing clean lengths above \(g\). A clean
internal band link has length \(w\) a positive multiple of \(h\)
by the [interior-weight lemma](interior_weights.md), hence excess
at least two. Such links form a forest by the cycle bound.
In a tree of this forest an original terminal cannot have two
clean contacts. At tree distance at least two their cycle has
length at least \(g\) and excess at least \(4-2>0\). At distance
one the two terminal-link lengths differ by \(w\) modulo \(g\),
by comparing direct access with access over the link and taking
a common continuation avoiding the other contact and the original
terminal. This continuation exists in the 3-connected local
skeleton. For \(w=h\) one terminal link then exceeds \(h\), giving
a cycle longer than \(g\) of positive excess. For \(w\ge g\)
the same contradiction holds unless both terminal links are bare.
In that case \(g\mid w\), so the cycle has length \(2\bmod4\)
and excess at least zero, also impossible.

For a band of \(n\ge2\) internal vertices let its forest have
\(t\ge1\) trees. Write \(i,b\) for the numbers of holes internal
to the band and incident to an original terminal there, respectively.
With \(c\) contracted terminals the degree sum gives
\[
       3n\le 2(n-t+i)+(2-c)t+b+2c .
\]
Each end band in a multiband node would require a hole counted
by \(i+b\), impossible with just one hole. A single band has
\(2\le n\le2i+b\), forcing \(n=2,i=1\). The skeleton is \(K_4\)
with the hole opposite its parent edge.

## Three uses of each entry

List only the nonseries nodes, called entries, in order from
outside inward. There are \(m\) entries. An intervening S has
two flanks of total length \(r_i>0\) and total excess \(F_i\).
If absent put \(r_i=F_i=0\). Two consecutive P entries require
an S. Denote the outer and hole residues of entry \(i\) by
\(u_i,v_i\). Then
\[
                    v_i\equiv r_i+u_{i+1}\pmod g .
\]
For each entry choose three separate realizations.

* A through connection from the outer poles to the two hole
  poles, by two disjoint strands, has excess \(T_i\). A strand
  may be a single vertex.
* An inner closure joining the two hole poles outside the hole
  has excess \(A_i\).
* An outer closure joining the two outer poles without entering
  the hole has excess \(B_i\) and length congruent to \(u_i\).

These counts may include spare arms at the ends when those ends
are on the indicated strands or closure. Different realizations
of the same entry are never used together.

**P.** Select one clean bypass of length \(p\), ignoring any
additional ones. Then \(u=v\equiv p\). Both closures use that
bypass, with \(A=B=D_p\). The through strands are singletons.
Set \(T=0\) for \(p=1\) and \(T=2\) otherwise by using one
spare arm from the omitted bypass.

**R.** Let the four links form a two-by-two array, rows indexed
by outer poles and columns by hole poles. The difference of
lengths in either row is congruent to \(v\) up to sign, and
\(2v=0\) by comparing terminal paths. Thus \(v=0\) or \(h\).
Use one diagonal for the two through strands. Each omitted
nonbare link can supply an arm since both of its ends are on
the strands. Take the better diagonal, counting both internal
excesses and two for each omitted nonbare link.

The following are the only bounds needed for R.

1. \(T\ge1\). Equality requires one row of bare edges and
   one row of lengths two, so \(v=0,\ u=3\).
2. \(A\ge-2,\ B\ge0\). If \(T=1\), take \(A\ge2\).
3. If \(u\in\{0,g-1,g-2,g-3\}\), then \(B\ge2,\ T\ge4\).
4. If \(T\le2,\ v=h\), then \(u\in\{2,h+2\}\).

To verify 1, four bare edges make a square. With one nonbare
link its length is \(1\bmod g\) by the opposite bare row, so
its excess is at least three. Use the diagonal containing it.
With at least three nonbare links the two diagonal scores sum to
at least \(3\cdot2-1=5\). With two nonbare links of lengths at
least three the same sum is at least \(2\cdot3-2=4\).
If one of the two has length two, it cannot share a row with a
bare edge since \(v=0\) or \(h\). Thus its companion is in the
same row and has length \(2\bmod g\). A length above two again
gives \(T\ge2\).

For 2, a row joins the hole poles and a column joins the outer
poles. Any row gives \(A\ge-2\). In the case \(T=1\) use the
bare row and mark each hole pole through its omitted two-edge
link. For \(B\) any column of total length at least four has
nonnegative excess. If both columns are shorter, their lengths
are equal by congruence. Two lengths two make a square. For two
lengths three, the two-edge links are in the same row, so use
the omitted one to mark its outer pole.

For 3, each column has total length at least \(g-3\), since each
link has positive length and the column totals are \(u\bmod g\).
Each column contributes internal excess at least two. Indeed
if a link has length one or two its companion in the column has
length at least \(g-5\). For length one the companion has length
at least \(g-4\) and excess at least three. For length two the
companion has length greater than \(h+1\) and excess at least two.
Two longer links suffice by themselves. Each column also has a
nonbare link. Thus the sum of the two through scores is at least
\(2+2+2\cdot2=8\). Finally for 4, \(v=h\) forces a nonbare
link in each row and \(T\le2\) allows just two nonbare links.
Each then has residue \(h+1\), giving the stated column residues.

## The cycle between two entries

For \(i<j\), use the inner closure of entry \(i\), all intervening
flanks and through strands, and the outer closure of \(j\). This
is one physical simple cycle. The two connecting strands stay
disjoint, even if they exchange order, and a zero flank only
identifies consecutive corresponding poles. The closing paths
have private interiors relative to the connecting strands.
In particular a P entry's inner closure shares only its ends with
its hole. The R inner closure uses one outer pole but no vertex
inside its hole. The arms used by the different entries are
private. The excess obtained is at least
\[
     A_i+F_i+\sum_{i<k<j} Q_k+B_j,\qquad Q_k=T_k+F_k.
\]
Its length is at least \(j-i\). Indeed a step between two P
entries uses at least one flank edge, and each other step can be
charged to an adjacent R. Each such R contributes at least two
edges even when used for closure. When entry \(i\) is P the
cycle length is congruent to \(2p_i\) modulo \(g\), by substitution
through its hole.

## No negative contribution in the interior

Always \(F_i\ge-2\). The value \(-2\) requires two bare flanks
and \(r_i=2\). The value \(-1\) requires one bare flank and
one empty or two-edge flank, giving \(r_i=1\) or \(3\).
We prove \(Q_i\ge0\) for \(i<m\).

For R the only possible failure has \(T_i=1,\ r_i=2\), so
\(u_{i+1}=g-2\). The two-entry cycle has length at least \(g\)
and excess at least \(2-2+2>0\), since the next outer closure
contributes at least two whether P or R.

For P only a bare bypass can fail. Then \(u_{i+1}\equiv1-r_i\)
with \(1\le r_i\le3\). Its positive outer closure length is at
least \(g+1-r_i\). The two-entry cycle has length at least \(g+2\)
and residue two modulo four, so
\[
                      -1+F_i+B_{i+1}\le-2 .
\]
But \(B_{i+1}\ge2\) by bound 3 for R, and \(B_{i+1}\ge3\)
for P by the clean-link estimate at length at least \(g-4\).
Since \(F_i\ge-2\), this is impossible.

## Counting entries

Assume \(m\ge g+2\). The cycle from first to last, with
\(A_1\ge-2,\ F_1\ge-2,\ B_m\ge-1\), gives
\[
                          \sum_{i=2}^{m-1} Q_i\le5 .
\]
Call P entries with \(p\ge3\) large. Two large P entries of
the same parity at distance at least \(g\) in this middle list
would give a cycle of excess at least
\(D_{p_i}+D_{p_j}-2\), because \(Q_i\ge0,\ T_i=2\).
For even bypasses this is positive. For odd bypasses it is
nonnegative and the cycle has length two modulo four. Thus
there are at most \(2g\) large P entries in the middle list.

Remove from this list the large P entries and those with
\(Q_i>0\), retaining the breaks. Every remaining consecutive
run has at most three entries.

* A P of length one with \(Q_i=0\) needs \(F_i=0\). The flanks
  are then empty or of length two, or one is bare and the
  other has excess one. Thus \(r_i\le h+2<g-1\). It cannot lead
  to another P of length one or two, since consecutive P entries
  require a positive flank sum and the residue would require
  \(r_i=0\) or \(-1\bmod g\).
* A P of length two with \(Q_i=0\) has \(r_i=2\), giving next
  residue zero, impossible for a remaining entry by bound 3.
* An R with \(Q_i=0\) has \(T_i=1\) or \(2\).
  In the first case \(v_i=0\) and \(r_i=1\) or \(3\).
  In the second \(r_i=2\). When \(v_i=0\) all possible next
  residues are among \(g-1,g-2,g-3\), impossible for a
  remaining entry by bound 3. When \(v_i=h\) the next residue
  is \(h-2\). Such a remaining entry would have to be R with
  hole residue zero by bound 4, so it has no further successor
  in this run.

There are at most \(2g+5\) removals and \(2g+6\) runs. Thus
\(m-2\le 2g+5+3(2g+6)\), giving \(m\le8g+25\). Reinstating
the S nodes gives at most \(2m+1\le16g+51\) nodes in all.
