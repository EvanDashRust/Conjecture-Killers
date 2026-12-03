# Phase anchoring on branched two-group orbit plateaus

Let the flat core use edge length 2. At its degree-two vertices the safe
rooted side branches have leaf-distance profiles A_n as defined in the
tree proof. Call a label eligible if n=1 or n is positive even. An arm
starts directly at a bare junction (degree three), and its position d
is d ordinary edges from the junction. All paths used below are simple
in the core. In particular the arms in a local Y must have pairwise
disjoint interiors. A pair of labels at ordinary separation D is
incompatible if some a+b+2D is a power of two.

## Finite local facts

1. On a five-site line, eligibility at 1 and 3 forces eligibility at 5.
2. Four consecutive line sites cannot all be eligible.
3. At least one pair of sites at separation two is eligible in every line
   of seven consecutive sites.
4. If two seven-site arms meet at one bare junction, their entirely eligible
   parities have the same parity relative to that junction.
5. If three seven-site arms meet at one bare junction, their distance-2
   sites are all eligible.

The first four facts use only powers up to 16. The last uses only powers
up to 32. In 4 the eligible parity on each arm exists and is unique by
1–3. Specifically a pair of eligible positions at distance two propagates
repeatedly in both directions by 1. If both parities were entirely eligible,
four consecutive sites would violate 2. This proves existence and uniqueness
on every finite or infinite labelled interval containing at least seven sites,
including its endpoints.

In 5, first apply 4 to each pair of arms. It remains to exclude three wholly
odd eligible parities. This last case takes 33 backtracking nodes with 29
terminal rejections in the cutoff-32 test. Directly forbidding an ineligible
label on one chosen arm at distance 2 takes 40 nodes and 36 terminal
rejections. Distance 4 and distance 6 take 48 and 60 nodes, respectively.
Thus *every even position of each long incident arm* is eligible by 1 and
5, up to its last labelled site and with no required terminal margin.

The radius seven in 5 is sharp even if all powers are tested. At radius
six take these three rows of actual A_n indices, in order from the junction:

    4,0,1,0,2,0
    6,0,4,0,1,0
    6,0,4,0,1,0

All sums across distinct side branches are in
{5,6,7,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28}.
This finite model concerns the local path constraints through radius six,
not finite genuine counterexamples or arbitrarily extensible full-power
models with this bad phase. At cutoff 16 alone, all eight truth
patterns at distance 2 can persist on three independently infinite arms.
The resulting ordered prefix counts, after eligibility-preserving type
minimization, are in orbit_junction16.log.

## Verification of the small facts

Run `python orbit_phase_facts.py` in this directory. It uses only the
Python standard library and the accompanying orbit_junction_ac.py. It
emits the branch of every unsuccessful search and the verified radius-six
sum set in orbit_phase_facts.json. The separate SAT encoding in
orbit_junction_sat.py reproduces 5, including its sharp cutoff.

At cutoff c=16 or 32, it suffices to generate A_n for 0≤n<4c by the
truncation-period argument in orbit_audit.md (also checked by the
56-state binary closure in the existing unicyclic proof). Among masks
with the same eligibility, retain the inclusion-minimal ones. Any allowed
labelling can be shrunk in this way at all sites without changing a flag.
The 21 and 41 original masks at the two cutoffs yield respectively 13
and 27 minimal masks.

For a pair of stations i,j at distance D, make the compatibility table
by testing all pairs of elements in the two masks against every dyadic
sum ≤c. For each allowed label at station i, there must remain at least
one compatible available label at station j. Repeatedly remove labels
failing this support test. Empty domains are contradictions. In a stable
nontrivial state branch exhaustively on the smallest remaining domain.
On the five-site test initial propagation alone gives an empty domain;
the four-eligible test takes 4 nodes and 3 terminal rejections. For 3
there are exactly 40 length-seven Boolean words with no eligible-distance-
two pair, and every one immediately has an empty domain under propagation.
For 4 there are just 4 nodes and 3 rejections after prescribing opposite
entirely eligible parities. For 5 use the three-odd count above.

A small check on the five-site implication: among the 13 cutoff-16
representatives, the only compatible assignment to positions 1,3,5 with
flags eligible, eligible, ineligible is indices (2,1,0). No label at
position 2 is compatible with those three indices. The argument does not
require a label at position 4.

## Halving and its converse

If a trivalent skeleton is subdivided into corridors with distinct
neighborhoods far enough to exhibit a seven-site Y at each junction,
then every corridor has even length. Indeed its eligible parity is even
from both ends, and opposite parities being entirely eligible on one
corridor would contradict 2. Keep all junctions and the even positions
on every corridor. At eligible A_1 use A_0, and at eligible A_(2m)
use A_m; twice every retained branch distance occurs in the old profile.
Every new dyadic path test would therefore lift to a forbidden old test.
The core cycle lengths are halved. Disjointness of the local Y arms
requires separate care when a short loop returns to its starting junction.

Conversely, **every safe profile-core model admits arbitrary repeated
doubling**, independently of its topology. Subdivide each flat edge once
and put A_0={1} on each new midpoint. At every old labelled site put A_1
in place of A_0, or A_(2m) in place of A_m for m>0. Old junctions remain
bare. At old sites, the even branch lengths are twice the old profile;
all possible odd branch lengths are 3 modulo 4. For old-to-old paths the
separation doubles: the sum of two even labels is precisely twice an old
tested sum, two odd labels give 2 modulo 4, and opposite parities give an
odd number. For a midpoint and an old vertex the separation is odd: the
midpoint contributes 1, which paired with a 3-mod-4 term again gives a
sum 2 mod 4 after adding the connecting path; the other case is odd.
Two different midpoints have even separation, producing 2 modulo 4.
All considered distances exceed two. Thus the profile-pair tests cannot
distinguish any safe model from its iterated dyadic subdivisions. A
dyadic simple core-cycle obstruction is also preserved by subdivision.
In particular on a uniformly 2^t-subdivided cubic graph the branch-pair
test itself can always pass, even when the original graph has dyadic
cycles; those must be detected by a separate test on the core.

There is an actual symmetric infinite solution to all the local path
constraints on three rays. Put A_0 at each odd distance d and A_(2^(v−1))
at distance d with positive 2-adic valuation v. For two stations of
even depth, the previous old-to-old reasoning reduces any putative dyadic
violation to one between the two half-depths. When at least one depth
is odd the midpoint argument excludes it. Thus the anchored even phase
itself is compatible at every scale on arbitrary-length rays.
