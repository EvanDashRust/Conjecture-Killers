# A clean-piece test with virtual marks on just the chosen rail

30 December 2026 UTC. This is a conditional replacement for
the high two-part argument of
[the direct powers lemma](direct_window_powers.md#1-a-clean-piece).
It does not require a whole restored degree at the sites of
the given through rail. In particular its virtual spokes are
used as actual path choices only. The hypotheses about
short powers and their joint support after rethreading
are material. Merely having a private prefix with one
additional low terminal does not supply all the hypotheses.

## 1. Assumptions and conclusion

Let F be a simple bare through network with two distinct
poles, a unit edge or 2-connected on adjoining their edge.
Let P be a through path. Every through length agrees
modulo a power of two \(q\ge8\). Use the rooted
[series, parallel and rigid decomposition](clean_strands.md#decomposition-and-clean-pieces).

* At each bare interior bivalent on P we are given
  a path to z of price a power at most \(q/4\),
  internally off all of F. It need not restore any
  other station's degree. These are the virtual
  positions, and one may include any ordinary
  bivalent of P in this list.
* The bivalents outside P carry genuine whole
  restorations to z. Their stars and comparisons
  satisfy [the power-service test](large_gcd_service.md#data-and-conclusion)
  on every expansion disjoint from P in its
  interior, with no one-lead restriction. Their
  chosen bivalent powers and the spare powers on
  unused sides in those expansions can all be
  taken at most \(q/4\). Make the same assumption
  for the spare powers from an unselected parallel
  alternative with just one incidence at each
  pole. These spare powers begin at either pole
  separately and miss the other pole. Each such
  option exists without any price bound by the
  unused-side test cited below.
* The powers are private outside z and their own
  supports. Equivalently for the proof one can
  impose dyadic avoidance for each individual
  placement test on the real bare path or cycle,
  with all compared arms ending at the one folded
  vertex. It suffices that any comparison of two
  independent arms is legal, without claiming
  independence within a conflicting pair from a
  single unused alternative.
* For \(q\ge16\) one may also allow a matching of
  conflicts among virtual positions, disjoint from
  the genuine unused-side arms. In each **cyclic**
  placement involving both members require that
  their two unordered pairs of residues do not
  coincide. This holds, for example, at circular
  separation less than \(q/2\). No such extra
  condition is needed on an open path.

Under these hypotheses F is exact, with through length
at most \(4q+10\), say. No degree assumption at a pole
of a selected expansion containing virtual marks is
being inferred. Merely applying the pole degree test
to that expansion would be invalid.

## 2. Choices and occupancy

Use the two placements \(i+c_i,\ i-c_i+q\) for a
power arm at position i on a path, or reduce them
modulo b on a cycle of length \(b\ge q\).
As in [the placement test](armed_slots.md#two-placement-bounds)
independent stations cannot conflict. An individual
station has two distinct placements. A paired
resource still gives at least three of four
placements provided its unordered pairs do not
coincide. On a path the sums \(2i+q\) distinguish
the two positions. On a cycle the same observation
works at separation below \(q/2\). Thus each
position in a possible conflict can be valued
at \(3/2\), even when its partner might later
have an assignment outside the present subpiece.

Work upwards through **exact** expansions, beginning
at the deepest ones. Exact expansions have no rigid
node by the [interior-weight lemma](interior_weights.md)
over the integers. Every parallel decision has
common length l at least three, and \(l\ne4\),
by simplicity and the bare cycle tests.
Only one immediate child can be the one followed
by P. Every other child is genuine on its open
interior. An unselected child of length three
is a literal path. Indeed a parallel node cannot
have another parallel child, and an interior
parallel factor inside a nontrivial series would
cost at least three before the rest of the series.

The following construction applies while every parallel
length under consideration is below \(q/2\); we check
this ordering in §3. Follow the given P at a parallel
decision whenever an unused alternative has terminal
degrees one at both ends. If P does not visit that
expansion, fix any such choice in the genuine
network. The unused side then gives a low power
at each endpoint by hypothesis. Indeed it has at
least two restored bivalents and deleting the far
leaf then merging the near pole with z gives the
standard [spare comparison](large_gcd_service.md#assigning-the-arms).
Those two endpoint choices may conflict, but they
are at distance \(l<q/2\). At an internal site
offered more than one arm retain just one.


If no such alternative exists to leave unused,
**traverse** a genuine alternative with a pole
of degree at least two, and take no spare at
either end of this decision from its discarded
children. Such an alternative exists: if an
unused side with one incidence at each end
were available we would have used the preceding
rule. Stop the present recursion within the
chosen genuine alternative. Use its own exact
full-interior service, including its separate
internal parallel choices. Call this a stopped
piece of length l. It has \(l\ge5\).

Inside a stopped piece every one of the \(l-1\)
internal positions has an arm. The only losses
can be one per conflicting pair at distinct
poles of an unused branch. Their intervals are
laminar and each has length at least three.
If there is even one such pair, an innermost
one has two internal positions not in any
pair. There are therefore at most
\(\lfloor(l-3)/2\rfloor\) pairs, giving at
least \(3l/2-1/2\) placements in total. At
\(l=5\) we can in fact use \(2(l-1)\).
To check it, a stopped alternative is a series
whose initial or final factor is parallel,
as its corresponding end has two incidences.
At length five that end factor has length
three. It leaves only two other steps
and no possible pair of **interior** endpoints
outside it, nor any inside it.
At length six we use only the preceding bound,
rounded to nine. When both outside poles of
the stopped piece are internal positions still
uncharged, we may add **at least one** for the
pole incident to its end parallel factor. The
unused internal branch there supplies a power
at this pole, and it conflicts at most with
the offer at the other end of that factor.
Charge the previously counted interior together
with this additional pole, gaining at least
one placement even if a new conflict occurs.


All internal sites outside the closed stopped
pieces have power offers. This follows just
as in exact service: an interior position
with a missed incidence is a pole of a
traversed parallel decision, since series
omits no child. Without a missed incidence
it is an original bivalent. Different
selected positions go to different unused
open sides unless they are the two poles of
one decision. All changes inside stopped
pieces substitute at their exact length, so
the coordinates and the original virtual
choices used elsewhere are preserved.

For a passage of length n call the guaranteed
number of interior placements minus n its
excess. We shall need these bounds, additive
over distinct expansions on a cycle if one
does not count shared endpoints:
\[
 \begin{array}{ll}
    E(n)\ge -1 &\text{always},\\
    E(n)>1     &n\ge q/2,\\
    E(n)>2     &n\ge q.
 \end{array}                                                     \tag{1}
\]
If \(q=8\) there is no stopped piece since
all parallel lengths in use are then three.
Every interior site has two full placements.
The only possible conflicts come from poles
at separation three. Both such prices are
at least two since they go through an
interior bivalent, hence they both equal two.
Their same-sign images cannot collide and
the opposite-sign distance four is impossible
at separation three on a cycle of length at
least eight. Thus \(E(n)\ge n-2\), proving (1).

For \(q\ge16\), outside r stopped pieces the
remaining edge intervals with positive lengths
\(b_1,\ldots,b_k\) have \(k\le r+1\).
Those intervals earn \(3(b_i-1)/2\) each
without their endpoints. The stopped pieces
earn their own interior bounds, each at least
its length plus three. If \(r=0\), the
bound \(3(n-1)/2\) proves (1) for \(n\ge2\),
and a unit link has excess minus one. If
\(r\ge2\) the total excess is at least
\(3r-k\ge2r-1\ge3\).
For \(r=1\) with stopped length l we have
\[
         E(n)\ \ge\
        \max(3,l/2-1/2)+(n-l)/2-3,                              \tag{2}
\]
and save \(3/2\) in this bound per missing
positive flank. This is at least minus one
always and exceeds two at \(n\ge16\). For
\(n\ge8\) it exceeds one except possibly
at \((n,l)=(8,6),(9,7)\) with two single-edge
flanks: at n ten or greater the bound gives
at least \(3/2\), and for l five it already
gives \(3/2\) at n eight. In both exceptional
cases with two single-edge flanks use the extra
end-factor offer just proved. This proves
(1) for \(q\ge16\).


## 3. No variable occurrence

First justify the parallel bound. A genuine unvisited
expansion with all powers at most \(q/4\) is exact
by [armed slots](armed_slots.md) and the
[case eight](nonbare_path.md#what-a-varying-slot-must-offer),
including the indicated one-incidence convention.
Its parallel lengths are below \(q/2\) by the same
proof. In a selected exact occurrence take a deepest
parallel decision of length at least \(q/2\) if one
exists. Cycle the chosen alternative with any unused
alternative, counting only their internal positions.
Both sides can use §2 since their strictly internal
parallel decisions already meet the bound. This
contradicts (1) on a cycle of length at least q with
positive total excess. Thus the parallel bound holds
whenever the current occurrence is exact.

A deepest varying occurrence would be parallel
or rigid with exact children. It cannot be an
unvisited genuine expansion. In parallel two
unequal child lengths differ by at least q.
Thus (1) gives strictly positive excess on the
cycle of those two children. In a rigid occurrence
use the first band cycle of
[the direct power calculation](direct_window_powers.md#1-a-clean-piece).
Each internal link has length at least \(q/2\)
and pays strictly more than one excess.
Two of them suffice against both entry links.
One of length at least q suffices alone. With
a single internal link of length \(q/2\), one
entry is longer than \(q/2\) by the direct
versus indirect prefix congruence. Again (1)
gives a contradiction. No other use of the
terminal degrees of the selected branches is
made.

Finally on the exact path of length n the §2
count is at least \(5(n-1)/4\). Each stopped
piece of length l contributes at least
\(5(l+1)/4\), using its separate bounds at
five and six, and the other positive intervals
contribute \(5(b_i-1)/4\). Compare with the
capacity of an interval of length at most
\(n+q+1\) to obtain the stated bound.

The assumptions here do not by themselves
resolve a window with an unbounded power at
an omitted arm, a repeated unspecified v, or
a virtual mark of large power having no bill.
In particular the conditional spare hypothesis
for an unselected genuine branch may need a
separate argument if its final decoration
can only exit at a newly cut label.


The [arithmetic checks](check_virtual_piece.py) and
[receipt](check_virtual_piece.txt) test the doubled
scores of stopped pieces through aggregate length 449
and the [shared-site residue condition](wing_load.md#3-a-congruence-test-for-bounded-local-overlaps).
The end-pole credit is needed at both six and seven
in the coarse score estimate. These finite checks do
not assert the virtual hypothesis in a physical graph.
