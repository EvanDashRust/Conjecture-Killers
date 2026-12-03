# Two cyclic rails and a matching

Both rails have length n. Their vertices have cyclic indices in Z/n. The matching
joins outer i to inner π(i). A simultaneous rotation of order m with g orbits
on each rail has n=gm and, after choosing orientations,

    π(i+g) = π(i)+gk  (mod n),   gcd(k,m)=1.

Write |x|_m for cyclic distance from zero. All cycles exhibited below use two
or four matching edges. Additional matching edges can be arbitrary wherever
they are not used by a construction.

## A rectangle

Write d for the inverse of k modulo m. Fix t≥1. Translate the two spokes at
i,i+t by gd outer steps, which means g inner steps. Join the four spokes by
the two forward outer arcs of length t and the two forward inner arcs of length
g. The resulting circuit is simple provided

    g|d|_m > t,   dist(π(i),π(i+t)) > g.

Each pair of same-rail arcs is vertex-disjoint, and its four endpoints are
distinct. The outer endpoint pairing and the inner pairing differ, so the whole
circuit is one cycle. Its length is 2(t+g)+4.

For ordinary affine matchings (g=1), take the two one-edge steps in the two
rail orders. The corners 0,1,d+1,d produce C8 unless d=±1, in which case two
adjacent matched ports give C4.

## Two orbits

For g=2, every n and every slope yield C4, C8 or C16. If d is different from
±1,±2, put t=4. The outer gap is ≥6 and the inner gap is 2|2k|_m≥4, since
2k=0 or ±1 modulo m would force m≤2 or d=±2. If d=±2 the inner two-step
arc has endpoints at outer distance at most 4; outside use the directed
four-step arc (when this case is genuinely new, m≥5), giving C8. For d=±1,
reorient the inner rail and translate it so that even positions match
themselves, and odd positions undergo an even shift c. Simultaneously reflecting
both rails sends c to −c, so 0≤c≤n/2. When c=0 or 2 an outer-adjacent pair
also matches adjacent inner positions. For c=4 use ports 0,1, with inner
distance 5 in the forward direction, giving C8. For c≥6 use ports 0,1,3,6.
The outer arcs [0,1], [3,6] and inner arcs [0,6], [1+c,3+c] give C16.
The hypotheses give n≥12 and 3+c<n.

## Every period, large rotation order, nonunit slopes

If m>4096g²+1 then every |k|_m≠1 yields a dyadic cycle. Here “nonunit slopes”
in the heading means k≠±1; k is always a multiplicative unit modulo m.

Suppose otherwise. Let j be the least index with 2^j≥g+3; let h be least with
2^h>2g. Put t_s=2^s−g−2 for j≤s≤j+h+1. They are positive and below 64g²
since 2^j<2g+6≤8g and 2^h≤4g. If |d|_m≥64g, all satisfy the first rectangle
inequality. The rectangle would give length 2^(s+1), so for every i

    dist(π(i),π(i+t_s)) ≤ g.

Chaining g such inequalities and using the rotation rule bounds |kt_s|_m≤g.
For j≤s≤j+h, take the difference of adjacent t's to obtain |k2^s|_m≤2g.
These centered representatives double as ordinary integers: the discrepancy
is a multiple of m of absolute value at most 6g<m. The first is nonzero,
since m>2^j and k is invertible. After h doublings it exceeds 2g, a
contradiction. Thus |d|_m<64g. Interchanging rails gives |k|_m<64g. Their
centered representatives have product congruent to 1 modulo m and of absolute
value less than 4096g², hence have product exactly 1. They are both 1 or both
−1.

For an odd g, the exceptional slopes yield a two-spoke dyadic when
m>(2^e−1)/g, where e≥1 has g dividing 2^e−1. On one residue class the two
rail distances can both be taken as 2^e−1, giving length 2^(e+1).

## Power-of-two periods, both exceptional slopes

