# A factor two with one further bivalent

Write \(N\) for the [one-defect minimum](detour_margin.md),
allowing infinity. All graphs are finite, undirected and
simple. A dyadic cycle is a simple cycle of length \(2^j\)
for some \(j\ge2\).

**Computer-assisted theorem.** Let \(X\) be 2-connected,
dyadic-free and of order less than \(N\). Use two distinct
terminals \(s,t\) of degree at least two. Require every
other degree to be at least three except possibly one
additional bivalent, called the spare. If \(d,b\) are
the minimum and maximum lengths of simple terminal paths, then
\[
                              b\ge2d .
\]
In particular this applies to any two of three bivalents,
allowing the third one internally. The triangle gives equality.
No upper degree bound is used. This estimate alone does
not assert that path length differences have gcd one.

## The single loss in a private piece

Suppose otherwise. Minimize order and then size among these
2-connected counterexamples, with \(b\le2d-1\).
The [short-path theorem](spare.md) gives \(d\ge8\), since
each listed pair has maximum at least twice its minimum.
The [three-edge theorem](full_third.md) applies to all
ordinary two-terminal subgraphs, meaning connected with
terminal degrees at least two and all other degrees at least
three. In particular a spare exists.

A private two-contact piece has distinct ends, retains all
neighbors at its interior sites and has 2-connected completion
by the end edge, or is a single edge. Its interior omits
\(s,t\). We use proper subgraphs on fewer vertices throughout.
Write \(m,B\) for the minimum and maximum lengths between ends,
and \(\sigma=B-2m+1\). Then
\[
 \sigma=0\ \text{for a bare edge},\qquad
 \sigma\ge2\ \text{with nonempty ordinary interior},\qquad
 \sigma\ge-1\ \text{with the spare inside}.
\]
Indeed all blocks form a chain between the ends, by
the completion hypothesis. With \(k\) nonbridge blocks,
each contributes at least three to \(B-2m\) by
[the ordinary result](full_third.md), except a block
containing the spare off its two chain ends contributes
at least zero by minimality. Each bridge contributes minus
one. There are at most \(k+1\) bridges, plus at most
one more if the spare is the junction of two successive
bridges, which precludes the loss inside a nonbridge.
With ordinary nonempty interior \(k\ge1\). A contact from a
nonempty connected set retaining its neighbors and having
just two external neighbors automatically has the completion
property, by the one-deletion test in \(X\). For ordinary
nonbare contacts we also have \(B\ge14,\ B-m\ge9\)
by [the short bound](spare.md#replay-and-independent-checks)
and [nested spread](disjoint_core.md#a-strict-spread-threshold).

Likewise the [three-contact inequalities](three_port_sums.md)
on a connected set with three external neighbors still hold
with loss at most one if the spare is inside the set. Any
two proper maxima total at least twice any proper minimum
minus one. To check, each comparison involving \(B\) there
uses one two-contact approach. For the comparison \(P+Q\)
the first case uses one approach, the induction case passes
to a smaller set, and the last case uses two pieces with
disjoint interiors, \(R^*\) and the approach to \(v\).
Thus the loss occurs at most once. In this application every
two-contact comparison is on a proper piece. Its interior
omits \(s,t\), and the enclosing interval has at least
three ports in addition to its interior.

## Pruning and the common marks

The graph \(X-\{s,t\}\) is connected. Otherwise each
component sees both terminals, and one ordinary component
already gives maximum at least \(2d+1\).
Apply the [arm pruning](core_detour.md#core-and-arms).
This uses only 2-connectivity, so transfers the marks as
there, keeping every incidence within its actual private
arm. Each arm has 2-connected completion or is an edge.
For the resulting connected core \(K\) and marks \(L,R\)
we have \(|L|,|R|\ge2\). Each component after one
deletion meets both surviving sides. Write \(a_i,\sigma_i\)
for the arm minimum and surplus at \(i\in L\), and
\(b_j,\tau_j\) for those at \(j\in R\).
All simple \(i,j\) lengths \(h\) in \(K\) satisfy
\[
 z_{ij}=d-a_i-b_j,\qquad
 z_{ij}\le h\le 2z_{ij}+1-\sigma_i-\tau_j .             \tag{1}
\]
Indeed concatenate the two shortest arms, or separately
the two longest. At a common mark use \(h=0\).

A common mark \(x\) requires \(z_{xx}\le0\) and
\(\sigma_x+\tau_x\le1\). Its arms cannot both be bare
by distance. Thus one contains the spare and no second
common mark exists. Suppose one arm, say the right, is
bare. For every \(j\in R-x\), we have
\(z_{xj}=z_{xx}+1-b_j\le0\). As a positive path exists,
(1) gives \(z_{xj}=0\), so \(b_j=1\) and
\(h\le2\). The right arm at \(j\) must also be bare
by (1) and the ordinary surplus bound. A two-edge route
would close a square through \(t\). Thus each \(xj\)
is a bridge.
Two such neighbors give a square through \(t\) as well.
With just one \(j\), deleting \(x\) or \(j\) leaves
a connected graph by the surviving-right-mark property.
Thus \(K\) is just the edge, forcing another common mark.

If both arms at \(x\) have interiors then their surpluses
sum to at least one. Take a leaf block of \(K\) whose
interior misses \(x\), where the interior omits the junction
with the rest. It contains both a left and a right interior
mark \(i,j\), necessarily distinct. If \(K\) is a single
block just take such marks off \(x\). The block cannot be
a bridge. A path from \(x\) to its entry site followed
by two-fan routes gives simple paths in both orders
\(x,i,j\) and \(x,j,i\), separately. Their total is at
least \(2z_{ij}+2\) by the last legs. But (1) gives
at most \(2(z_{ix}+z_{xj})+1\le2z_{ij}+1\).

## The interior pair

If \(K\) has a cutvertex, or is 2-connected without
a separating pair different from either whole mark side,
use [fixed selection](fixed_chart.md) and
[complementary charts](chart_ports.md) to obtain two
marks on each side with all four proper types and two
complementary traversals. Proper paths have no further
selected port internally. Write \(p,q\) for the two matching
sums of proper minima, \(A=\min(p,q)\), and \(G\) for
the larger matching sum of unrestricted maxima. Then
\(G\ge2A+\max(p,q)\), since the traversals use one
matching twice and the other once. Each matching sum of
the \(z\)'s is the same number, at most \(A\).
Thus (1) gives
\[
                        \max(p,q)\le2-\Sigma
\]
for the total of the four surpluses.
This is at most three. A selected bare arm on each side
forces their proper minimum to be at least six. Otherwise
two selected arms on some side are nonbare, giving
\(\Sigma\ge1\), impossible since both sums are at least two.

Hence \(K\) is 2-connected with an interior separating
pair. If a side has at least three marks, every mark on
it has degree two in \(K\). Otherwise delete that mark's
arm except the ends. The core and both terminals with
simple links to the remaining marks are 2-connected.
Restoring the remaining arms preserves this property
by their completions. Degrees still suffice, the minimum
cannot decrease, the maximum cannot increase, and order
or at least size drops. Here the spare cannot itself be a
mark since a mark already has two core edges and an arm.

## Budget and ordinary approaches

Use the [maximal chain and listed steps](core_budget.md#the-steps-and-the-numbers),
with an interior pair in the chain. The decomposition
depends only on connectivity and the marks. An approach
to a pair can include its rung or stop before it. Use the
clean minima and maxima \(f_i,F_i\) avoiding the other
site, and unrestricted maxima \(U_i\). Put
\[
\begin{aligned}
 Z&=f_1+f_2,\quad H=F_1+F_2-2Z,\quad
 \Phi=\max U+\min F-2Z,\quad \Psi=U_1+U_2-2Z,\\
 I&=\max(\Phi,H+1),\qquad O=\min(\Phi,\Psi-1).
\end{aligned}
\]
The [physical join](gap_transport.md#verification) at any pair
with pair resources assigned on just one side gives
\[
          O_L+I_R\le-2,\qquad \Psi_L+H_R\le-2 .         \tag{2}
\]
These estimates only use clean with unrestricted paths
across a pair. Each left-right concatenation visits their
joining site once and no other site twice.

An **ordinary approach** takes all steps from its terminal
up to an input to a step, with the spare excluded from
the interiors of all its pieces. It may start with two
raw arms and have no steps at all. If a spare is a boundary
site, only its incidences in each piece matter. Use the
following dichotomy.
\[
 I\ge-1,\qquad
       I\le0\ \Longrightarrow\ H\ge-2,\quad f_i\le4
                                      \quad(i=1,2).       \tag{3}
\]
Also an ordinary approach stopping just after a listed step
has \(O\ge-1\). If \(O\le0\) there, it is just the bare
terminal triangle or the exceptional prefix D described below,
with \(f_i\le3\).

Here are details, to specify the dependencies of this local
test. A private gap gives \(I'\ge O+\sum\sigma\)
by [rail transport](paid_rails.md), using the surplus
of each whole moving rail. Every ordinary listed step
between pairs gives \(O'\ge I\). A rung of length \(h\)
also gives \(O'\ge H+h\), and an ordinary disjoint interval
or active overlap gives
\[
                O'\ge H+2,\qquad \Psi'\ge H+4 .          \tag{4}
\]
Use [ordinary transport](core_budget.md#the-cost-of-one-step)
and the [four-unit matching bound](small_matching.md)
for the disjoint interval. These are local applications.
The cap and ordering conditions follow as in
[the interval proof](disjoint_core.md#the-intervals)
and [the overlap proof](overlap_run.md#geometry-of-an-overlap).
The ordinary interior degrees are present in each application,
and the ordinary two-contact bounds above give the required
spread and surplus, including for discarded components.
No degree assumption is needed on boundary sites in the
entire graph.

A larger ordinary end gives \(O\ge3\) by
[the disjoint](high_large_end.md) and
[shared](high_shared_end.md) estimates. Its prefix is below
\(N\) and the marked degree check was given above.
For two marks the raw arms give \(H=\sum\sigma_i-2\)
and \(\Phi=H\). Either nonbare arm gives \(I\ge1\).
For two bare arms a first disjoint or active interval gives
at least two by [the ordinary positive estimates](ordinary_triangle.md#ordinary-positive-estimates).
A first rung with an ordinary interior costs at least fourteen.
Thus only a unit rung and two bare arms can give a first
step below one. They give \(O=-1\).

After that triangle any moving nonbare rail gives
\(I'\ge1\). One or two moving edges give \(H=-2\)
and \(f_i\le2\), as does no movement. Another ordinary
rung now either closes a square with the triangle or has
length at least fourteen. If the next ordinary step is an
interval with no movement, ignore the rung and use the raw
bare estimate. With one or two moving edges use just the
[local interval estimates](ordinary_triangle.md#ordinary-positive-estimates),
including the [one-move](one_move_chart.md)
and [two-move](two_moves_ordinary.md) cases there. They give
\(O\ge1\) except for D, with \(f_i=3,F_i=5,U_i=7\)
on both sites and inter-site lengths two through seven.
In particular the seven-site active prefix there gives one.
These uses do not invoke the global equality or deletion
comparisons in that file.

At D, a nonbare movement gives \(I'\ge2\). With just
zero, one or two moving edges, \(H\ge-2\) and
\(f_i\le4\). For one edge the moving clean maximum is
at least six and the stationary one at least seven, and
for two edges both are at least eight. Any subsequent
ordinary step gives at least two by
[the local departure tests](ordinary_triangle.md#leaving-either-weak-prefix).
This proves (3) by composition.

## Transport across an interval containing the spare

In an active or disjoint interval allowing the spare in
its interior, one still has
\[
              O'\ge I-1,\qquad \Psi'\ge H+3 .            \tag{5}
\]
For the active case use [the through-routes](active_overlap.md).
In its notation \(M,N\ge D+2\) by the same two-fans.
The argument proving \(M+Q,N+P\ge2D+2\) gives at
least \(2D+1\) here. Indeed a two-contact moving
component supplies \(2D-2\) and the continuation and
proper return each add at least two. In the recursive
three-contact case the two extensions add two to the
weakened sum. In the final comparison the initial and
final pieces have disjoint interiors, so the total
loss is at most one. Also
\(\min(B,Q)+\min(B,P)\ge2D-1\) by the weakened
three-contact sums and \(B\ge D\).
The [same extensions](active_overlap.md#consequence-for-transport)
give \(\Phi'\ge\Phi-1,\ \Psi'\ge\Phi+1,\ \Phi'\ge H+1\)
and \(\Psi'\ge H+4\), as required.

For the disjoint interval use \(A,G\) as above. The
two matching sums of proper minima cannot both equal
two, by square exclusion. Thus \(G\ge2A+3\), giving
\(\Psi'\ge H+3\) by extending clean prefixes separately.
The [prescribed-input comparison](unprotected_input.md)
holds with right side \(2A\). Indeed assuming the
left side at most \(2A-1\) gives \(R_{ad}\le u-1\)
there, hence \(u-r\ge1\). Its trimmed-chain argument
through the sum \(R_{ac}+M_{bd}\) then gives at least
\(2A\), since \(1+T-2k\ge-1\).
This uses no strict variation of a contact.
Prescribe the input attaining \(\max U\), and separately
in reverse the output attaining \(\min F'\). These give
\(\Psi'\ge\Phi,\ \Phi'\ge H\), respectively, using
an unrestricted prefix with the route avoiding the other
input in the first case, and two clean prefixes in the
second. In either case \(Z'\le Z+A\).

For \(\Phi'\ge\Phi-1\) we need the one-loss version
of the [matching alternative](unprotected_matching.md).
We give the changes to that proof in detail. Retain all
its local notation, in particular \(u\) is a length,
\(B\) is the larger matching sum of proper maxima,
\(M\) is the largest unrestricted length and
\(\ell\) the smallest proper maximum. Assume
\(M+\ell,B\le2A-2\).

* In [the short-type argument](unprotected_matching.md#the-short-type-and-its-attachments),
  both \(p,r\) are at least \(\ell+2+|u+q-p-r|\).
  The two-contact substitution at \(d\) gives at least
  \(r-\ell-1\) extra edges instead of \(r-\ell\),
  still contradicting \(M+\ell\le2A-2\). The same
  applies to a component meeting just \(b,d\).
* For [disjoint approaches](unprotected_matching.md#when-the-two-approaches-are-disjoint)
  in inequality (3) there, \(P+Q\ge2q-1\) gives
  \(s_v+t_v\le2u-2\delta-3\). For an internal
  attachment with approach length \(h\), this time
  \(Q\le q-h-\delta-2\) and
  \(P\ge q+h+\delta+1\). The same strict conclusion
  \(L_{bc}>A\) follows, and likewise on reflection.
  For attachments at both ends one has
  \(\ell\ge2u-2\), so \(s_v+t_v\le1\), impossible
  for \(u\ge2\) and also for \(u=1\) by
  \(\delta\ge0\). With just one end attachment the
  estimate \(\delta\ge l-2\) in the multiblock case
  suffices since \(2u-l+2>2u-2l+1\).
* In [the single block](unprotected_matching.md#the-single-block-and-one-mixed-component)
  the restrictions on the marked sites and the forced
  order \(v,d,b\) are unchanged. In the
  [bypass comparison](unprotected_matching.md#a-comparison-when-a-marked-part-attaches-at-one-site)
  the bypass and three-contact piece have disjoint
  interiors. Thus \(2M\ge2(p+r+u+q)-2\ell-2\),
  impossible. In [the clean approach case](unprotected_matching.md#a-clean-approach)
  one gets \(X_0+Y_0\ge2u\) minus at most one if
  the spare is in that component, by the same disjointness
  as for the three-contact lemma. The mixed component
  \(W\) is separate, so
  \(X_0+Y_0+P+Q\ge2u+2q-1\). When every approach
  is marked, use the weakened bypass comparison.
* In [the remaining case](unprotected_matching.md#no-component-meeting-all-three)
  a marked component again uses the weakened bypass.
  The summed bounds on \(X_0,Y_0,P,Q\) suffice when
  \(x+y\ge u+1\), since the two short-block contacts
  and \(W\) have disjoint interiors. Thus
  \(x+y=u\ge2,\ \ell\ge2u-2\). In the final
  two-contact variation at \(d\), the bypass and
  contacts have disjoint interiors. We obtain
  \[
            M\ge2u-2+r+q+k_1+k_2-2 .
  \]
  Since \(M+\ell\le2A-2\), the same upper bound
  \(k_1+k_2\le p-\ell-u+2\) follows. Apply this and
  its reflection as before. The concluding estimate uses
  just \(X_0+Y_0\ge x+y\) and \(2\ell-4\ge0\),
  giving \(B\ge2q+2u\).

These changes exhaust the comparisons using full internal
degrees there. Therefore \(\max(M+\ell,B)\ge2A-1\).
The [two extensions](transition.md#the-quantity-to-carry)
give \(\Phi'\ge\Phi-1\). This finishes (5).

## A larger end containing the spare

Allow the spare in the first region or one of the arms of
a side of at least three marks. With pair resources omitted
at its first separating pair, the output satisfies
\[
        O\ge-2,\quad \Psi\ge0,\qquad
        \Psi=0\ \Longrightarrow\ \min_i f_i\le3.         \tag{6}
\]
If both exits are marked, a component with a further
mark gives an inter-exit path of length \(h\ge2\).
The two arms give \(\Psi\ge2h-2+\sum\sigma_i\ge1\)
and \(\Phi\ge h-2+\sum\sigma_i\ge-1\), using
the opposite arm and path for each unrestricted maximum.

If just \(a\) is marked and \(w\) is unmarked, use
[the two block paths](high_shared_end.md#one-marked-exit).
The proof of (1) there needs only the unique neighbor
in this region at \(a\), by its core degree two, and
the first-pair condition. The estimates (2) there still
hold with the actual surpluses, including the link
surplus \(\lambda\).
At most one of the arm surpluses
\(\sigma_a,\sigma_i\) and \(\lambda\) can be negative,
and it is at least minus one. Also
\(\lambda<0\) requires \(q\ge2\).
Thus \(U_w+F_a\ge2Z\) and \(U_w+F_w\ge2Z-1\).
Equality \(\Psi=0\) would require
\(\sigma_a+\sigma_i+\lambda=-1\). If \(a\)'s arm
is not bare, it then has surplus minus one, and \(i\)'s
is bare. As in that proof, \(U_a\ge f_w+2\) and
\(U_w\ge2a_a+2q+r+\sigma_a+\lambda\), giving
\(\Psi\ge q+1+\sigma_a+\lambda\ge1\) since
\(f_w\le1+q+r\). Thus \(\Psi=0\) implies \(f_a=1\).

For a disjoint first pair use the notation of
[the larger-end proof](high_large_end.md). The matching
comparison gives
\[
 \Psi\ge \sigma_c+\sigma_d-2+\max(p,q)\ge0 .
\]
Indeed \(\max(p,q)\ge3\) by square exclusion. At equality
one selected arm is bare, the other has surplus minus
one, and every proper minimum is at most two, giving
both \(f_i\le3\).

To show \(\Phi\ge-2\), suppose \(\Phi\le-3\) and
use \(x\) minimizing \(F\). In equations (1),(2) of
[the clean comparison](high_large_end.md#clean-inequalities)
the constant four becomes minus one. For distinct marks
\(c,d\), let \(S=\sigma_c+\sigma_d\ge-1\),
\(z_i=f_x-a_i,\ p_i=f_w-a_i\), and \(S_i\)
the maximum \(x,i\) length avoiding \(w\).
A traversal \(x,d,w,c\) gives \(S_d\le z_c-1-S\).
A traversal \(w,c,x,d\) with first channel at least
\(p_c+e'\) gives \(S_c\le p_d-1-S-e'\).
Indeed these follow by adding the opposite long arm
to each traversal and comparing to \(F_x\) using the
other arm. No unselected mark is excluded internally.

Use the same [trimmed graph and leaf routes](weighted_first.md#branches-after-removing-the-other-exit).
If it is one block, the selected charts and a fan give
\(S_d\ge z_c+1\), impossible. If two leaves miss \(x\)
in their interiors, arbitrary marks \(c,d\) in those
interiors give both orders \(x,d,w,c\) and \(x,c,w,d\).
Since \(S_i\ge z_i\), we get \(S=-1,\ a_c=a_d\).
But one arm is then bare and the other has minimum
at least two. In the remaining two-leaf case use the
[exit-leaf construction](weighted_first.md#the-chosen-exit-inside-a-leaf)
with \(x,d\) in one leaf and \(c\) in the other.
It supplies both \(x,d,w,c\) and \(w,c,x,d\), with
\[
       S_c\ge t+1+p_c-k,\qquad e'\ge T-k
\]
for \(t\ge2\) and a contact with minimum \(k\)
and maximum \(T=2k-1+\lambda\). Hence
\[
       a_c-a_d\le-1-S,\quad
       a_d-a_c\le-1-S-t-\lambda .
\]
Their sum is impossible since \(S+\lambda\ge-1\).
This completes (6).

## Joining at the location of the spare

Classify the spare by the chain decomposition, using the
interior of each **whole** rail for a private gap. If
the spare is the endpoint of pieces only, all pieces are
ordinary for the estimates. Every join below is at an
actual separating pair, permitting an approach with only
raw arms. In particular (3) applies even when the inputs
or outputs themselves are marks.

* At a larger end use (6). The opposite ordinary approach
  must have \(I\le0\) by (2), so \(H\ge-2\) and
  both minima at most four by (3). Now \(\Psi=0\)
  at the larger end by (2), giving \(d\le3+4\).
* Inside an active or disjoint interval use (5). If
  either incoming ordinary approach has \(I\ge1\),
  propagate it across the interval, giving \(O'\ge0\),
  impossible against the opposite \(I\ge-1\).
  Otherwise both \(H\)'s are at least minus two,
  so (5) gives \(\Psi'\ge1\), again contradicting (2).
* For an extra component of a pair, the longest rung
  has length at least two even if there is also an edge.
  Its \(O'\ge\max(I,H+2)\) contradicts (2) on using
  (3) at both inputs.
* For a private gap use the two ordinary approaches
  stopping just after its adjacent listed steps. Its
  total rail surplus is at least minus one, and the
  [rail comparisons](paid_rails.md) still give
  \(I'\ge O+\sum\sigma\). In the one-moving case
  the numerical check \(2B-2m\ge\sigma\) holds
  since \(B\ge1\). Thus (2) gives
  \(O_L+O_R+\sum\sigma\le-2\). Both \(O\)'s are
  between minus one and zero, so all four minima
  are at most three by (3) and its output assertion.
  The other rail cannot be ordinary nonbare, since that
  would make the surplus sum positive. Hence \(d\le3+1+3\)
  via that rail, allowing it to be stationary.

It remains to handle the spare in an arm at a two-mark
side. The two raw arms have \(H=\sum\sigma_i-2\ge-3\).
With no rung at the mark pair the next step is an ordinary
active or disjoint interval, since a private first movement
would [disconnect the core](core_budget.md#the-steps-and-the-numbers).
Thus \(O'\ge-1,\ \Psi'\ge1\) by (4).
Against the ordinary opposite approach either \(I\ge1\)
or \(H\ge-2\), impossible by (2).
With a rung, \(O'\ge H+1\ge-2\). The opposite ordinary
approach therefore has \(I\le0\) and both minima at
most four. Neither arm at this mark pair can be bare by
\(d\ge8\). Thus the ordinary arm has surplus at least
two, giving \(H\ge-1,\ O'\ge0\), impossible.

Finally if all pieces are ordinary, any active or disjoint
interval works in the second case above. Any larger end
would also suffice in the first case. With just rungs
there are at least two listed steps, by disjointness of
the two extreme pairs. Apply the gap argument to any
intervening gap, now with total surplus nonnegative.
Both outputs must be minus one and both rails bare or
stationary, again impossible by distance.

This exhausts the possibilities and proves the theorem.
The proof is a written argument using the linked
computer-assisted results. It does not determine whether
\(N\) is finite.

## Connected graphs and three exterior incidences

In fact the same inequality holds when \(X\) is **connected**
with the same degrees and order, and then the differences
of its simple terminal lengths have gcd one.

To see this use the chain of blocks from \(s\) to \(t\).
Any component off the chain has just one attachment and must
contain the spare. Otherwise keep the component with its
attachment, deleting the attachment again if a leaf.
This gives a graph of order below \(N\) with at most
one bivalent, impossible. Thus at most one component is off
the chain. In the chain, all nonterminal sites have degree
at least three except possibly one bivalent, either the
spare itself or the single attachment. The only possible
terminal leaf is an attachment. In particular there is at
most one terminal leaf, and if present the remaining chain
has no nonterminal bivalent.

Let the chain have \(k\) nonbridge blocks. There is at
least one since a chain of bridges has two terminal leaves.
It has at most \(k\) bridges, since it normally starts and
ends with nonbridge blocks and no two successive bridges are
possible, and at most one exception can occur to those rules.
Each nonbridge block with its two chain ends gives maximum
minus twice minimum at least three by [the ordinary
bound](full_third.md), except possibly one which has a
third bivalent and gives at least zero by the theorem above.
If the exception occurs there are at most \(k-1\) bridges,
since no terminal is a leaf and consecutive bridges are then
impossible. Thus even with that exception the sum of the
margins is at least \(3(k-1)-(k-1)\). Independent
choices in successive blocks concatenate to simple paths,
so this proves the connected assertion on lengths.

Every such nonbridge block has two or three bivalents, by
its order. It cannot be bipartite. With two same-color
bivalents add the edge, creating only odd cycles and leaving
at most one bivalent. With just two bivalents in opposite
parts, identify them and drop a possible loop. They have
no common neighbor and the new degree is at least two.
Again every new cycle is odd, opening to a path between
the old bivalents, contrary to the order bound. Thus the
[three-port gcd proof](three_port_gcd.md) applies in
each nonbridge block. Fixing all choices except in one
such block proves the assertion for the whole chain.

In particular let a connected dyadic-free site of order
below \(N\) have three exterior incidences, counted with
multiplicity, in an ambient graph of minimum degree three.
For every pair of distinct sockets, take the entire internal
simple path menu. With three distinct sockets the connected
result applies directly. With sockets \(x,x,y\), the site
has degree at least two at \(y\) and at least one at \(x\).
If \(x\) is a leaf with neighbor \(v\), then \(v\ne y\).
Indeed for \(v=y\) delete \(x\), then also \(y\)
if it becomes a leaf, leaving a nonempty graph with at
most one bivalent. Otherwise delete only \(x\). This gives
an ordinary site at \(v,y\), so restoring the leaf costs
only one in the three-edge margin and preserves the gcd.
If \(x\) is not a leaf, apply the connected argument
without deletion. Consequently [the menu condition](menu_switches.md)
holds at every turn whenever the largest internal socket
path has length at most \(2W\). All incidences may also
share one socket, when there is no distinct pair to check.
