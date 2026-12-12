# The fork when deleting one terminal gives order N

Use finite \(N\) from [the three-edge margin](third_margin.md) and
assume its already proved bound at orders at most \(N\).
All graphs are finite, simple and undirected. All paths and
cycles are simple. Dyadic lengths are \(4,8,16,\ldots\).

**Claim.** The one-sided fork in
[the surplus-two reduction](surplus_two_core.md#phase-and-missing-lengths)
is impossible even at order \(N+1\) with both terminals bivalent.
Here the graph is dyadic-free, all nonterminals have degree
at least three, \(t,x,y\) form the bare triangle, and
the two arms from \(s\) to \(x,y\) have common dyadic minimum
\(m\ge8\) and maxima in \(\{2m+1,2m+2\}\). Each arm has
a leaf at \(s\) and 2-connected completion by its end edge.
The arms intersect only at \(s\) and meet the triangle
only at their respective ends. There is no exterior return
assumption.

## The two spectra

Denote the arms and their length sets by \(A,B\).
Every sum from opposite arms closes with either offset one
or two. Each arm supplies \(2m-1\) or \(2m-2\), by the
[shifted triangle comparison](ordinary_rungs.md#comparisons-with-two-nonbare-pieces).
Omitting the opposite arm frees at least \(2m\) internal sites.
Thus every one-arm comparison used here has order below \(N\).

Each arm has just one nonbridge block. The completion
forces a chain of blocks and the interior degrees preclude
successive bridges. For \(k\ge1\) nonbridge blocks there
are at most \(k+1\) bridges. Each such block has order
below \(N\) and retains all interior degrees, so both
chain ends are bivalent. The proved three-edge margin
therefore applies to each block. The arm maximum minus
twice its minimum is at least \(3k-(k+1)\) and at most
two, giving \(k=1\).

If both arms offer \(2m-2\), the [original fork proof](third_margin.md#the-fork-without-an-exterior-return)
applies from that point on. Both maxima must be \(2m+2\),
and the arm lacking \(2m-1\) gives the single block missing
deficits \(1,2,3,5,6\). All its order savings still hold.

Otherwise let \(A\) lack \(2m-2\). Then \(A\) offers
\(2m-1\), so \(B\) lacks \(2m-1\) and offers \(2m-2\).
Deleting \(t\) and adding \(sy\) would give order \(N\)
in the limiting case. We use only smaller comparisons.

* Opposite \(2m-2\) the arm \(A\) lacks \(2m,2m+1\),
  so its maximum is \(2m+2\). Opposite that maximum
  \(B\) lacks \(2m-3,2m-4\). Also \(B\) lacks \(2m\)
  opposite \(2m-1\).
* Opposite either possible maximum of \(B\), the arm
  \(A\) lacks \(2m-3\). When that maximum is \(2m+2\)
  it also lacks \(2m-4\).

Both arms have a leaf at their triangle end. If \(y\)
is a nonleaf in \(B\), delete \(s\) in that arm and add a two-edge
path from its former neighbor to \(y\), forcing a dyadic
in \(B+1\). If \(x\) is a nonleaf in \(A\), delete \(s\)
in that arm and join its former neighbor and \(x\) by
one edge each to distinct corners of a fresh triangle.
This forces a dyadic in \(A+\{2,3\}\). Only one new
vertex can be bivalent in each comparison, and the only
eligible power is \(2m\). Both tests contradict the
displayed omissions.

Stripping the two leaf edges now leaves exactly the
single nonbridge block of the corresponding arm.

Take the stripped \(B\) if its unstripped maximum was
\(2m+1\), and the stripped \(A\) otherwise. The resulting
2-connected graph \(X\) has bivalent terminals, all other
degrees at least three, order below \(N\), and one
of the following sets of parameters. A missing deficit
is the maximum minus a length which does not occur.

| \(h\) | Minimum \(d\) | Maximum \(b\) | Missing deficits |
|---|---|---|---|
| 6 | \(m-2\) | \(2m-1\) | \(1,2,4,5\) |
| 7 | \(m-2\) | \(2m\) | \(1,2,4,5,6\) |

We prove both rows impossible. Put \(c=b-2d=h-3\).
Allowed deficits are contained in
\(E=\{0,3\}\cup\{h,h+1,\ldots\}\).

## Small blocks and the core

Use the [two-spare test](repeat_gap.md#two-possible-additional-bivalents)
with the same first row and the following replacement
for the second row. With the same degree, completion
and cycle hypotheses, maximum \(14\le b_0\le16\) and
minimum at least \(b_0-10\), deficits \(1,2,4,5\)
cannot all be absent. Its minimal-counterexample proof
is unchanged. In particular a two-contact piece of
maximum at least fourteen extends by a fixed length
to at least fourteen, hence to the overall maximum
by the missing first two predecessors. It inherits
all four omissions. Stripping terminal leaves preserves
the omissions and the spread. The original first row
handles any resulting maximum below fourteen.

The [replay](alternate_gap_replay.sh) uses the same
branching and changes both ear checks to those four
deficits. It runs only the three new rows. The
[counts](alternate_gap_replay.txt) can be reproduced
with the additional physical insertion tests by running

~~~sh
set -eo pipefail
bash alternate_gap_replay.sh 16 | diff -u alternate_gap_replay.txt -
~~~

All 270,525 states closed. The physical tests through
sixteen matched the same counts. This excludes \(m=8\).
For \(m\ge16\), deleting the
terminals leaves a connected graph by the
[same fusion argument](repeat_gap.md#applying-the-gap-test).
Indeed the other parallel branch with both leaves removed
has lengths between \(m-4>m/2\) and \(2m-2\). Fusion
forces \(m\), giving \(m+2\) before stripping, which
closes against \(m-2\).

Use the pruned core and arm notation of that reduction.
For any nonbare private two-contact piece of minimum \(a\)
and maximum \(2a-1+\sigma\), we have \(\sigma\ge2\)
by the block count above, and \(a+\sigma\ge10\) by
spread nine. A bare edge has \(\sigma=0\). For left
and right arms with data \(a_i,\alpha_i\) and
\(b_j,\beta_j\), put \(z_{ij}=d-a_i-b_j\).
Every crossing of length \(l\) satisfies
\[
 z_{ij}\le l\le 2z_{ij}+c+2-\alpha_i-\beta_j.
\]
The slack on the right belongs to \(E\).

* **Two common marks.** Summing the two crossed bounds
  gives \(2l\le2(c+2)-\Sigma\le8\), where \(\Sigma\)
  is the sum of the four surpluses. At each common
  mark at least one arm is nonbare by distance. The
  core is a single edge by the two-contact bound.
  Each of the four crossings with longest arms has
  length at least \(2d-1=2m-5\), since its short
  version costs at least \(d\), its core contribution
  is at most one and its surplus sum at least two.
  Thus its deficit is zero or three. The two crossed
  maxima sum to two more than the two direct maxima,
  impossible modulo three.
* **One common mark.** Use the [one-spare argument](repeat_gap.md#common-marks)
  there with the same letters \(P,Q,M,\epsilon\).
  Its upper bounds with constant six still apply since
  \(c+2\le6\). In particular \(\min(P,Q)\le12\).
  Both nontrivial maxima have a predecessor by the
  spare list, including after restoring a possible
  leaf. Thus their longest-arm extensions have
  deficits at least \(h\), since neither zero nor
  three can be followed by another allowed deficit.
  Consequently
  \[
   2M+2\le P+Q\le 2M+2(c+2)-\Sigma-2\epsilon-2h
                  \le 2M-2 .
  \]
* **Disjoint marks with a cutvertex or no interior pair.**
  Use the [two charts with completable omitted turns](repeat_gap.md#disjoint-marks)
  and its notation for matching sums \(p,q\), unrestricted
  maxima \(H_1,H_2\) and corresponding deficits \(r_1,r_2\).
  Then
  \[
   \max(p,q)\le C,\qquad H_1+H_2\le3C,\qquad
   C=2(c+2)-\Sigma-r_1-r_2 .
  \]
  One bare arm on each side would force a matching
  sum at least \(d-1\ge13\). Thus \(\Sigma\ge4\)
  and \(C\le8\). A deficit at least \(h\) would
  give \(C\le h-6\le1\), impossible. Each deficit
  is therefore zero or three. Both corresponding core
  spectra lack their first two predecessors, and one
  maximum is at most twelve, contrary to the original
  first row of the two-spare test.

Thus the core is 2-connected with disjoint mark pairs
and an interior separating pair.

## Charges and extreme rungs

For a nonempty length family \(L\), put
\[
 H(L)=\min\{u\in\mathbb Z:u-L\subset E\},\qquad
 M_\lambda(L)=(1-\lambda)\max L+\lambda H(L).
\]
The increment \(H(L)-\max L\) is zero, three or \(h\),
by testing these displacements in order. A deficit one
or two always makes the increment \(h\). Use the
[transport proof](gap_transport.md#verification)
with these charges, which have the same monotonicity,
translation and opposite-family inequalities. The budget
is \(2c\). We keep its letters \(F_i,U_i,f_i,Z,H_0,\Phi,
\Psi,I,O\). The full charge uses \(\lambda=1\), the
half charge \(\lambda=1/2\), and ordinary data use
\(\lambda=0\).

Suppose there is a rung at an extreme pair. For clarity
we give the changes to [the rung proof](repeat_rung.md).
The ordinary incoming value from the other side is at
least \(-1\), so any full outgoing value is at most
\(2c+1=2h-5\). The same holds for full incoming values
just before a later listed step. At a rung of length \(l\)
with incoming arm minima \(a_i\), maxima \(B_i\), surplus
sum \(\Sigma\), the opposite ordinary \(I\) satisfies
\[
 -1\le I\le 2c+2-\Sigma-l-2(|a_1-a_2|-l)_+ .
\]
This follows from the same direct and crossed closures.
Thus no long rung is possible and a unit rung cannot
have mixed arms, since in the mixed case
\(\Sigma+2(|a_1-a_2|-1)_+=\max B_i-3\ge11\).

### A bare triangle

The [degree argument](repeat_rung.md#a-bare-triangle-forces-one-bare-move)
forces a nonempty private gap. It applies inside \(X\),
which has order below \(N\). Both unrestricted charges
on the triangle are \(2+h\). With both rails moving
the new full \(H_0\) is at least \(2h-2\), too large.
With one nonbare move of minimum \(D\) and maximum \(B\),
the clean charges are at least \(1+B,2+h\), the first
being larger by \(B\ge14\), and the moving unrestricted
charge is at least \(2+h+B\). Thus
\(\Phi\ge 2h+B-2D>2h-5\).

For one bare move the data are
\[
 f=(2,1),\quad F=(2,h+2),\quad U=(h+3,h+2),
 \quad H_0=h-2 .
\]
A unit rung gives a square and a long rung gives
\(O\ge H_0+14\) after it. An active step gains seven
over \(H_0\) by the same exterior two-edge path as
in the cited proof, also impossible.

For a [disjoint step](repeat_rung.md#a-disjoint-interval-after-the-bare-move)
keep the labeling there, with input minima \(a_a=2,a_b=1\)
and exits \(x,w\). Use full charges on the output. The two
consecutive approaches at every proper channel of length
\(q\) give
\[
 F_j\ge a_i+q+1+h,\qquad F_j\ge f_j+1+h .
\]
The two chart orders give
\[
 U_x\ge f_x+2f_w-2,\qquad U_w\ge 2f_x+f_w+h-3,
 \qquad \Psi\ge Z+h-5 .
\]
If \(\Psi\le2h-4\) then \(Z\le h+1\) and
\(U_x\le f_w+h-1\le 2h-2\). The one-spare comparison
in the cited proof therefore gives a predecessor at
\(x\), improving the first chart lower bound by \(h\).
This gives \(\Psi\ge Z+2h-5>2h-4\).

Hence \(\Phi\le2h-5\). The minimum clean charge is
at \(x\) since \(U_w+F_w\ge2Z+2h-2\). Consequently
\[
 f_w\ge f_x+3,\qquad F_x\le f_x+2h-3,\qquad
 U_x\le f_x+2f_w+h-6 .
\]
Both the proper-route excess at \(x\) and the first
chart excess are at most \(h-4\le3\), and
\(F_x\le f_x+11\). The remaining contact proof in
the cited section applies. In its estimate for a
contact in a different component, replace nine by
\(h+2\), obtaining
\(F_x\ge h+2+5+f_x-2>f_x+2h-3\).
Thus both distinct chart contacts must see \(x\)
directly, giving a square with \(w\).

### Two nonbare arms at a rung

At either end any ordinary output after the first step
is now at least one. A rung has two nonbare arms giving
\(O\ge\Sigma-1\ge3\). A region gives \(O\ge\Sigma\)
by ordinary transport. With raw bare arms an active
step has an exterior two-edge path giving \(O\ge5\),
and a disjoint step gives \(O\ge2\) by the
[ordinary bare chart](bare_ordinary_chart.md). Thus
the opposite ordinary \(I\) at a unit rung is at least
one by propagation from a distinct first step.

Order the maxima \(B_1\le B_2\) and put
\[
 L=B_2-B_1,\quad C=\Sigma+2(|a_2-a_1|-1)_+,\quad
 g(k)=H(\{0,k\})-k,\quad T=\max(1+g(L+1),g(|L-1|)).
\]
As in [the two-arm calculation](repeat_rung.md#two-nonbare-arms),
the two longest-arm closures of each opposite clean
path give \(\min F\le b-B_2-T\).
Also \(\max U\le b-B_1\) and \(\max F\le b-B_1-1\).
Hence
\[
                1\le I\le 2c+2-C-T.
\]
Here \(C\ge4\) and \(C\ge L+2\sigma_1-2\ge L+2\).
For \(L=0,1\), \(T\ge h+1\). For \(L\ge2\),
\(L+T\ge8\), since \(g(1)=g(2)=h\),
\(g(k)=3\) for \(4\le k<h\), and \(g(k)=0\)
otherwise. This contradicts the upper bound and
rules out all extreme rungs.

## Half charges at first intervals

It suffices to show \(O>c\) at both first steps.
They are distinct by the interior separating pair,
and the intervening ordinary private rail surpluses
are nonnegative.

For [an active step](fork_active.md#local-comparisons)
each predecessor gain is at least three. The cited
proof gives its three comparisons with constants
\(8,7,6\), respectively, as in its last paragraph
for predecessor gain three. Thus the gain over
ordinary \(H_0\) is at least six. With any nonbare
arm \(H_0\ge0\), and with two bare arms use the
ordinary gain of seven instead, giving \(O\ge5\).

For [a disjoint step](gap_disjoint.md) with a nonbare
arm the same proof gives \(O>4\). Indeed each nonbare
arm already has ordinary surplus at least two. Equality
at two has no adjustment, and a pair of consecutive
lengths at the top still gives a strictly positive
adjustment. The mixed proof uses just the ordinary
inequalities. With two bare arms the proof of
\(\Psi>5\) still applies, since even
\(2(6+3)-2\cdot6>5\) in its small cases.

### The remaining bare clean estimate

Use the [bare interval proof](fork_disjoint.md)
with \(c\) in place of four as the proposed upper
bound on \(\widehat\Phi\). Keep its \(x,w,f,p,j,g,W\),
where \(j\) is the ordinary spread of clean lengths
at \(x\) and \(g\) the adjusted maximum minus their
minimum \(f\). Then
\[
             W\le f+2p+c-g,\qquad g\le c+2 .
\]
The possible clean families at \(x\) follow by testing
the displacements zero, three and \(h\).

| \(j\) | Family | \(g\) |
|---|---|---|
| 0 | \(\{f\}\) | 0 |
| 1 or 2 | contained in \([f,f+j]\) | \(j+h/2\) |
| 3 | \(\{f,f+3\}\) | 3 |
| 4 | \(\{f,f+4\}\), only for \(h=7\) | \(11/2\) |

Indeed a deficit one or two costs \(h/2\), precluding
\(j\ge3\) in that case. With \(j=4\) a deficit three
in addition to four would also force displacement
\(h\) when \(h=7\). For \(j=5\) or \(6\) within the
allowed spread, a cost of at least \(3/2\) is too much.

Use the same trimmed graph inside the interval with
\(w\) removed and inputs \(u,v\). Every traversal from
\(x\) through one input, \(w\), and the other input
has excess at most \(c+2-g\) over \(f+2p-3\).
Thus both contacts at \(w\) are direct by spread nine.

If two leaf blocks have interiors missing \(x\), all
contacts from those interiors are usable on such
traversals, hence direct. For \(j=0,3,4\), each leaf
must be a bridge. In fact every path between its mark
and junction extends by a fixed length to a clean
path. In a nonbridge leaf all bivalents off these
two sites see \(w\) directly. For \(j=0,4\) this
contradicts the [modulo-four lemma](rigid_routes.md).
For \(j=3\) this contradicts the [width-three list](apex_width_three.md),
every row of which has consecutive lengths. Two bridges
give a square through the original terminal and \(w\).

For \(j=1,2\) the traversal excess is at most one.
Two different lengths would give adjusted maximum at
least \(f+2p-2+1+h/2\), too large for \(W\).
Thus the [equal traversal proof](fork_disjoint.md#two-leaves-away-from-x)
applies in full. It uses just this equality, \(j\le4\)
and direct contacts. In particular each leaf is a bridge
or triangle, and distinct junctions with a triangle
would permit increasing a traversal by one.

In all remaining cases a path from \(x\) through both
inputs exists in the trimmed graph, as in
[the last-leg argument](fork_disjoint.md#paths-through-both-marks).
Its last leg costs at least three by the absent input
edge and square exclusion. Consequently \(j=3\) or
\(4\) and the leg has exactly \(j\) edges. At four
the same four-edge proof applies since \(g\ge4\),
the clean lengths are exactly \(f,f+4\), and our
upper bound on \(W\) is at least as restrictive as
the one there.

At three the leg is \(u,y,z,v\) in some naming.
Both \(y,z\) are bivalent in the trimmed graph. An
additional incidence would give a return to the
chosen path by its deletion property. Returning
to the prefix before \(u\) gives two clean lengths
one apart. Returning within the leg would require
an equal replacement of a one- or two-edge segment,
impossible by simplicity or square exclusion. Let
the two contacts to \(w\) have extrema \(k_i,T_i\).
Then
\[
 f+2+T_1+T_2\le W\le f+2p+c-3,\qquad
 p\le2+\min k_i .
\]
Thus \(T_1+T_2\le2\min k_i+c-1\), forcing both
contacts direct by spread nine. Now \(p\le3\)
and the route via \(w\) gives \(f+4\) alongside
\(f+3\). Hence
\[
                f+4+h/2\le W\le f+3+c ,
\]
impossible for either row. This proves the bare
clean estimate. Both first outputs exceed \(c\),
contradicting the budget \(2c\) and finishing
the fork exclusion.
