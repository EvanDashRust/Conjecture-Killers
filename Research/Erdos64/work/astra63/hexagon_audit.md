# Independent audit of the loopless hexagon-factor proof

**Verdict.** The release argument passes for a nonempty finite system
of disjoint six-cycles with a perfect matching between different
six-cycles. There is no extra bound on parallel seam multiplicities beyond
the socket counts. The proof uses the actual perfect matching at every socket.
It does not cover a missing socket or an unrestricted matching edge
within one hexagon. Triangle-freeness in a simple cubic host suffices
for the stated reduction, since an internal edge would create a triangle
or a square.

The [reviewed version](https://github.com/EvanDashRust/Conjecture-Killers/commit/85d11dbb3f2b4b47d80555c57ac258c832d973bf) predates the links back to this audit. Its files have SHA-256 digests
~~~text
hexagon_parallel.md
11a6b81aa27746f133a8fb51ed23659189c831156ef08de52b750e431e3fffb6
check_hexagon_parallel.py
26b64d040213b86c0ea07bbde0535db99ed9cee52a5a727d30776fd423467cbc
~~~

I reproduced the release receipt. A separate cross-check matched all
44,956 placement records and their physical outcomes row by row, then
verified the same 543 near-pattern alternatives by the independent method.
The independent program check_hexagon_independent.py uses literal menu
sums, no forced-star shortcut, and a cycle-space calculation in place
of the physical depth-first search. The older draft optimizations in
hxopt21.py are unnecessary. The independent counts at age cap 57 are

| Class | Placements after the individual and pair tests | No physical cycle found yet |
|---|---:|---:|
| Some ordinary seam to a fresh site | 6,424 | 0 |
| Four ordinary direct landings | 22,086 | 888 |
| Five direct landings | 16,446 | 0 |

The alternative ending in §5 omits the preference tie-break, suffix
rotations and five-direct test. The release proof is independently valid.

## 1. Maximality and incidence coverage

Use an ordered longest simple quotient path
\(x_m,\ldots,x_1,x_0=v\) of odd seam length with internal turns
paired as 1,2 or 2,1. The even number of turns permits the same grouping
when counted from \(v\). If a distance-\(d\) seam at \(v\), for
\(d=1,2\), reaches a fresh site, the two exits at distance \(3-d\)
there have to return to old sites. This includes the possibility of a
return to \(v\), but that return cannot use its socket 3. The two seams
would have distance \(3-d\) at both ends, giving a square or octagon.
The other possible returns to \(v\) are already represented in the
group of arrivals at the fresh site. A link from a required exit to
a *different* fresh center would also give a valid two-edge extension,
even if it was already recorded as a prospective center via another seam.

Fixing the first arrival socket of a fresh group to zero and reflecting
the second to 1, 2 or 3 covers every orbit under the dihedral group.
For second socket 3 this can count equivalent rows more than once.
There is no lost case. The independent program obtains 36 possible
individual center records and 111 groupings, including all-direct.
The coding does not presume that two landings at an old site come from
different centers. It checks their sockets separately.

At age \(i\), \(f=0\) is occupied. The condition \(f=t_i\) is admissible
only at the far endpoint \(i=m\). The enumeration relaxes this to the
largest recorded age when odd. This is sound because an omitted older
site can only remove choices. At the true far endpoint the orientation
can be chosen arbitrarily. Every smaller age is checked against all
larger recorded ages, and the pairwise constraints enforce both a
common \(t_i\) at repeated ages and complementary turns in old pairs.
A one-edge path is a legitimate initial case. The nonempty odd return
of age at least two in each surviving row excludes that case before
the proof uses \(x_2\).

## 2. Long gaps and the finite cap

For a simple quotient circuit the independent prices per site including
one seam are \(\{2,6\},\{3,5\},\{4\}\). Thus with \(a>0\) turns of
distance two the entire interval of the appropriate parity is present.
For \(a=0\), the step is four and the lower price must be zero modulo
four. Every tested circuit has at least two sites, so the target is at
least four. The parity of a circuit is the sum of the seam bits even
when the two chosen arcs have different lengths.

For \(k\) consecutive old turns, the number of twos lies between
\(\lfloor(k-1)/2\rfloor\) and \(\lfloor(k+2)/2\rfloor\), since
only the two ends can be incomplete pairs. In the prefix next to \(v\)
the sharper possibilities are
\(\lfloor k/2\rfloor,\lceil k/2\rceil\). With \(l\le5\) further
arbitrary turns, the slack is at least \(k/2-3-4l\). Thus \(k\ge46\)
works for every even circuit here, since there are certainly twos.
The remaining ranges in the release checker are correct. My program
verifies the relevant even-price tests directly by adding actual
menus.

A single landing of age at least 12 must therefore be odd. Two such
landings at gap greater than 21 would give a simple even joint circuit.
If their fresh center is the same, use the *same* seam from \(v\) to
that center in the two single circuits. The common portion cancels and
the joint circuit passes only through that center and the old segment.
If their centers differ, the joint circuit passes through \(v\) and
the indicated centers. This is a statement about parity on the actual
seams. No simultaneous physical use of the two initial arcs is required.
All late ages consequently span at most 21.

If the least late age is at least 37, translate the whole late group
by a multiple of four to put that age in \([33,36]\). Each late
prefix count drops by an even number and the parity of each retained
age is unchanged. A boundary of the shifted portion cannot straddle
an occupied consecutive old pair, since the largest early age is 11.
All changed single or joint tests have odd sign both before and after
translation. The new maximum is at most \(36+21=57\), and the gap
between early and shifted sites is at least 22. The physical check
deletes this entire gap. Any surviving link between consecutive
recorded ages has its original cost set, so there is no lifting of
a fictitiously shortened path. In particular a later test relying on
two consecutive recorded ages, or on a difference two between them,
cannot be an artifact of compression.

## 3. Independent physical-circuit calculation

Treat each direct edge, fan link or retained old interval as one link
between specified sockets. The intermediate interiors of distinct links
are disjoint. For an interval across \(g\) old seams use the first unit
edge and convolve the actual two arc prices at each of the \(g-1\)
interior sites. This gives exactly the release formula. Every unrecorded
complete pair contributes one angle of each kind independently of its
order. An incomplete boundary pair, if present, is fixed by the
recorded turn at its other site.

The independent verifier builds a spanning forest of the link
multigraph, then enumerates the nonempty binary sums of its fundamental
cycles. This lists all even link subsets. At a visited hexagon, sort
the selected sockets cyclically. For degree two, either of the two arcs
is available. For degree four or six the selected sockets must be paired
with alternate cyclic gaps, in one of two ways. A path between selected
sockets cannot pass through a third selected socket, since it would have
three used incidences there. Conversely alternating gaps give disjoint
arcs. For each pairing test connectivity of the selected links joined
by these arcs. Only a single connected circuit counts. Its possible
lengths are accumulated exactly. This permits a quotient site to be
visited more than once, with no repeated physical vertex.

The release DFS and the independent calculation therefore address the
same physical question by different algorithms. Omitting the large
unmarked gaps is harmless because only a witness in the retained
subgraph is used.

## 4. The released reroutings and final exclusions

* A turn from \(t_2=1\) to landing socket 3 has distance two.
  Following the opposite fresh seam from a distance-two socket of
  \(v\) gives distance one at \(v\), improving precisely the last pair.
* At the even pivot \(i\), replacing the two old paired turns by the
  new ones of sum three and reversing the remaining complete pairs
  preserves length and legality. The endpoint \(x_{i-1}\) is entered
  at zero, including for \(i=2\), so its socket-3 seam to \(v\) is
  contradictory. This uses saturation for **every** longest path.
* In the other replacement through \(x_2,v,x_1\) the turns are one
  and two. The seam at socket 4 enters \(x_1\) opposite its old socket
  1 leading to \(x_2\), again a contradiction.

Trying the preference filter first instead of interleaving it with the
reversal tests gives different intermediate rejection counts, but the
same 32 ordered survivors and the same 16 up to reflection. In the
release notation these are A with either \(t_5\) and B(\(l\)) for
the fourteen indicated values of \(l\). The lifted distant rows keep
the consecutive ages and \(l\bmod4\).

On changing the exit at \(w=x_1\) from zero to \(2t_1\), the new
turn still has distance \(t_1\). The only even single miss on a return
to \(x_j,\ j\ge2\), has \(j=2,t_1=1\) and socket 3 at \(x_2\). The
positive even joint misses through one arm middle have gaps 3 and 9,
and through two arm middles have gaps 2 and 8. This uses a branching
turn of distance two at \(w\), one or two ordinary turns at the arm
middles, and arbitrary landing turns. For coincident landings simply
allow gap zero. All comparisons in the distant case use landing ages
at least two, so no \(w\) or terminal appears inside the old joining
segment. When the even digon is used as a replacement, the last pair
changes from 2,1 to 1,2. The other four old circuits retain their
parity because they include the full last pair. The replacement path
need not obey the preference tie-break.

For the near patterns, the changed orientation at \(w\) maps each new
label \(f\) back to \(2t_1-f\pmod6\) in old labels. The extra socket
4 in A or 5 in B(1) is already occupied in both normalizations. For
an old landing of age at least 24 the two indicated seam choices through
\(v\) give opposite signs, and the even one has a gap at least 22.
Together with the finite near checks this leaves no branch.

## 5. Optional ending with no tie-break

A convenient independent way to finish uses only the 888 unfiltered
rows. In this section \(I\) is the set of ages at least two with
an odd ordinary return, and \(U\) is the set of extra landing sockets
at \(w=x_1\) besides its path sockets. The independent verifier gives:

| Rows | Conditions valid before any optimization of the final pair |
|---:|---|
| 664 | \(U\subseteq\{5\}\). Some \(i\ge3\) has \(i,i+1\in I\). |
| 212 | \(U=\{3\},\ t_1=2\). Two ages of \(I\) are two apart. There is a landing on socket 3 of \(x_2\). |
| 12 | \(U=\{3,4\},\ t_1=1,\ I=\{2\}\) or \(\{5\}\). After reflection at \(v\) if needed, \(v\)'s sockets 1,4 go to \(w\)'s sockets 4,3 respectively, and socket 5 goes to \(x_2\) at 1 or 5. |

All three conditions lift unchanged. They imply \(I\ne\varnothing\)
and allow the alternative seam at \(w\)'s socket \(2t_1\).

The five-direct test can even be omitted in this variant. If the
alternative seam goes to \(v\), it must use socket 3 of \(v\), since
its other five seams are known. Replacing the old final seam by the
alternative preserves the turn at \(w\). At any ordinary return of
age at least three it changes the terminal turn distance \(d\) to
\(3-d\). Thus an odd return becomes even and hits by the ordinary
single-return test. The only remaining profile has \(I=\{2\}\) in
the third family, with the odd age-two seam at socket 2 of \(v\)
landing at socket 3, after reflection. The replacement gives turns
1,1,3, which already give eight. The same argument against an
alternative to \(v\) applies after the even-digon swap below using
the two unchanged consecutive odd returns.

**First family.** An odd old return via the alternative seam would need
distances in \(\{0,3,9\}\) from the two consecutive ages, impossible
modulo three. A fresh endpoint would give another longest path, hence
some odd age at least two there. Its distances to the two consecutive
ages would have to be in \(\{0,2,8\}\), impossible modulo two.
The even digon changes the last pair as in §4. On this new path socket
4 at \(w\) is available since the former extra sockets were a subset
of \(\{5\}\). The same consecutive ages at least three retain their
odd sign. Both preceding contradictions apply and a second even digon
is impossible since \(t_1\) is now two.

**Second family.** An odd old return is again impossible modulo three,
using the two ages two apart. An even one is impossible since \(t_1=2\).
A fresh endpoint would have \(t_1=2\), and hence be of this same second
family since the first was excluded. The numbering at \(x_2\) did not
change, so both endpoints would need its socket 3, impossible.

**Third family.** A fresh endpoint must again be in the third family.
Both endpoints need old socket 4 at \(w\) by the reflection rule.
For an old return to \(x_j\) with \(j>2\), the return is odd. Comparing
to \(I=\{2\}\) or \(\{5\}\) leaves \(j=5,8,11,14\) by the positive
gap test. Replace the portion \(w,x_2\) of that returning circuit by
\(w,v,x_2\) using sockets 4 and 5 of \(v\). The old angles 1,2
become 1,1 and either 1 or 3, so parity becomes even. The intervening
old turns include the full pair at \(x_3,x_4\). At \(j=5,8,11,14\)
the new circuit of order \(j+1\) admits 16, 32, 32, 64 respectively,
by direct substitution. Finally at \(j=2\), let \(d\) be the distance
at \(x_2\) between its proposed alternative seam and the seam to
socket 5 of \(v\). For \(d=1,2,3\) use respectively socket 1,0,4 of
\(v\) to return to \(w\). In all three cases the two other short
turns plus \(d\) total five. Three seams close a simple octagon.

This variant uses neither a last-pair preference nor a suffix reversal.
It does still require the finite check of the unoptimized profiles.

## Arithmetic in Lean

I also checked the order-independent arithmetic in HexagonAges.lean.
It uses only Std, separately from the release verifier. The predicates
use exponents at least two and the literal two- and four-step arc
choices. The file proves the large single and joint return rules,
the old alternate and ordinary single rules, the exact possible joint
gaps, the age shift and prefix parity, and the small arithmetic at the
end of the variant above. Here are the input bounds in its notation.

* For a single return with \(k\) prefix turns, \(k\le 2z+1\) and
  \(2z\le k+1\) where \(z\) counts old twos. At most three additional
  turns give \(a+2b\le z+2l\) for \(l\) additional turns.
* For a joint return with two incomplete end pairs, replace the one
  in each inequality by two. In jointGaps the extra middle count
  \(l\le2\), the fixed two-turn at the branch and the two arbitrary
  landing turns give \(a+2b\le z+5+l\).
* In shortBypass the variable \(f\) indicates whether the proposed
  landing angle is two. The detour through \(v\) removes one old
  two and introduces at most one new three, so \(a+1=z+f\) and
  \(b+f\le2\).

The receipt hexagon_ages_lean.txt records checks with Lean 4.34.1,
4.33.1 and 4.36.0. The graph geometry, endpoint coverage and physical
enumeration are separate written and computational inputs.

## Reproduction

~~~text
python -B check_hexagon_independent.py
lean HexagonAges.lean
~~~

The receipt check_hexagon_independent.txt records the counts and local
checks. With the two Python verifiers in the same directory, running
compare_hexagon_checkers.py also reproduces the row comparison in
compare_hexagon_checkers.txt. All of these are within the finite age bound of the stated
argument, with no search over orders of cubic hosts.
