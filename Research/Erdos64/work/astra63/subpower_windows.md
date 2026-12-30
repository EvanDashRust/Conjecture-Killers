# A subpower return cut requires arbitrarily large genuine moduli

30 December 2026 UTC. Use [the width windows](width_exact_windows.md),
[direct final powers](direct_window_powers.md) and
[single-power summed caps](single_power_cap.md). The mark density
argument here uses the window scale. This avoids a double
logarithm in the number of levels lost to the spacing of the real
stations.

## 1. Statement

Use the narrow setting and the route Q with section X of
[width exact windows §1](width_exact_windows.md#1-setting-and-conclusion).
Fix \(0<\delta<1\). Allow any integer \(d\ge1\) with \(d=m^{o(1)}\).
Take \(L=\lceil\log_2(2m)\rceil\) and
\(J=\lceil(1+d)^3 L^5\rceil\).
If the proposed \(m^{1-\delta}\) disjoint far returns fail,
including after the allowed initial deletion, use that same cut
and windows with these d,J.

Then a positive fraction of the \(m/J\) windows must be variable,
with their **true** difference gcd tending uniformly to infinity,
and with offers of [the direct-powers lemma](direct_window_powers.md#1-a-clean-piece).
In fact the number of windows with such offers and variable gcd
at most any fixed G, greater than two, is \(o(m/J)\).
Only windows with their entire through cores bare are counted.
The proof is by contradiction on growing sequences.

These rates matter because denial of *every* polynomial span
improvement at fixed \(\delta\) would allow a diagonal sequence
as above with a subpower d. The preceding statement does not yet
exclude the large-gcd case.

## 2. Positive density of windows with offers

The cut and window losses of
[width exact windows §§2–4](width_exact_windows.md#2-the-cut-and-the-windows)
are unchanged. All factors polynomial in d,J,L are subpower.
In particular the number of label sites is at most \(m^{1-\delta/2}\).
All but \(o(m/J)\) windows are successful bare through windows,
exact or of true difference gcd \(2<g\le d-2\).
For the small-gcd exclusion directly use the menus of gcd one or
two separately. If either kind is present in a positive fraction,
their combined excess cardinality dominates their maximum diameter
J. After normalization [uneven interpolation](uneven_sumsets.md)
gives width at least a constant times that fraction of \(m/J\),
using the reserved exterior unit for step two. This is impossible.

Now repeat [the damaged-window argument](direct_window_powers.md#2-two-damaged-ends).
If only \(o(m/J)\) windows have a varying menu and an offer,
then the clean exact middles cover all but \(o(m)\) positions,
since \(d^2=o(J)\). On their exact service every power has a
bare prefix of length \(\le4J^2\) and then just one actual
slot to H. The possible paired conflicts have distinct negative
images as in the earlier proof. With the one change explained
next, the same summed-cap contradiction applies.

Use sections of \(N'\sim n^{1-\alpha}\) physical sites for
sufficiently small fixed \(\alpha>0\), where n is the total
physical length in sites of the realized section X. Take
\(|H|+1\), w and the rigid exit's nonbare slot threshold T
at most \(n^{1-64\alpha}\). For each power above \(J^4\)
[sparse pricing](direct_window_powers.md#5-pricing-a-sparse-list)
applies unchanged in each of the two conflict colors. Indeed
\(J^2T=o(N')\), and the final nonbare slot supplies the same
uniform price margin. Globally at most \(O(n^{1-\alpha})\)
stations are lost. On each section the remaining powers above
\(J^4\) have labels outside and cap sum at most \(2n^{1-60\alpha}\).
All other power prices together cost at most \(J^4|H|\) in
summed caps and may end on the section. They are \(n^{o(1)}\),
within the singleton threshold of [single-power service](single_power_cap.md#1-conclusion)
at exponent \(\alpha\) on \(N'\) sites. That result leaves a
fixed positive fraction unserved, a contradiction.

## 3. A bounded modulus at positive density

Suppose \(\Omega(m/J)\) windows with offers have one fixed
difference gcd \(g>2\). Work with those alone and one parity
of original window indices. Unlike the earlier packet argument
we keep a **single mark per positive fraction of all windows**.
On alternate members of this list take the actual through route
with the offer. The remaining members are variable menus, for
changes only. Take \(2J\) successive change menus in each packet,
disjointly from the start, ignoring extras. They need not be on
consecutive windows. Their sum contains a pair differing by g,
by the [packet calculation](direct_window_powers.md#4-power-stations-and-step-packets).
On each packet fix the cheaper choice, reserving the other one.
Leave all other prices fixed. This defines the physical baseline.

The new X has \(n=\Theta(m)\) sites. Every two candidate
station positions are at least \(J-1\) apart on the physical
path by the intervening unaltered material. Indeed the original
grid windows use consecutive distinct sites. Between two
candidate windows at least one entire original window has been
left unchanged. Initial losses in the grid did not remove those
sites from X. The lengths on unaltered windows are at least
their numbers of logical steps. Apply sparse pricing exactly as
in §2. There remain \(\Omega(n/J)\) stations. On some complete
trimmed section of \(N'\sim n^{1-\alpha}\) sites there are
\(\Omega(N'/J)\) such stations, at their real destinations.
A station ending on that section has power at most \(J^4\).

There is a slight adjustment to protect the **intermediate**
station windows when a packet is changed. Each change is made
on the original change windows only. In particular changes to
a whole packet do not consume any intervening station window.
For surviving stations with rank difference r, there are at least
\(\lfloor r/(2J)\rfloor-2\) whole packets strictly between them,
since the original alternating list has at least r intermediate
change menus there. For \(r\ge16J\) this gives at least
\(r/(4J)\) real g-steps. The lower bound remains valid after
any further station thinning. All these tests retain the two
indicated endpoint arms. Tests on disjoint closed spans use
private material off the labels they employ.

## 4. Replicate a position for the integer test only

In this section take one price block of ratio at most \(n^\alpha\)
with a positive fraction of the stations, separating \(c\le J^4\)
as one small block. The larger prices are bounded by the cap sum
in §2 and need only a fixed number of blocks. Keep one common
residue of the true powers c modulo g and one common residue of
the physical station coordinates F modulo g. Write C for the
largest retained power and c for its specified value at any one
of the stations. For the small block first take one piece of
\(\lfloor n^\alpha\rfloor\) sites free of H having
\(\Omega(n^\alpha/J)\) stations of these residues. There are
in fact \(\Omega(N'/n^\alpha)\) such pieces by the spacing,
since pieces meeting H and a final remainder lose at most
\(O((|H|+1)n^\alpha)\) sites. We will use all those pieces
separately. In the larger blocks use the entire section.

In the domain being tested write B for its number of sites.
There are \(s=\Omega(B/J)\) stations, with consecutive spacing
at least \(J-1\). Write \(R\) for the diameter of their integer
coordinates. To each station i with actual coordinate \(F_i\)
assign \(u=\lfloor J/4\rfloor\) consecutive **integer marks**
beginning there. The lists are disjoint. Thus the mark density
in their hull is bounded below by a positive constant, and its
length is \(\Theta(B)\). Translate the first mark to zero.
The marks at one station represent the same physical option
and must never be used as two distinct physical stations.


For two ordered marks f,f' with gap v in the full list of marks,
\(v\ge 8J^2\), their station gap is at least \(v/u-1\ge16J\).
By §3, prices available between the associated **different**
stations' labels, or on a cycle when they coincide, include
\[
       F_j-F_i+c_i+c_j+g l,\qquad 0\le l\le
                   \text{number of intervening whole packets}.
\]
The lower end is within \(W=2C+J\) of \(f'-f\). The width in
increments of g is at least \(\eta v\) where
\(\eta=1/(16J^2)\). Its starting residue is the fixed \(2c\bmod g\).
Both labels are exterior to the tested domain, and the station
starts and packet choices are real ones.

The [integer test of Vivian 439 §§1,5](https://github.com/EvanDashRust/Conjecture-Killers/blob/e57e174c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md#5-variable-changes-no-fixed-step-needs-to-recur-globally)
now applies at dyadics D of residue \(2c\bmod g\) from
\[
                (C+J)n^{\alpha/4}\le D\le R.                  \tag{1}
\]
We check why its hypothesis on *all* pairs can be weakened to
the one just proved. In that proof use target-child size \(D/2^b\)
with b least such that \(2^b\ge 1024/(\eta\rho)\), where \(\rho\)
is the mark density. For a regular parent of \(16D\) integer
sites the candidate pairs across its translated children have
at least \(15\rho D/1024\) intervening marks. Indeed the
intermediate full children occupy at least \(D/4\) sites,
and the discrepancy from uniform is at most \(1/1024\).
The imposed lower cutoff (1) is eventually larger than
\(2^{14}(W+1)/(\eta\rho)\), and that many intervening marks
exceed \(8J^2\). Hence the only pairs used satisfy the
requirement. With the actual correction, the shortfall is at
most \(2W+3D/2^b\), nonnegative by the target translation and
within the available width. The residue is correct.

Consequently all but \(O(\log(2J))=o(\log n)\) eligible
dyadics in (1) are attained by at least half the mark count in
different left marks. For the entropy accounting, the relative
entropy of the marked distribution from uniform on the padded
dyadic interval is \(O(1)\), since the mark density is bounded
below. Each failing level charges a positive constant across
\(b+4=O(\log(2J))\) consecutive refinements by the discrepancy
test. This is the reason for retaining all station windows as
possible origins and grouping the **change windows** separately.


## 5. Returning to real supports

In the larger price blocks let h be the number of actual labels
on the retained list. All are off the section. We have
\[
                    h\le 2 n^{1-59\alpha}/C
\]
by the price-block ratio and the cap bound in §2. Restrict
(1) further by \(D\le C n^{2\alpha}\). There are still
\(\Omega(\log n)\) eligible dyadics. Indeed
\(R=\Theta(n^{1-\alpha})\), \(C\le2 n^{1-60\alpha}\), and
the powers congruent to \(2c\bmod g\) recur at bounded
exponent intervals by \(2^{\nu_2(g)}\mid 2c\) and fixed g.
This uses the actual common residue, not a common price.

At a nonexceptional D the number of different real left
stations giving hits is \(\Omega(B/J)\) since each contributes
at most u marks. Every hit has actual baseline span at most D.
Greedy selection of disjoint closed rail spans leaves
\(\Omega(B/D)\) disjoint openings since there are at most
\(1+D/(J-1)\) left stations in any such span. This exceeds \(2h\)
for large n. Equal labels already close a dyadic, and different
ones contradict fixed-power projection. In this argument a mark
is never identified with a physical site, and each hit uses
only one arm on either end.

For the small price block in each full H-free domain, (1) again
has \(\Omega(\log n)\) eligible dyadics since \(C\le J^4\) and
\(B=\lfloor n^\alpha\rfloor\). Keep one honest opening per
such piece. Their interiors are mutually private off H,
since all packet substitutions use only change windows in the
intervening rail spans. There are \(\Omega(N'/n^\alpha)\)
openings and only \(O(\log n)\) prices. This contradicts
projection on at most \(n^{1-64\alpha}\) labels. This completes
the bounded-modulus exclusion.

The proof still needs a positive initial fraction of windows
with the same bounded g. The order of two at the odd part of
an unbounded g might be larger than the entire number of
available exponents.
