# A two-path identity on a neutral rim with arbitrary chords

Let a neutral projected ring have circumference h. The third edges at its sites are either a matching of bipartite internal chords or external incidences directed left or right through the strip. Discard the chord ends to read the circular L,R word. Assume at least four external sites of each type and q≥2 maximal runs of each type. As in `CyclicCuts.md`, each connected cyclic uniformly doubled bipartite subgraph has total cubic deficiency at least six.

At four fixed exits (two of each type), compare the total projected lengths of two configurations of two vertex-disjoint left-to-right paths. Every difference is even. Consider the gcd of their absolute half-differences, taken across all fixed-contact comparisons. Under the nonconcentration-of-parity assumption in `NeutralRingChords.md`, this gcd equals one for **every** such interleaved ring, regardless of the number or arrangement of chords. For q=2 the conclusion needs no parity assumption. For q≥3 the conclusion also needs no parity assumption whenever at least one internal chord is present. Widths entering the gcd may be realized at different sets of four exits. Each individual comparison always fixes its own four exits.

## The U-turn identity

Fix a chord ac. Cut the circular coordinate at a, writing a=0 and c=s, with arc I=(0,s) and complementary arc J=(s,h) in clockwise order. Suppose I contains an exit E at t of type L, for definiteness. Assume J has an R exit z_late preceded within J by both types and an R exit z_early followed within J by both types.

For z_late reserve a path between an earlier L and an earlier R on J, using their intervening arc. From z_late go clockwise to a. For the rest of this path either continue on the rim from a to E, or traverse ac and return backwards to E. The two through configurations are simple and vertex-disjoint from their reserved companion. Their signed difference, chord alternative minus direct alternative, is

    (1+s−t)−t = 1+s−2t.

For z_early reserve an L-to-R arc entirely later in J. From z_early go backwards to c. Either continue backwards to E or use the chord to a and travel forwards to E. Now the signed difference is

    (1+t)−(s−t) = 1−s+2t.

These differences sum to two. The two normalized signed differences therefore sum to one. The argument transposes L and R. Four alternating exits on J suffice for either type of E. Three alternating exit runs on J also suffice when its first and third letters oppose the type of E. No modular coordinate on the rim is needed.

## At least six exit runs

If a chord has exits on both sides and either side has four alternating exits, use the identity. If neither side has four, each meets at most three global runs. With more than six global runs this is impossible. With exactly six, each side meets three complete runs, and none is split between the two sides. If J reads L,R,L, then I reads R,L,R; choose E of type R in I and apply the three-run version.

Thus unless coprime widths already occur, every chord has an exit-free side; its ends lie inside one gap between successive exits. All hidden sites of any nonempty gap are matched within that same gap. Its path together with their chords is connected, with two outgoing rim incidences and no other deficiency. There is an even positive number of sites. If there are two, an internal matching would duplicate the path edge. At order at least four the graph has more than the path's edges and hence a cycle, forbidden by its deficiency two. Thus there are no chords. In this chord-free case `NeutralRingStrip.md` provides a literal width-one switch for every non-strictly-alternating word, including under the stated parity hypothesis. For a strictly alternating word h=2m, its available forward two-arc totals are all even numbers from 2 to 2m−2. Hence the normalized gcd is one when m is odd, and is two when m is even (with at least four contacts of each type).

## Exactly four exit runs

Consider a chord that has exits on both sides. If one side is monochromatic, it is contained in one run, and the complementary side contains the three other complete runs. Their outer letters oppose the color of E on the monochromatic side, so the identity applies. If both sides are mixed and one contains three runs, choose E of the middle color in the other side. Again the identity applies. Otherwise both sides meet just two runs, and they cannot share a run since there are four globally. The chord ends must therefore lie in the two opposite gaps between different-colored runs.

Absent an identity, every chord either joins opposite transition gaps, or lies entirely within a single gap. A gap between successive exits **of the same run** consequently has every hidden site matched within it. The deficiency-two calculation rules out any such hidden sites. With at least four exits per type and two runs per type, some run has two physically adjacent exits. Choose one exit in each of the four runs and use their two alternating through pairings on the rim. Replacing the representative in the run by its adjacent site changes the signed normalized difference by one. These two fixed-contact comparisons again give coprime widths.

The single-run-per-type case can genuinely fail. The 1,5,5 theta of `NeutralRingChords.md` has no through switch at any four contacts, while satisfying the local cyclic deficiency bound.
