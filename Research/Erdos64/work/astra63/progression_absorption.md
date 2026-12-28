# Locating actual targets with a reserved progression

This is a conditional consequence of
[the module progression](module_progression.md). It only requires
bounded **successive gaps** on menus outside the reserve.

Suppose that with a fixed exterior one has independent physical menus.
All prices are integer, and each simultaneous choice gives a simple
cycle. Let \(L,U\) be the cost of the exterior plus all minima and
all maxima respectively. Reserve a collection of menus supplying
an actual progression of step two of span \(2r\). Let \(B\) be the
sum of spans of the reserved menus.

* If every price change in every menu is even, assume all unreserved
  successive gaps are at most \(2r+2\). Every integer of parity \(L\)
  in \([L+B,U-B]\) is a true cycle length.
* If there is an additional disjoint menu with two prices an odd
  distance \(\delta\le2r-1\) apart, add this menu to the reserve and
  its full span to \(B\). If all remaining successive gaps are at most
  \(2r-\delta+1\), every integer in \([L+B,U-B]\) is a true cycle length.

Indeed, in the second case the two translates of the step-two
progression, starting at \(a,a+\delta\), cover all integers in
\([a+\delta,a+2r]\). In either case start with the indicated progression
or interval for the reserve. Add one remaining menu at a time in
increasing price order. Consecutive translates overlap or are adjacent
on the relevant lattice, preserving contiguity and only increasing
span. The low end is at most \(L+B\) and the high end at least \(U-B\)
because these endpoint errors are bounded by the total reserved span.

## Explicit test

Suppose all successive gaps are at most \(G\ge1\), and at least
\[
           1+k,\qquad
           k=\max(48,\lceil16\log_2(H+1)\rceil,4G)
\]
menus have span at most \(H\ge1\) and the two-role certificate.
If the parity can vary, choose a single menu with an odd successive
gap first. There are still k certified menus available. Reserve k of
these. They give \(r=\lceil k/4\rceil\ge G\), so either case above
applies. The margin can be taken as \(kH\) in the even-change case
and \(kH\) plus the span of the chosen odd-change menu otherwise.
For uniform span bound \(H\) one may take \(G=H\) and margin
\((k+1)H\) in both cases.

A power of two at least four in this interior is therefore forced
whenever the parity varies or \(L\) is even. Nothing here asserts that
the interior reaches such a power, that the number of usable menus
is sufficient, or that a single odd exterior parity can be changed.