Let g≥4 be a power of two and n>max(g²,6g+2). Normalize the slope to k=1 by
reversing the inner rail if necessary. Unless there is a four-spoke C_(4g),
the rectangle at t=g−2 forces dist(π(i),π(i+g−2))≤g for all i. As
π(i+g−2)=π(i−2)+g, the forward cyclic increment from π(i−2) to π(i) lies in
[1,2g]; zero is excluded by injectivity. The inverse permutation satisfies the
same condition. Across g/2 increments along an input parity strand their sum
is positive, at most g²<n, and congruent to g modulo n. It is exactly g. Thus
on each parity strand we may lift the values of π to an increasing function
on integers which increases by g after g input steps. The same holds for π⁻¹.

If each input parity goes to a constant output parity, each strand has g/2
positive even increments summing to g, so all are two. This reduces to the
two-orbit theorem. Otherwise the g/2 even output residues include preimages of
both input parities. Take even output samples y,z from one g-block exhibiting
this. Lift their input preimages u,v according to the increasing inverse strand
just constructed, so |y−z|,|u−v|<g. Align the forward lifts of the two input
parities by requiring p(u)=y and p(v)=z. Together they give a bijection of Z
as p(i+g)=p(i)+g and p induces a permutation modulo g. The residual p(i)−i
varies by <g within either parity (over one period the inputs and outputs are
both increasing with spans <g), and its two sampled values differ by <2g.
Its full diameter is <4g. The same holds for the residual of q=p⁻¹. Thus
|q(j+2)−q(j)|<4g+2. It is congruent modulo n to an integer in [1,2g];
n>6g+2 forces actual equality with that positive integer.

We have p(i+2)>p(i) and q(j+2)>q(j) for every i,j. For any inversion i<j with
p(i)>p(j), the input parities differ, as do the output parities. Thus p(i)−i
and p(j)−j have the same parity. Every index strictly between i and j is
inverted with at least one endpoint, so the connected components of the
inversion graph are intervals, on each of which all displacements have the same
parity. The displacement parities are mixed and g-periodic; all components
are therefore finite. Distinct components occur in the same order under p,
and surjectivity makes the image of each finite component a consecutive
interval. Its two parity strands are increasing and displacement parity is
constant. Their images are forced uniquely: in interval-relative indices,
either each entry maps to the same index, or the size is even and successive
adjacent pairs are exchanged. Any nonsingleton component therefore gives
neighboring input positions with neighboring outputs, hence C4. If every
component is a singleton then p is increasing and also gives C4.

Combining the sections, all sufficiently large rotation orders at a fixed
power-of-two period force a dyadic, with the uniform nonexceptional slope
criterion above. The exponent obtained for the C_(4g) case is explicit.

## A sparse aligned submatching and a perturbation

Suppose only two equally spaced m-port suborbits (spacing g on both rails)
are required to match affinely q→kq+b modulo m. For any g with 4 not dividing
g choose R≥2 such that gR+2 is a power of two. Such R exists: modulo the odd
part of g, use periodicity of powers of two, and enforce the congruence modulo
2 when needed. Let r=R−1. If |d|_m>r, use two outer arcs of length gr and two
inner arcs of length g, all between selected ports, giving length 2gR+4.
The inner starts have separation g|kr|_m>g since r≠0,±d modulo m. If
|k|_m>r interchange rails. If m>r²+1 the only remaining possibility is
k=±1. For odd g, the two-spoke construction just given also handles these
slopes when m is sufficiently large. In contrast, if 8 divides g, cycles
using only two or four of these selected spokes have length congruent to 2
or 4 modulo 8 and a four-spoke cycle has length at least 4g+4.

Whenever a good cycle is obtained in a full periodic matching with rotation
order m, any arbitrary replacement of fewer than m/4 spokes preserves a good
cycle. Of the m translated good cycles counted with multiplicity, each fixed
changed port hits at most four.

The results above leave arbitrary permutations open. The file
2026-11-29_two_rims.py lists every two- and four-spoke cycle from the cyclic
orders of its ports. For four ports the two possible pairings on each rail
join consecutive ports; the cycle is connected exactly when the two pairings
differ.

## Unconditional theorem through six orbits on each rail

