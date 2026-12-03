# Two-spoke dyadic cycles for algebraically described matchings

The outer and inner rims each have n cyclically indexed ports. A matching sends
outer x to inner f(x). If 1≤t,s≤n−1 and f(x+t)−f(x)=s modulo n, then the
forward arcs of these lengths on their respective rims and the two end spokes
make a simple cycle of length t+s+2. The ends on both rails are distinct and
the two rails are disjoint. Rail orientations and origins may be chosen freely.

## All primes, reciprocal and cubic permutations

For a prime n=p≥3 the following matchings each have a two-spoke dyadic cycle:

* f(x)=c+λ/(x−b), with λ≠0, padded by f(b)=c.
* Any permutation represented by a polynomial of degree exactly three and
  p>3. The exceptional characteristic 3 reduces degree-three polynomial
  functions to degree at most two; permutations on three ports have C4.

Write Q for the largest dyadic ≤p. For P=Q or 2Q, the admissible offsets t
are those satisfying 1≤t,P−2−t≤p−1. Their sizes are Q−3 for Q (when Q≥4)
and at least 2p−2Q for 2Q. Taking the larger gives at least 2p/3−3 offsets,
by splitting according to Q≥2p/3. Set H=P−2 in F_p, nonzero for odd p and
P≥4: the even integer P−2 lies strictly between 0 and 2p and cannot be p.

In the reciprocal case remove independent translations of the rails, and use
x(x+t)=−λt/(H−t). For t≠0,H, existence of a root x is equivalent to a
square (possibly zero) of the quadratic discriminant. Its quadratic character
is that of

    F(t)=t(H−t) [t(H−t)−4λ].

The product x(x+t) is nonzero, so a solution never uses the padded port.
For f(x)=ax³+bx²+cx+d, the equation f(x+t)−f(x)=H−t is quadratic in x,
with leading coefficient 3at and discriminant

    F(t)=−3a²t⁴+4[b²−3a(c+1)]t²+12aHt.

Each quartic has a simple zero at t=0. The complete quadratic-character
Weil bound therefore gives |Σ_t χ(F(t))|≤3√p. The number of t where F is
a square (including zero) is at least (p−3√p)/2. For p≥127, its cardinality
plus the admissible interval length exceeds p. A common t gives the desired
cycle, since the admissible interval excludes the residues 0,H.

For primes 3≤p<127, all 1,562 reciprocal scales and 834 normalized cubic
permutations were checked directly in 2026-11-29_algebraic_rim_small.py.
For p>3 an input translation eliminates the quadratic term and an output
translation eliminates the constant, so testing ax³+cx suffices.

## Nonlinear polynomials of logarithmic degree

Suppose f is represented by a polynomial of degree d, with 2≤d<p. Let
G(X)=X+f(X). Consider the degree d projective plane curve obtained by
homogenizing

    C_H: G(y)−G(x)=H.

Over an algebraic closure the infinity points [1:ζ:0], ζ^d=1, are distinct
and smooth. At most d−1 shifts H have a reducible geometric fiber.
Indeed, if a fiber factors as A B, the squarefree infinity section shows
that it is reduced and that A and B have no common point at infinity.
At each affine point common to A and B the local gradient ideal of G(y)−G(x)
is contained in (A,B). Hence the local intersection multiplicity of the two
gradient polynomials is at least that of A and B. By Bézout, each reducible
fiber consumes at least deg A·deg B≥d−1 of these gradient intersections.
The fixed polynomials G'(x), G'(y) have total intersection number (d−1)²
and the affine fibers are disjoint. This proves the claim.

Take the d largest dyadics P≤p. For p large compared to 2^d they give d
different nonzero shifts H=P−2 modulo p, so some C_H is geometrically
integral. Its smooth projective normalization has genus γ≤(d−1)(d−2)/2.
The offset t=y−x has simple poles at the d−1 infinity points with ζ≠1;
these are transverse to the line at infinity. The remaining infinity point
does not contribute a pole. The nontrivial complete additive character sums
of at (where a∈F_p is nonzero) are O(d²√p), uniformly in the coefficients
and H. Here the simple poles exclude Artin–Schreier exceptions; the
coefficient in Bombieri's bound is at most 2γ−2+2(d−1). Omit all infinity
points, costing at most d more. The Hasse–Weil estimate counts
p+O(d²√p) points at zero frequency.

On the interval I=[1,P−3] in F_p the sum of absolute values of normalized
Fourier coefficients of its indicator is at most 2+log p, by the geometric
sum estimate |hat(1_I)(a)|≤min(|I|/p,1/(2|a|_p)) for a≠0. Fourier inversion
therefore gives

    #{u on the affine normalization : t(u)∈I}
        = |I| + O(d² √p (2+log p)).

