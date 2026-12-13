# Interpolating with local changes along a long path

Use the finite graphs, deletions and hypotheses of
[the fixed-parity mesh theorem](path_mesh.md). In particular
the ambient order is \(n\), and \(H\) is obtained by deleting
\(o(n)\) sites and edges. Paths and cycles are simple and lengths
count edges. We give a criterion for filling the mesh exactly.
It applies with any bounded number of protected vertices and
edges of the path, with fixed endpoints. No order or direction
is prescribed for the protected items.

For instance, delete an edge of the original graph and take
its two ends as the terminals. A target \(D-1\) gives a cycle of
length \(D\) through that edge. The criterion below concerns
targets linear in the ambient order.

## The changes in the limit

Mark a directed path \(P\) of linear length. Use the marked
uniform-root limit off \(o(n)\) sites as in
[the mesh construction](path_mesh.md#path-order-and-the-limit),
including the ends of deleted edges and all initially deleted
sites in the excluded set. Keep vertex and edge membership
in the path. We can omit the directions when testing changes.
The path in the limit consists of disjoint double rays,
called lines, in the component of the root. Other sites
need not lie on the lines.

A local change takes finitely many vertex-disjoint finite
sections of the lines, each with distinct ends, and supplies
alternative vertex-disjoint paths, **joining each prescribed
pair of ends**. These paths use no line site outside the
original sections. Take the signed difference of the two
total lengths, new minus old. Allow sections on different
lines. A single section suffices for many applications.
Use the finite physical graph of the limit component for each
witness, never the extra common apex. In particular each
witness has finite support consisting of the old and new
paths. The ambient component may be infinite.

Let \(A\) be the deterministic set of nonzero signed differences
for which such a witness exists with positive probability.
Set
\[
                   d=\gcd\{|a|: a\in A\},
\]
using zero for the empty set. The gcd is taken across the
whole limiting law, even if the changes occur in different
components of the law.

For each finite subset of \(A\) there are linearly many
independent copies of **each** of its changes in the finite
paths, simultaneously, with bounded support order. Indeed
each occurrence can be certified with positive root probability
inside some fixed-radius ball, by countability. Bound also the
order of a ball of twice the radius, increasing the radius
and bound for the finite list. There are linearly many such
centers in the approximants for each change. Greedily taking
a sufficiently small fixed fraction for each gives disjoint
balls, since each selected center excludes only boundedly
many others. The witnesses avoid deleted sites and know
the full path membership of all their sites. They transfer
to the paths in \(H\). Omit any supports meeting the bounded
list of protected sites or ends of protected edges.
The pairing condition is what permits all choices at once,
irrespective of the order of the sections.

The same copies, with only \(o(n)\) discarded, still work on
**any** path with the same ends and edge symmetric difference
\(o(n)\) from \(P\). Discard every support meeting an endpoint
of any changed edge. On the rest all the original sections
are intact, though possibly reversed or encountered in a
different order. All prescribed pairings still work and no
new internal site interferes with the path. The discarded
count is sublinear by disjointness.

## Exact interpolation

Let \(t\) be an integer target of a prescribed parity, with
\(t\ge\delta n\) for fixed \(\delta>0\). Suppose lengths of that
parity occur at least \(t+u_n\), with \(u_n\to\infty\), subject
to the same prescriptions. Suppose \(t\) is missing.

Then there are paths \(P^+, P^-\) of the prescribed parity
with lengths above and below \(t\), respectively, such that
\[
 \begin{split}
  |P^+|-t&\longrightarrow\infty,\qquad
                t-|P^-|\longrightarrow\infty,\\
  |P^+|-|P^-|&=o(n),\qquad
  |E(P^+)\mathbin\triangle E(P^-)|=o(n).
 \end{split}
\]
Here \(|P|\) counts edges. For **every** subsequential limit
on \(P^+\) as above, the following are necessary.

* Either \(d=0\), or \(d>2\).
* If \(A\) contains a negative change, no modification of
  \(P^+\) by a bounded number of edge edits can give length
  \(t\bmod d\) along a further subsequence. If \(A\) contains
  a positive change the same holds for \(P^-\). These edits
  need only give a simple path meeting the prescriptions.
  They can permute sections, need not preserve parity, and
  need not act on any of the local witnesses.
* More generally the same obstruction holds even for
  \(o(n)\) edits on the indicated side if the edited length
  stays on that side of \(t\) at a distance tending to infinity.

Thus to prove exact coverage it suffices to obtain one
recurring nonzero local change and a way to attain the one
required residue on the appropriate side. Obtaining local
gcd one or two suffices on its own.

**Proof.** The [strengthening](path_mesh.md#strengthening)
provides a positive even shortening by at most \(\rho_n n\)
with at most \(\rho_n n\) edge edits for any path of length
at least \(\delta n/2\), where \(\rho_n\to0\). Uniformity follows
by taking a contrary sequence of paths. Choose integers
\(T\to\infty\) so slowly that \(T\le u_n\) and \(T\rho_n\to0\).
Take \(P^+\) shortest among feasible paths of the chosen parity
and length at least \(t+T\). One shortening falls below
\(t+T\), and at most \(2T+1\) more put us below \(t-T\).
Stop at first crossing of the latter threshold for \(P^-\).
Every required shortening starts above \(\delta n/2\).
This proves all the estimates.

Take a finite list of changes generating \(d>0\), including
a negative change \(-h\) if we work above \(t\), or a positive
one \(h\) below it. Start on that side, with a path of the
required residue as in the assertion being contradicted.
Its distance from \(t\) tends to infinity and is \(o(n)\).
Modulo \(h\), the signed list generates all multiples of
\(d\). Each such residue is a sum of a bounded number of
list entries with nonnegative multiplicities, since the
group is finite. Use this many copies to put the remaining
distance in \(h\mathbb Z\). It still has the required sign.
Use \(o(n)\) copies of the selected change of magnitude \(h\)
to attain \(t\) exactly. The copies are available by the
preceding packing, also after the allowed edits. This is a
contradiction. For \(d=1,2\) no initial edits are required
on either side, and some sign is available. This proves
the criterion.

## The line event cannot have marks

Here is a restriction on the possible limits that does
not require a missing target. For **any** directed paths
of linear length, almost surely a component containing
a line has no mark for adjacency to the deleted set of
the marked limit construction. It is either a double
chain of finite blocks or a one-ended infinite 2-connected
graph of minimum degree at least three.

We use [the block dichotomy](unique_block.md) and
[the two-ended exclusion](spacing_mean.md), whose local
comparisons are licensed as in the mesh proof. It remains
to exclude the marked event. In that event let \(B\)
be the unique one-ended infinite 2-connected block.
All lines are in \(B\) since the private attached groups
are finite and attached at single sites. Write \(z\) for
the common apex used only here. Adjoining it at the marks
creates no dyadic. Let \(g\) be the gcd of changes on
**arbitrary** double rays of \(B\) as in
[the marked one-end argument](one_end_marks.md).
These changes can ignore all the other lines. This is
different from the finite interpolation test, where other
lines must be respected.

Suppose first \(g=0\). The
[exact exhaustion](one_end_marks.md#other-possible-costs)
gives at most two disjoint rays to this end, hence just one
line. It is geodesic. Any shortcut between two of its sites
would contain an ear shorter than the corresponding section,
by summing index distances over the successive visits to the
line. Such an ear gives a nonzero double-ray change.
A single geodesic line is impossible in this one-ended
law. Indeed assign every site to its nearest line site with
iid continuous priorities breaking ties. Under rooting on the
line the cell sizes have finite mean by mass transport, and
the law is stationary under the successor along the line,
also by mass transport. Thus the radii \(r_i\) of the cells at
integer positions \(i\) are \(o(|i|)\) in both directions by
summability of the tails. Edges between cells satisfy
\(|i-j|\le r_i+r_j+1\). Removing finitely many central cells
therefore separates the opposite tails, a contradiction.

Suppose \(g>0\). Take a change of magnitude \(h>0\) with
\(\nu_2(h)=\nu_2(g)\), and take the
[power arm](one_end_marks.md#other-possible-costs)
of length \(c\) from some double ray to \(z\) with
\(2^{\nu_2(h)}\mid 2c\). The arm may use the private groups,
and otherwise misses its double ray. It need not occur on
the double ray giving \(h\).

Both witnesses can be installed separately along **any**
chosen line, allowing use of other lines. Here are the
details of this transfer. Take the finite patch of the
two interchangeable sections giving \(h\), or a finite
section carrying the arm, with the sites of its arm in
\(B\). Include a site of the chosen line and make the
patch connected inside \(B\). Extend the original two
disjoint escape tails through their last visits to this
enlargement and one step farther, adding those segments
to the patch. Both original passages extend in the same
way, or the arm is retained off the extended passage.
The remaining tails avoid the patch after their starts.

By the [finite puncture argument](universal_turns.md#intervals-collars-and-cycles)
the complement of the patch in \(B\) has an infinite
2-connected block with finite complement in \(B\).
Trim the two tails at their distinct first hits there.
Inside that block take a finite 2-connected subgraph
containing the two hits and all neighbors there of the
finite complement. Together with the complement this
gives a finite region whose boundary sites are all in
that subgraph. From any two distinct boundary sites,
two disjoint paths there reach the two hits in some
pairing. They may be trivial. Following the trimmed
tails back to the patch gives the desired options
between the boundary sites. Apply this to the first
and last visits of the chosen line to the region.
They are distinct, since the region includes an interior
site of the line. The new options replace the entire
section between the visits. The arm misses the two
exterior tails as well, since its sites of \(B\) are
inside the patch, and the private groups are off the line.

Conditional on a line root the law is stationary along
its directed line. Any fixed witness type that occurs
somewhere along this line occurs with positive asymptotic
frequency almost surely on that event. Indeed by the
ergodic theorem zero conditional frequency gives zero
probability of an occurrence at any given index on that
invariant event. Use countably many choices of \(h,c\)
and support radius, measuring radius in the locally
finite graph without \(z\). The support includes the
entire replaced line section. We can find one armed
replacement followed by a disjoint change of magnitude
\(h\) farther along this line, since the latter recurs
with bounded radius. The combined support, including the intervening line
section, fits in
some finite radius \(R\) from the first site of the armed
section. For each fixed \(R,h,c\) retain centers of
minimum iid priority among such centers within graph
distance \(2R+1\), choosing witnesses by further labels.
The selected supports are disjoint except at \(z\).

For clarity this thinning can be done on a
positive-probability event. For some fixed parameters
the root is such a center with positive probability,
by stationarity and countability. Selection conditional
on being a center has positive probability by local
finiteness. Hence there is positive probability of a
positive forward frequency of selected centers by
stationarity of the decorated law. This suffices since
we are excluding a positive-probability marked line
event.

In a long initial line section use these replacements,
taking the armed passage each time and the shorter option
of its following change. The resulting path is simple.
The arms meet it only at their respective bases and have
disjoint interiors. Record the positions of the bases in
order. There are linearly many, of linear span at most,
since all fixed witness orders may be bounded in the
choice of type. Equivalently one may require a bound on
the support order along with \(R\) in the preceding
countable selection. Retain a most frequent position
residue modulo \(h\). Write the retained positions as
\(F_i\), translating the first to zero. Between bases
\(i<j\) there are at least \(j-i\) independent changes
of size \(h\). Closing through \(z\) gives simple cycles
of all lengths
\[
               F_j-F_i+2c+h u,\qquad 0\le u\le j-i.
\]
Dyadics congruent to \(2c\bmod h\) occur infinitely often
by the divisibility above and periodicity modulo the odd
part of \(h\), since \(c\) is a power of two. The
[integer selection lemma](discrete_scales.md#integer-selection-lemma)
now forces a dyadic. This proves the restriction.

## What remains for interpolation

Under the missing-target hypothesis, almost surely every
component containing a line is unmarked and has **at least
two lines**, in a single one-ended 2-connected block.

Indeed a double chain has just one line, traversing
each finite nonbridge block from contact to contact.
There is such a block since consecutive bridges are
impossible. Its passage lengths have difference gcd one
by the path test. The finite block with full degrees away
from its two contacts transfers back by the absence of
marks. Thus these changes relative to the used passage
give gcd one. In a one-ended unmarked block take the
[small-step patch](universal_turns.md#a-small-step-despite-finite-traps),
which needs only 2-connectivity, one end and minimum degree
three for existence. The construction uses a peripheral
cycle in a 3-connected graph, or a minimal finite trap
behind two sites, and gives two options differing by one
or two with two disjoint escapes. Apply the same finite
puncture argument to a line. If it is the only line,
both options are legitimate local replacements. Their
differences relative to the original section differ by
one or two, forcing the gcd to divide two. In each use,
positive probability of such a component suffices, by
countability of the finite witnesses. This contradicts
the interpolation criterion.

With multiple lines the puncture construction may touch
other lines and so need not yield replacements with the
required pairings. The criterion does not assert that
this last possibility is excluded.
