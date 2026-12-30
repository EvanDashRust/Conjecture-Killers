# Paying for arbitrary contacts of the seven short-cycle pieces

30 December 2026 UTC. A conditional finite descent for [the seven physical pieces of Vivian 247](https://github.com/EvanDashRust/Conjecture-Killers/blob/4ea25a71/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-247.md) together with uncovered vertices. This includes adjacent isolated triangles and genuine multiple visits to some of the other pieces. It uses a different smaller graph from [the Hall filter](six_types.md).

## Data

Take disjoint actual cells with selected unit seams joining different cells. Use the original drawings of [the six types](six_types.md#1-physical-setting-and-conclusion), triangle T, or an ordinary singleton U. At a polygonal piece use a seam at each port with no repetition of ports. Unused physical edges can be ignored. A singleton uses three or more distinct seam edges. The resulting comparison must have strictly fewer vertices than the relevant minimum, as it does when these are inside a graph attaining that minimum with at least one nonsingleton piece.

We give every incidence of a demand cell a nonnegative charge. The three supply types T, R4 and R5 require no charges. Collapse T to one vertex, and replace either R4 or R5 by a triangle with one seam per corner. Each supplies **zero or one extra physical step** in a lift of twice the length.

For demand pieces use a row of the following table. Each string is ordered by the ports in [the original list](six_types.md#1-physical-setting-and-conclusion). The replacement edges use a new local numbering. The placement string tells which replacement vertex receives each port. Digits in the last column are individual charges.

| Cell | Ports | Edges | Placement | Allowed charges |
|---|---|---|---|---|
| P | 01234 | 01 02 | 01122 | 11111, 02012, 02102, 11012, 12101, 20022, 22200 |
| X | 13456 | 01 02 | 01122 | 00011, 00101, 01010, 01100 |
| X | 13456 | 03 12 13 23 | 10023 | 10120 |
| X | 13456 | 03 12 13 23 | 13200 | 10210 |
| X | 13456 | 03 12 13 23 | 10032 | 11002 |
| X | 13456 | 03 12 13 23 | 12300 | 12001 |
| R2 | 2345 | 01 02 12 | 0112 | 0011, 1002 |
| R2 | 2345 | 01 02 12 | 0122 | 0110, 1200 |
| R6 | 2467 | 01 02 12 | 0122 | 0100, 1000 |

For P allow simultaneous rotation or reflection of both the placement and charges around the original pentagon. Leave each singleton U unchanged, charging \(1/2\) at each seam. These are local sufficient tests. No uniqueness of the profiles is intended.

## Supply criterion

For any two different demand incidences i and j joined through supply pieces alone, require
\[
                       b_i+b_j\le \text{number of supply pieces traversed}.
\]
Here b denotes the chosen charges. Direct seams between demand cells are included with zero intervening pieces. Count each supply polygon once. It suffices to test shortest lengths through the graph of supply pieces with specified incidence ends. Include two incidences of the same demand piece whenever they can be joined by such a segment.

**Claim.** Under this condition every simple circuit of the replacement graph of length k that is a power of two, including a parallel pair at two, lifts to one physical simple cycle of length \(2k\). Thus the full system cannot occur in a dyadic-free graph of order at most the unrestricted minimum. The exclusion also holds with at most one or two missing incidences, respectively, through the one-defect or two-defect minimum. In those versions impose the tests only on present seams and keep at least one piece that reduces order or another source of strict order slack.

### Verifying visits and compensation

All replacement sites have degree at least three before missing incidences. All circuits inside one replacement are triangles. Any other simple circuit visits a piece f times, using a system of f vertex-disjoint internal paths, possibly trivial. It uses \(2f\) different seam incidences at this piece. Thus \(f\le 2\) for the changing pieces, and \(f=1\) for each visited supply or singleton piece. Charge a transit of internal length l as \(l+1\), so altogether these prices count exactly the circuit length.

A supply turn can be lifted at exactly double its augmented price or at that price **after doubling plus one**. In T these two prices are 2,3. In R4 or R5 a turn between two distinct corners of its replacement triangle has augmented price 2 or 3. Every actual port pair has both 4 and 5 and both 6 and 7, including its outgoing seam. These choices are independent.

For each demand piece the following test holds. Write Q for the total augmented price of its visits and B for the sum of the charges at their incident ports. There is a physical system connecting the same used ports, with total augmented price in
\[
                               [2Q-B,2Q].
\]
It always has the **same pairing**. A singleton U incurs a deficit of one, as allowed.

For the finite test enumerate every pair of ports and every four-set with each of its three pairings. In the replacement graph enumerate the two corresponding simple paths, including just one when testing a single pair and allowing trivial paths at coincident assignment sites. Keep only vertex-disjoint systems and use all their augmented sums. Run the same test on the original at the original contacts. For each replacement sum require a successful range at the original pairing. The [finite verifier](check_turn_payments.py) implements exactly this recursion using sets of visited sites and a union test. Its [receipt](check_turn_payments.txt) checks the complete displayed table.

For example, at P with replacement edges 01 and 02 and assignment 01122, each end pair shares a corner and can lift its trivial visit by the actual one-edge path. A single visit between different end groups costs three augmented, hence needs six. The original longer arc option costs four or five, within two of the target. From the middle group to an end group a visit costs two augmented, and the original can give two or four depending on the pair. If both end groups are used in two visits, a shared-corner pair can use the short edge, leaving a three-vertex path on the remaining physical sites. These checks are included with all less symmetric assignments in the verifier.

Lift the demand pieces one at a time. Each pair of ports remains connected by its own path and the paths for separate visits remain vertex-disjoint, so this preserves a single simple cycle. Sum the actual deficits, each nonnegative and at most the paid sum at that piece. The intervening supply segments of the original circuit are disjoint on supply pieces, and the criterion gives total charge at most the number of supply pieces visited. Increase that many supply choices as needed to bring the total to \(2k\). With no demand pieces simply double all turns. This proves the claim.

Consequently the new multigraph is simple in a dyadic-free instance. In a version with up to two missing incidences, prune a possible leaf as in [the Hall reduction](six_types.md#5-the-comparison-closes). Its order is strictly smaller and its total deficit is at most the permitted number. This is the precise use of minimality.

## Family consequences

1. If the only nonsupply pieces are P and X, allow at most **two** exceptional contacts per such piece, at arbitrary positions. Suppose every other contact needs at least two intervening supply pieces to reach any different demand contact, and any two nonexceptional contacts require at least four. The test holds even if arbitrary exceptional pairs are connected directly. Indeed any two P sockets may be given zero simultaneously, using rotations of 02012 and 20022. On X every two may be given zero by the displayed rows. Bound other charges by two.
2. Alternatively choose 11111 for each P and any zero-one profile for each other demand piece, omitting U for now. Require every charged port to meet a supply piece and no two charged ports to meet the same supply piece. Each charge can now be paid by a separate supply piece. No adjacency restriction is placed between supply pieces themselves.
3. The same criterion can handle ordinary uncovered singletons. In particular they may be separated by a single triangle used by both at its two different corners. The two half charges add to one. This is a direct local application, not a proof that such separations exist.

All tests use only real incidence contacts and the explicitly specified smaller-order class. The remaining cases include closely clustered demands with no valid charge assignment in this finite list.
