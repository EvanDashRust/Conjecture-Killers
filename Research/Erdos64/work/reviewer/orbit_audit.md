# Independent audit of two-group orbit arguments

The tree proof in `work/structural/2026-11-28_orbit_tree.md` passes the
following independent checks. Take a finite 2-group acting by automorphisms
on a nonempty finite connected simple cubic graph. Its action is allowed to
have a kernel. If its simple orbit quotient is a tree, the graph contains
a power-of-two cycle.

* For distinct orbits A,B with valence at least two on both sides, the
  translated alternating path has dyadic period when the chosen transporter
  does not fix the middle vertex. Start the repeated path at the phase
  with the smaller cyclic orbit. Its vertices on each side are all distinct
  up to closure. In the opposite case, the stabilizers agree along edges.
  Thus individual edge orbits are perfect matchings, and two matchings give
  a 2-factor. The group is transitive on the relevant vertex orbit, hence on
  the 2-factor components; their common length is a power of two.
* Barring an immediate cycle, an individual interorbit link is either an
  equal-sized matching, or a union of stars from a two-to-one size ratio.
  Internal valences in a maximum-sized orbit give the remaining twigs in
  the weighted trivalent tree of the source proof.
* The weighted profile recurrence and the compatibility criterion for the
  sets A_n hold also at n=0,1. At the two ends of a dyadic weighted path
  the twig parities agree. The selected union is genuinely 2-regular and
  has total size M(k+1) or M(k+2), as asserted. In the zero-length ordinary
  path case with two small-orbit twigs, the two small orbits are distinct.
  Every component contains a vertex in one fixed maximum orbit, giving
  transitivity on components and the required dyadic component length.

For the computations in `work/structural/2026-11-28_orbit_words.py` take a
dyadic cap c and w=c/2−1. At cyclic separation d>w, even the two smallest
profile distances make their sum plus 2d exceed c. A state stores the
allowed labels for the w subsequent positions as determined by all preceding
chosen labels. Its shift and intersection rule is correct. Starting with a
valid periodic stream, after w transitions the initial state is forgotten.
An input with period K then yields a K-step closed walk, so the period of
its recurrent strongly connected component divides K. Replacing available
profiles by contained inclusion-minimal profiles preserves this necessary
condition.

The argument via the stream requires K>w, since otherwise two positions
compared by the automaton may be the same cycle vertex. For K≤w, use the
bounded ring check on distinct positions and actual arcs. A dyadic distance
across distinct branches transfers when the quotient is simple unicyclic
and its only cycle lies entirely in the maximum plateau. Side branches cannot
coincide or share an outside terminal orbit without creating another quotient
cycle. In more general quotients such a transfer requires a separate check.

There is a simple finite exhaustion bound for generating the profile list.
For d≥0, truncate A_n at 2^d+2. It then has period 2^(d+1) for
n≥2^(d+1). For d=0, n≥2 yields {3} at even n and the empty set at odd n.
In the inductive step the odd-element part (one residue class modulo four)
is saturated once n≥2^(d+1); the even-element parts for n=2k and 2k+1 are
2A_k and 2A_(k+1)−2. The truncation only needs the previous cap
2^(d−1)+2. Therefore taking n=0,...,4c−1 suffices at cap c. Independently
rerunning the word automaton through cap128 gives the same single recurrent
components and periods 1,2,4,8,16 for caps 8,16,32,64,128
(`orbit_words_recheck.log`). These finite results alone do not prove an
unbounded-cap ring theorem.
