# An exact two-contact core at an arbitrary cut

30 December 2026 UTC. Written argument extending [the bare-core rounds](bare_rounds.md).
The input concerns only the graph outside the cut. The proof uses
an actual path in each nontrivial core class. It allows the two
ends of an unused branch to obtain offers that are incompatible
with one another.

## Statement

Let \(G\) be a finite simple 2-connected dyadic-free graph of order
\(n\le N\), with \(N\) the [one-defect minimum](terminal_comparison.md).
Let \(H_0\) be a nonempty set of \(h_0\) actual sites containing
all bivalents. Suppose \(G-H_0\) has no cycle of length in \([L,K]\),
where \(L\ge4\) and \(K\ge CL^a\) for sufficiently large absolute
constants. Use the [short-class incidence 2-core](healthy_core.md)
of \(G-H_0\), retaining each surviving class whole. Assume every
nonsingleton surviving class has exactly two core ports, and all
simple paths within that class between those ports have the same
length. There is no condition on nonsingleton classes outside the
core. Then, increasing the constants if necessary,
\[
                         n\le 2^{C L^a}h_0.                   \tag{1}
\]
In particular no degree or neighborhood size at \(H_0\) enters the
bound. The argument does not classify a core class with three ports
or a variable two-port transit.

Write \(P=L^2\). At each cut \(H\supseteq H_0\) put \(X=G-H\),
let \(I\) be the current class and real-site incidence 2-core and
let \(Y\) be the union of the full physical classes in \(I\).
Classes are defined in \(X\) at the same threshold \(L\) throughout.
A nonsingleton class is 2-connected, has circumference below \(L\)
and all its simple paths have length at most \(P\). Two such
classes meet at most once. The components of \(X-V(Y)\) incident
with \(Y\) hang at individual sites and consist of trees of short
classes. Including the attachment site gives circumference below
\(L\). These facts and the fact that every long cycle in \(X\) is
mixed and lies in \(Y\) are the [incidence facts](polynomial_band.md#1-the-incidence-graph)
and [core description](absolute_polynomial_band.md#2-the-physical-core-and-its-monotonicity).
In particular a hanging component sees \(H\), since otherwise its
attachment would cut off the component in \(G\).

## 1. Keeping the same passages through all deletions

We enlarge the cut only by current **core ports**. Under such a
deletion, every later surviving class was previously a surviving
class and remains **unchanged**. To see this, take a cyclically
nonbacktracking closed incidence walk through the later center.
Such a walk exists also at bridges. Project it by
[core ancestry](core_ancestry.md) to an earlier walk traversing the
ancestor class through two distinct earlier core ports that were
not deleted. The ancestor had exactly two such ports, including
for a bare edge. Since every old core port belonging to that
class was incident with its center in \(I\), none of its sites has
been deleted. The class survives intact, with both ports. Two later
surviving classes meeting at a real site already met there as earlier
surviving classes, so later core ports are earlier core ports.

In each initial core class choose one simple passage between its
two ports, including the edge for a bare class. For the current
cut let \(F\) be the union of the chosen passages in all surviving
classes. These graphs decrease by inclusion. Every class contributes
one edge incidence to each of its ports in \(F\). Its open passage
meets no other surviving class. Hence \(F\) has minimum degree at
least two when nonempty, and sites of degree at least three are
core ports. Every cycle of \(F\) is mixed, so its girth exceeds \(K\).

Importantly we measure \(u=|V(F)|\), even if this is much smaller
than \(|V(Y)|\). Every long cycle of \(X\) changes classes at a core
port, and all those ports belong to \(F\). Thus the
[physical order estimate at a cut](polynomial_cut.md#6-from-priced-components-to-arbitrary-path-families)
applies with \(H\cup V(F)\) in the original \(G\). For some absolute
\(B=C_1 L^{C_1}9^L\), at every stage
\[
                         u\ge n/B-|H|.                       \tag{2}
\]

## 2. One preliminary deletion for failed class folds

At the initial cut, for each nonsingleton core class \(D\) and each
bivalent in \(D\) other than its two ports, choose a direct edge
to \(H_0\) or one full hanging component with all its incidences
to its base and \(H_0\). Such a site is bivalent in the real core
and full in \(G\). These decorations are private off their bases
and \(H_0\). Test the whole class with these decorations, folding
every encountered label end to one vertex \(z\). Omit \(z\) if
there are no labels. The order is strictly below \(N\), because
there is another surviving class with a site outside \(D\). Indeed
both ports have another surviving incidence and two classes share
at most one site.

If the fold is not simple or not dyadic-free it gives a path of
power length at least two between **distinct** actual labels of
\(H_0\), with open interior in the tested support. The opening
may use one or both ports. Take a maximal set of failed classes
with disjoint port pairs, of size \(j\). Their tested supports
are disjoint off \(H_0\), since any site shared by core classes is
a core port.

Here is the price argument accounting for possible port visits.
Temporarily enlarge \(H_0\) by all \(2j\) selected ports. After
removing these ports, each selected class interior together with
all hanging components at its interior sites, including unused
components, is a union of components of the complement. Each has
circumference below \(L\). Indeed no interior site has another
core incidence, and no hanging part can join two sites. Split the
chosen openings at every visited port, keeping a one-edge fragment
fixed. The remaining at most \(3j\) fragments have disjoint open
interiors and distinct ends per fragment in the enlarged cut.
Apply [simultaneous local path pricing](local_path_cut.md#1-statement-for-paths)
and concatenate at the same ports, which no alternative can visit
internally. For original prices \(r_i\) we obtain simultaneous
intervals \([a_i,b_i]\) on the original label pairs, with supports
private off \(H_0\), satisfying
\[
            \sum_i (2a_i-b_i+\eta r_i)_+
                          \le C_2 L^{C_2}(h_0+j).             \tag{3}
\]
The \(O(j)\) fixed edges have been absorbed. Distinct original
openings do not reuse a visited port.

If \(j\ge h_0\), choose \(T=C_3 L^{C_3}\) sufficiently large.
At most \(j/4\) openings with \(r_i>T\) fail to have positive
interval excess \(b_i-2a_i\). The others above \(T\) project to
a forest on **the original \(H_0\)**, since a circuit including a
parallel pair would lift to a cycle interval of positive excess.
It starts at least at four since all openings have nonempty
interiors. The shorter originals cost \(O(h_0\log(2L))\) by
[projection at each power](two_direction.md#two-local-comparisons).
Thus \(j=O(h_0\log(2L))\).

Permanently add the \(2j\) selected ports to \(H_0\), obtaining a
cut \(H_1\). By maximality every failed class loses a port and
cannot survive by §1. All surviving nonsingletons retain their
original successful folds. None of the subsequent port deletions
touches the original hanging interiors or their internal bases in a
surviving class. There is no charge proportional to the degrees of
the deleted ports, and no assertion that the original number of
failed classes itself was small.

## 3. Power offers with only matching conflicts

Work now at any later cut, including \(H_1\), and write \(h=|H|\).
Every bivalent of \(F\) incident only with bare classes can use a
direct \(H\) edge or a private hanging component at the current
cut. For a component, fold its \(H\) ends jointly. Failures cost
\(O(h\log(2L))\) sites by [the three-color comparison](pendant_unit.md#failure-count-including-openings-through-the-base),
since the base is bivalent in \(Y\). At success there is an actual
power arm, allowing one or two. For a nontrivial decoration this
follows by identifying its ends after the successful fold, taking
length two directly for a common neighbor. The merged degree is
at least two and all other sites are full.

We detail the supply on the chosen route of a successful nontrivial
class. Use the recursive parallel description behind
[the two-direction argument](two_direction.md#two-offers-in-one-component).
Every 2-connected block \(D\) visited in the recursion has a fixed
pair of poles \(s,t\), constant through length, and no missing bare
incidences at its nonpoles relative to the original class. It has
at least three internal bivalents by [the two-spare theorem](fixed_two_spare_step.md).
Retain \(D\) with the original decorations of those bivalents. In
the successful fold the apex has degree at least three. All other
nonpoles are full. Thus the two bare pole degrees in \(D\) are
both two, by the comparison below \(N\).

There are two internally disjoint \(s,t\) paths. Neither can be
a single edge, by simplicity and constancy of the price, and their
common length is at least three by square exclusion. There is no
connection between their interiors off \(s,t\), since two crossed
passages would then have total length strictly larger than twice
the common length. The two incidences at each pole therefore give
exactly two branches with private interiors and one incidence at
each end of each branch. Every edge is on a pole passage by
2-connectivity. Each branch is consequently a chain of blocks and
bridges between its poles. Every nonbridge block has constant through
price by substitution, and full inherited bare incidences at its
nonpoles. This proves the recursion, following only the branch used
by the chosen passage at each decision.

At either pole of such a decision take its **unused** branch. It has
at least two incidences into the folded apex from its internal
decorations. For a bare path use its at least two internal bivalents.
Otherwise use the internal bivalents in any nonbridge block of that
branch. Delete the opposite leaf pole and merge the offering pole
with the apex, retaining only the unused branch with its own internal
bivalent decorations. A common neighbor gives price two. Otherwise
the merged degree is at least three and only the former neighbor of
the removed pole can be bivalent. A forced dyadic opens to an actual
power arm from the offering pole, missing the rest of \(F\).

At any remaining internal site of the chosen passage its original
bare bivalence gives its own decoration. Indeed an unused bare
incidence would trace to a first unused branch at a pole. At a
bivalent port of \(F\) incident with a nonsingleton, use a pole
offer from one such class. Retain one offer per served site,
including at a shared pole of consecutive parallel decisions.
Unused branches in distinct decisions have disjoint interiors,
including in nested decisions because further decisions are inside
the chosen branch. Decorations off the current core at bare-only
joints do not meet the retained old decorations at sites of the
surviving classes.

Consequently two arms are private outside \(H\), except possibly
for a matching of pairs that used the same unused branch from its
opposite ends. Those two bases are joined by a path in \(F\) of
length at most \(P\), the chosen transit of their decision. No
simultaneous use of that pair is authorized. Each arm has a prefix
of at most \(P\) edges in a single original class, followed by a
direct unit or one full decoration to its actual final label.

## 4. The degree-mass test

For an absolute polynomial \(W=W(L)\) sufficiently large, if
\(u>0\) and \(d\) bounds the maximum degree in \(F\), we claim
that the following two inequalities cannot hold together:
\[
             dh\le u/W,\qquad K\ge W+2048\log_2(2d).          \tag{4}
\]
Write \(m=|E(F)|\), so \(u\le m\le2u\), the upper bound by strict
smaller order and 2-degeneracy.

Set \(s=16384\) and choose \(P_0\ge P\) a sufficiently large
absolute multiple of \(s+P+L\log(2L)\). An offered power above
\(P_0\) gives, at its prescribed last edge, an interval of excess
at least \(2s\) by [terminal omission](terminal_omission.md#recovering-the-arm-and-prescribing-a-label).
Indeed the final decoration has maximum at least the power minus
\(P\), and the fixed prefix costs at most \(P\). Keep at least half
of these large offers with no two from a matching pair. Their
intervals use the same private supports. By
[the count for long arms](power_mark_entropy.md#omitting-very-long-private-arms)
the original number of large offers is at most
\[
                          2u/8193+2(2s+3)h .
\]
Leave the long offers and the failed sites unmarked. Their total
number \(b\) is at most \(u/512\) by (4), enlarging \(W\).
All marked sites are bivalents and have powers \(p_v\le P_0\).

Take the first dyadic \(D_0>2P_0\), then \(D_j=2^jD_0\) for
\(0\le j<k=60\). Put \(R=2D_{k-1}\), so \(R\le2^{62}P_0\).
Take \(W>R+2P_0\). Use the taboo construction of
[power-mark entropy](power_mark_entropy.md), allowing only
connectors between **nonmatched** marks. At each dyadic price from
four through \(R\), take a maximal family of such openings with
private open interiors, including the actual arms. There are at
most \(2h\) members at a price. Put all \(F\)-sites of their
connector paths into a taboo set \(Z\), and also both possible
mates of each connector's endpoints. Then \(|Z|\le8Rh\). Any
connector missing \(Z\) between nonmatched marks cannot use
either resource of an earlier selected connector at that price.
Hence the prohibition
\[
         p_v+\operatorname{length}(\text{simple path in }F-Z)
                       +p_w\notin\{4,8,\ldots,R\}
\]
holds for every such pair by maximality or, at equal labels, by
the original dyadic exclusion. This also accounts for conflicts
among different selected openings.

Write \(\pi\) for stationary degree mass in \(F\), and let
\[
     \alpha=\pi(\text{marks}),\quad \epsilon=b/m,\quad
     q=(1+\lfloor\log_2 P_0\rfloor)(R+1)\pi(Z).
\]
By (4), \(\pi(Z)\le4R/W\). We may require \(q\le1/4096\).
Use the stationary nonbacktracking walk \((V_i)\) and the event
\(E\) that its window \([-R,0]\) misses \(Z\) and includes a mark
at a time \(i\) with \(i+p_{V_i}=0\). Write \(\delta=\Pr(E)\).
Here is the needed correction to the entropy calculation:
\[
                            \delta\ge 3\alpha/4-q .          \tag{5}
\]
Indeed expected shifted hits on the clean window are at least
\(\alpha-q\). If there are two, the marks must be matched, since
their total with the intervening path equals twice the larger power.
Three hits are impossible. For each matched pair a collision
requires different powers and a prescribed orientation, larger
power first. The path between them has length the difference of
the powers and is unique if it exists, since the girth exceeds
\(2P_0\). In particular a specified directed edge must occur at
one specified time. Its probability is \(1/(2m)\). Each pair
accounts for \(2/m\) of stationary mass since both sites have
degree two. Summing the losses over this matching proves (5).

For every \(D=D_j\) the next step at \(-D\) is forced on conditioning
on \(E\) and a prefix of positive conditional probability. Two
different continuations to shifted marks would give disjoint tails
of lengths \(D-p_v,D-p_w\) from that position, by girth. Their
total is greater than \(P\) and at most \(R\). They cannot join
a matched pair, which already has a path of length at most \(P\)
in \(F\), since two different paths then give a cycle of length
at most \(R+P\). For any other pair the price \(2D\) is forbidden.
The same length argument gives disjointness of \(E\) from its
reflection about time \(-D\), whose mark lies at \(-2D+p_w\).
Consequently the proof of [the shifted-event estimate](power_mark_entropy.md#proof-by-a-shifted-event)
applies unchanged at each forced time. Reversal bounds the
probability of \(E\) and degree two there by
\((\alpha+\epsilon)/2\). Each forced transition at higher degree
costs at least one bit of conditional relative entropy.

For \(\delta>0\) this gives
\[
 \log_2(1/\delta)\ge
   k\left(1-\frac{\alpha+\epsilon}{2\delta}\right)
 \ge k\left(\frac13-\frac{2q/3+\epsilon/2}{\delta}\right).
\]
For \(\delta\ge4q+3\epsilon\) the last bracket is at least \(1/6\).
In all cases including \(\delta=0\), (5) therefore gives
\[
   \alpha\le\tfrac43(2^{-k/6}+5q+3\epsilon),\qquad
   \Phi(F)=m\alpha+b\le
   \tfrac83u(2^{-10}+5/4096)+5u/512=u/64<0.054u .
\]
Here \(\Phi\) is total deficit below degree three. As in
[the bare density test](bare_rounds.md#1-a-density-test-for-the-current-cut),
the [large-girth cycle deletions](explicit_girth.md#deleting-cycles-by-scale)
now give a contradiction. Start at the largest dyadic \(t\le K\),
taking \(W\) large enough that \(t\ge2^{48}\). The second part
of (4) guarantees \(\log_2(2d)\le t/1024\), making the same
error sum negligible. This proves (4).

## 5. Choosing the degree cutoff

Apply the [decreasing harmonic cutoffs](bare_rounds.md#2-achieving-a-small-degree-mass)
to \(F\), starting at \(H_1\). We include the details to make the
scale dependencies explicit. Set
\[
 t_0=\lceil\log_2(4B)\rceil,\quad M=\lceil128W\rceil,\quad
 g=\lceil\log_2(512BW)\rceil,\quad f=t_0(M+g).
\]
Choose \(t_0\) decreasing blocks of \(M\) consecutive exponents,
each exponent at least \(g\), with gaps of at least \(g\) between
blocks and maximum at most \(f\). Thus \(f\) is polynomial in
\(L\). Require \(K\ge W+2048(f+2)\). If
\(|H_1|\ge n2^{-f-g}\), then (1) follows since
\(|H_1|=O(h_0\log(2L))\).

Otherwise, at a current cut put \(S_j=\{v:d_F(v)>2^j\}\).
Over the next block \(\sum_j2^j|S_j|\le8u\) by summing at each
site. Choose \(j\) with \(d|S_j|\le u/(16W)\), \(d=2^j\).
These sites are all core ports. Add them to the cut, recompute
the core and restrict the fixed passages as in §1. The new \(F'\)
has maximum degree at most \(d\).

The total number cut through this step is at most
\(n2^{-f-g}+2n2^{-g}\le n/(4B)\). Prior additions after \(H_1\)
number at most \(2n/(d\,2^g)\). Therefore \(dh\le3n/2^g\le u/(16W)\)
by (2). If \(u'\ge u/2\) we have \(d(h+|S_j|)\le u'/(4W)\),
contradicting (4) on the **new** graph. Hence each stage more
than halves the order of the chosen-passage graph. After \(t_0\)
stages this contradicts (2). This establishes (1).

For comparison with earlier cuts one can take
\(W=O(L^4\log(2L))\). Indeed \(P_0,R=O(L^2)\) and the degree-mass
condition on \(q\) costs \(O(R(R+1)\log(2P_0))\). The site failures
cost only \(O(h\log(2L))\), and the other thresholds in (4) use
absolute constants or \(O(R+P_0)\). The polynomial threshold used
in (3) only enters the count through its logarithm. Since
\(\log(2B)=O(L)\), both \(g,t_0=O(L)\), giving
\(f=O(L^5\log(2L))\). Thus \(K\ge C L^5\log(2L)\) suffices here
and \(\log_2(n/h_0)\le C L^5\log(2L)\) follows.

All exponents and constants are absolute and unevaluated. The
proof uses physical passages in the original host and the earlier
one-defect comparison. It does not bound the number of neighbors
at the cut or the size of a discarded nontrivial class individually.

## Verification boundary

[Independent finite controls](check_exact_rounds.py) and
[receipt](check_exact_rounds.txt) check 13,021 routes on 1,749
recursive binary expansions, including shared poles. Separate
synthetic incidence models test 992 port cuts and all 764 matchings
on eight ordered sites test the additional taboo charge. The
stationary controls use exact rational probabilities on 1,524
length-128 windows of a theta graph of girth 147. They include an
assignment attaining the one-quarter collision loss, and test the
forced transitions and reflection in the presence of matching
conflicts. These are local tests. They neither assert that the
synthetic models realize a qualifying host nor constitute formal
verification of the theorem.