A point counted supplies two matched ports with positive arc lengths
t and P−2−t. Here "affine normalization" means deletion of all points above
the line at infinity. In particular for every ε>0, every sufficiently large
prime p, and 2≤d≤(1/2−ε)log₂ p, a two-spoke dyadic exists, as
|I|≥p/2^d−3. Every affine matching has a two- or four-spoke C4/C8 by the
commuting-rectangle proof in the periodic-two-rims note. There are prime
rims with affine matchings devoid of any two-spoke dyadic.

These bounds tolerate sparse arbitrary corrections. For fixed H each edited
outer port can affect at most 2d ordered pairs satisfying G(y)−G(x)=H, and
each affine point has at most d preimages in the normalization. Thus for fixed
d the theorem survives an adequately small positive fraction of arbitrary
matching edits. The graph assumption only requires the final matching to be
bijective.

## Bounded-degree rational permutations

For a non-affine rational f∈F_p(X) of bounded degree (with arbitrary filling
of poles to make a permutation), let G=X+f have degree D. When D≥2 and p>D,
the finite branch values S of the map G on the projective line number at most
2D−2. Choose one of the first (2D−2)²+1 dyadic shifts H=P−2, starting with
the largest dyadic P≤p, outside S−S. For p sufficiently large these shifts
are all distinct and P is at least a positive constant times p depending
only on D.

Over the algebraic closure consider the two degree D covers of the z-line
given by G(x)=z and G(y)=z+H. The finite branch loci of their Galois closures
are disjoint. Both Galois closure degrees divide D!, which is prime to p.
Their intersection is a tame cover of the projective line branched at most
over infinity, and hence is trivial by Riemann–Hurwitz. Thus the Galois
closures are linearly disjoint over the rational function field in z and
the normalized fiber product is geometrically integral. The closure
G(y)−G(x)=H in P¹×P¹ has bidegree (D,D), hence the normalization genus
is at most (D−1)². The offset y−x is nonconstant since neither projection
can have degree one on this whole curve when D>1. Each coordinate has
polar divisor of degree D, so every pole of y−x has order ≤D<p. Bombieri's
sum bound, Hasse–Weil and interval Fourier inversion again imply the
existence of a point with 1≤t≤P−3. Discard coordinates at infinity and the
possible poles originally filled in the matching; for fixed D and deg f this
removes only a bounded number of points. If D=1, then G is fractional
linear. The fiber has genus zero and may be parametrized by x; if G is
non-affine then y−x cannot be constant for H≠0, since the unique pole of G
is finite and cannot be invariant under a nonzero translation. The same
estimate applies. If G is constant or affine then f is affine and has the
short rectangle described above.

## Composite circumferences with boundedly many large prime factors

Let n=∏ p_i^{e_i}, M=∏p_i, and suppose there are at most k factors. Modulo
each prime power the matching is represented by a polynomial whose reduction
at p_i has degree between 2 and a fixed d. For fixed d,k and all prime
factors sufficiently large, the graph has a two-spoke dyadic uniformly in the
exponents. Choose among the first k(d−1)+1 dyadics P≤M so that H=P−2 avoids
all reducible fibers at every p_i: these dyadic residues are distinct at each
p_i once p_i>2^(k(d−1)+1). A good H cannot be zero when d≥2 since the zero
fiber has the diagonal component.

On each normalized local curve omit points at infinity and points above
G'(x)=G'(y), ensuring a simple root of G(x+t)−G(x)−H in x. The latter
polynomial in the two coordinates, of degree ≤d−1, cannot vanish identically
on the irreducible degree d fiber, so Bézout removes O_d(1) points, including
all branches above them. The affine local count is p_i+O_d(√p_i) and its
nontrivial offset Fourier coefficients are O_d(√p_i). Count CRT tuples with
offset t∈[1,P−3] modulo M by Fourier inversion. For nonzero frequency a, let
h=gcd(a,M); the raw complete sum over all tuples is bounded by
C_d^k sqrt(Mh). The normalized interval coefficients with gcd(a,M)=h have
total absolute value at most (1+log M)/h. Thus all nonzero frequencies
together contribute O_(d,k)(√M log M), summing over the at most 2^k divisors.
The zero frequency gives |I|∏(1+O_d(1/√p_i)), whereas |I| is at least a
fixed positive multiple of M for large M. A regular local tuple therefore
exists for one fixed ordinary integer 1≤t≤P−3. Apply Hensel's lemma at
each p_i to lift the x root with t and H fixed, combine x by CRT, and use
the same positive integer arcs t,P−2−t on the two length n rims.

Classical inputs are [Weil's character sum theorem](https://doi.org/10.1073/pnas.34.5.204)
and [Bombieri's additive curve bound, Theorem 5](https://doi.org/10.2307/2373048).
A modern statement with the geometric-pole coefficient appears in
[On the dimension of algebraic-geometric trace codes, Theorem 2](https://www.mdpi.com/2227-7390/4/2/32).