If 1≤g≤6, every cycle permutation graph satisfying the rotation condition has
a dyadic cycle on at most four spokes. Besides the proofs above, the following
finite steps remove all size restrictions.

First allow a translation of h blocks on the inner rail. The rectangle has
length 2(t+gh)+4 and is simple if t<g|dh|_m and some distance between
π(i),π(i+t) exceeds gh. If every such distance is at most gh, the g-step
triangle inequality gives |kt|_m≤gh. Thus for all h≥1 and
t=2^s−gh−2>0, the two arithmetic tests

    t<g|dh|_m,    |kt|_m>gh

already force the dyadic cycle. Apply this with both rail orientations, and
also accept the zero-spoke cycle when the circumference is dyadic. In the
proof bounding |k|_m,|d|_m by 64g, the only size hypotheses used up to that
bound were m>6g and m>2^j where 2^j<8g. For smaller m the bound on centered
representatives is automatic. Consequently for k≠±1, after orienting to make
centered k positive, one need only enumerate k,|d| in [2,64g), and moduli
m≥2 max(k,|d|) dividing |kd−1|. This describes all survivors. Then the
displayed arithmetic test, taking 1≤h≤m/2, gives

| g | candidate (m,k) | surviving arithmetic tests | largest surviving m |
|---|---:|---:|---:|
|3|188007|10|30|
|4|356776|12|17|
|5|586966|20|24|
|6|878466|36|26|

For each surviving (m,k), normalize π(0)=0 and enumerate all values π(r)
for 1≤r<g, with distinct residues modulo g. Any pair of assigned residues
can immediately be pruned if any translate of their ports admits a dyadic
two-spoke cycle. At complete assignments enumerate every four-port set with
least element <g, using the two cyclic pairings described above. Rotation
justifies the least-index normalization. There are no exceptions. This
search also covers k=1 at m≤1,6,3,14 for g=3,4,5,6 respectively. Positive
unit slopes at larger m are covered above for g=3,4,5.

It remains to handle g=6,k=1 at n>84. Set h=2 and t=2. Unless the 32-cycle
rectangle already exists, the directed increment from π(i) to π(i+10) lies
in [1,24], using π(i+12)=π(i)+12. Three successive ten-steps give 30 modulo
n and sum to at most 72<n, hence have sum exactly 30. Normalize π(0)=0.
The even input residues 0,2,4 therefore have lifted images

    A = (0,a+b−18,a−6),   1≤a,b,30−a−b≤24,

where a is the ten-step increment at 0, b the ten-step increment at 4.
The odd inputs 1,3,5 have images B plus a signed phase c, with B separately
drawn from the same list. Each triple must occupy three different residues
modulo 6, and their residue sets after the shift must be complementary.
Use the integer map p(i)=6 floor(i/6)+p(i mod 6) on the needed residues.

The profile check uses outer port spans ≤8, with the first port in [0,5].
Every unshifted inner value used is in [−12,30]. If |c|≤42, the full span of
all inner values is ≤84<n and any cycle found on the integer lines projects
injectively on each rail. If |c|>42 (with c centered), the two translated
inner intervals are disjoint on the circle. In this case retain only two-spoke
cycles with same-parity endpoints, or four-spoke cycles with two ports of
each parity and both outside pairings mixed. In the latter the inner arcs
stay inside the two separate clusters. The outcome is independent of the
magnitude and sign of c above this separation, with c mod 6 determining
admissibility. Thus use all phases in [−42,42] and six pairwise separated
representatives 600 through 605.

All 217,800 admissible profiles supplied a dyadic cycle on the two lines.
A second implementation constructs the actual cyclic vertex lists, checks
their adjacent edges, counts equal vertices and verifies the dyadic length.
Its histograms by physical length are 19,985 of length 4; 95,527 of length
8; 61,220 of length 16; 40,456 of length 32; and 612 of length 64.

The reproducible scripts in this directory are
2026-11-29_periodic_arithmetic.py, 2026-11-29_two_rim_periods3to5.py,
2026-11-29_six_rim_small.py with its C source, 2026-11-29_six_rim_profiles.py
and 2026-11-29_six_rim_profile_witnesses.py.
