# Paying for failed folds and repeated forward separators

30 December 2026 UTC. These are simultaneous estimates for
[the common cut](common_prefix_cut.md#4-simultaneous-wings-at-every-remote-component).
No chosen power is asserted to avoid a forward site
which it actually uses.

## 1. Setup and failure count

Keep one selected wing per actual rail start x after
the common cut H. Its connected open part U has
neighbors only x,v and labels H, with both x and v
present and H seen. All its true internal and
incident slots are kept. It has an inactive x,v
menu in the sense of the common-cut proof. Write
\(h=|H|\) and let \(L=1+\lceil\log_2(2m)\rceil\)
so that \(O(L)\) powers suffice for physical paths.
The terms in the estimates allow h zero, when
there is no such wing.

Separate the simultaneous list into at most two
parts by using different colors for two wings in
the same two-contact component. For larger
components the open sets are disjoint, nonadjacent,
and no forward v can be internal to another U by
[the common-cut geometry](common_prefix_cut.md#4-simultaneous-wings-at-every-remote-component).
If v is on A then its component has two contacts.
We check one color at a time.

The number of failed individual folds into a common
apex z at H is
\[
                           O((h+1)L^2).                       \tag{1}
\]
Take the endpoint cover Z of size \(O((h+1)L)\)
from the matching of failures in the cited proof.
Pay for the records whose x is in Z immediately by
the distinctness of the x's. On every remaining
failure \(v\in Z\). In this U merge H **and v**
together, retaining x. The apex degree with
multiplicity is at least three since the original
failure had at least two H incidences, and there
is also an incidence to v. A duplicate gives a
two-edge physical opening between two different
members of \(H\cup Z\). Otherwise the only possible
low site is x; prune it if a leaf, leaving at
most one bivalent, and force a dyadic by the
one-defect comparison. All such tests have the
original strict order slack. In the different
regions the open supports of these witnesses
are disjoint outside \(H\cup Z\). Every forced
dyadic opens to a genuine power path between
distinct actual labels. Fixed-power projection
and the \(O(L)\) prices give (1).

## 2. How often an unavoidable forward visit can recur

When the H apex degree is at most two, the inactive
through core is a path of at most three steps by
[the initial comparison](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label).
The forward site is then a leaf: every incidence
from v into U lies on a through passage, since U
is connected. An x-to-apex path need not visit v.
The special unary shift case still requires the
separate second-rank argument.

For the other successful folds the apex degree
is at least three, so neither x nor v can have
degree above two in the fold. If either did,
pruning a possible other leaf would already
contradict the one-defect minimum. When a power
from x visits v, the latter must have two
incidences. For each such wing choose independently
a **reverse** power from v to H, by identifying
v with the common apex, pruning x if necessary.
This power may visit x. The two choices are
not asserted to coexist.

In a component with at least three surviving A
contacts, consider all records at one v. If
two reverse powers are equal, their actual
paths through v give a dyadic or a power opening
between different H labels. This is true even
when one or both visit their own initial x.
The selected v's are off the rail, and no other
v or rail start of these records occurs inside
the chosen paths. Taking one pair per v with
a duplicated reverse power therefore bounds the
number of such v by \(O(hL)\). Now add all these
v to the projected label set. Use the individual
reverse powers to the **old** H labels. Every
one of them is proper in this new projection,
with private open parts. Thus there were only
\(O((1+h)L^2)\) records at these v in all.
After that loss the reverse powers at any
one v are pairwise distinct. In particular
each v now obstructs at most \(O(L)\) records.

For completeness the same argument applies to
two-contact components sharing an A site v,
provided one first two-colors the roles of
terminals to keep all chosen x's different
from every shared v in the subfamily tested.
Another direct check is that an additional
visit to a true A site v is treated separately
as a rail visit, not as an open intersection.
For arbitrary repeated-target incidences, one
can always color the graph of x,v relations
on A with three colors when x is used once:
orient each such edge out of x, giving outdegree
at most one, and peel vertices of degree at most
two. Use a fixed ordered pair of distinct colors.
This separates the actual x and v sets inside
each of at most six tests, and changes the total
estimate only by an absolute factor.

Thus a bounded number of tests, with
\(O((1+h)L^2)\) total lost records, reduces the
open overlaps of chosen powers to multiplicity
\(O(L)\) at each shared forward v and pairs
of possibly overlapping opposite requests within
a two-contact component. This is enough for
fixed-cost thinning in a superpolylogarithmically
dense **relative** count where a logarithmic
loss is affordable. It is not in itself
near-total simultaneous service.


## 3. A congruence test for bounded local overlaps

This is a local implication, independent of any claim that
the different windows can be operated simultaneously.
Suppose a window of the original maximizing passage P
has all its through lengths congruent modulo a power
of two \(q\ge16\). Suppose in addition that every
two wings at stations of this window sharing v and
requiring a visit to v, when used **as far as v only**,
give a permitted alternative whose length is also
congruent in this comparison. This extra premise
can be imposed by including such two-wing substitutions
in the local menu used to compute the gcd. It does
not follow merely by omitting the wings.

At a station i let \(c_i\le q/4\) be its power-arm
price, and let \(b_i<c_i\) be the positive price
of its prefix to v. Shared v is here **off** P.
For \(i<j\) sharing v we have
\[
                             j-i\equiv b_i+b_j\pmod q .        \tag{2}
\]
Consequently no three such stations have that v in
one window, since subtracting the two adjacent
congruences from the outer one would give
\(q\mid2b_{\rm middle}\). Thus open conflicts inside
the window due to a common v form a matching.

Suppose both appear on a cycle of length \(B\ge q\)
in a placement test, and a cycle arc between them
has their P distance, allowing exact subpath
replacements. The unordered placement pairs
\(\{i'+c_i,i'-c_i+q\},\{j'+c_j,j'-c_j+q\}\)
in cyclic coordinates modulo B cannot be equal.
Indeed equality with signs preserved gives
\(2(c_i-c_j)=0\bmod B\), thus \(c_i=c_j\)
and then the same cyclic position, impossible.
Exchanged signs give both directed distances
equal to \(q-c_i-c_j\), since this is positive
and less than B. That distance is at least \(q/2\)
and below q. Equation (2) gives a positive
residue **below** \(q/2\), a contradiction.
At \(q=8\) a price at most two cannot have
passed v at all, since the route to v requires
at least two steps and it must still reach H.

For the first-band cycle used in
[the virtual-piece test](virtual_piece.md) the
required arc property can be imposed. Start with
the entry link of the given maximizing passage
in the opened rigid skeleton, and choose any
different entry link. In the first band approach
the portion of that passage in this band from
the other entry neighbor, stopping at first hit.
Use this approach backwards and the old passage
up to the hit for the rest of the band path in
the test cycle. All selected links on the cycle
now form one initial subpath of the given passage.
For two parallel alternatives only the one used
by the original passage can carry virtual marks.
Thus these applications of the placement
argument use exactly the indicated arc property,
with no assertion about unrelated cycles.

One can control the cost of adding (2) to sparse
disjoint window **counts**. Suppose only one
common assignment of wings is used at distinct P
starts. After the loss in §2 each relevant v is
shared by \(O(L)\) of their selected arms. A
chosen list of pair substitutions, one per
window, can be thinned at a factor \(O(L)\)
to avoid common v across windows. If a single
candidate traversal uses many such prefixes,
the factor is at most \(O(JL)\) on windows of
J sites. This observation pays for tests on a
positive fraction of subpower windows against
a fixed power saving. It need not pay for
retaining all the marks in a global placement
argument.
