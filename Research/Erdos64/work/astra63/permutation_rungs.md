# A path using many rungs in arbitrary permutation order

Let two disjoint finite paths be the top and bottom rails. Suppose
there are n disjoint rungs, each a path from one rail to the other
with interior off both rails. Their endpoints are all distinct and
the orders on the two rails are arbitrary. There may be extra sites
on the rails. Paths are simple.

**Theorem.** For n ≥ 2 there is a path between the two ends of
the top rail that traverses at least n^(3/4) / 4096 whole rungs.
It stays in the union of the rails and the rungs.

This gives a polynomial bound with no assumptions on lengths,
degrees or cycles. Whether one can get an absolute positive
multiple of n remains open here. The proof is self-contained.

## A local way to change the path

Divide each rail into m consecutive vertex-disjoint blocks with
at most t = ⌈n/m⌉ rung ends each. We take 1 ≤ m ≤ n. Start with
the whole top rail as the current path. Call all blocks active.
At each step the active top blocks occur whole on the current
path, each in one direction, and the active bottom blocks miss
the path entirely. Keep only rungs between active blocks for
possible new use. Earlier traversed rungs have both blocks
inactive.

Orient the current path from its first end to its last. Each
active top block has an ordered list of bottom block names,
one for each retained rung, in the order encountered on the
current path. Read the top blocks in that same path order.
A repetition in one list immediately gives a change. Take its
two rungs, replace the top section between them by those rungs
and the bottom section between their ends, and retire both
blocks.

For other changes use one pair of entries in each of some
distinct top blocks. Write a→b for a pair seen in that order.
Remove the section between the two top rung ends in each such
block, keeping both endpoints, and put in the two rungs.
In the tests below every bottom name used occurs exactly twice
among these pairs. Join its two rung ends by the intervening
section of that bottom block. Retire all top and bottom blocks
used by the change.

Here is the exact connectivity test. Formally close the current
path by an extra edge between its ends. Write the chosen pairs
in cyclic order as a_i→b_i. After the replacements, the graph
on the named bottom blocks with edges

    b_i — a_(i+1)

(indices cyclic) must be connected. Indeed each edge represents
the untouched arc from a cut to the next cut with its two
rungs. The arcs are disjoint, including when cuts are in adjacent
blocks. Each bottom section connects exactly its two incident
ends, so the abstract graph is 2-regular, allowing loops and
parallel edges. Connectivity gives one simple physical circuit.
Removing the extra edge recovers a path between the original
ends. It still contains all earlier rungs and every unused
active top block whole. The orders of the remaining blocks
and the directions they are read may change. We always read
them afresh.

## Three tests with few blocks

Assume no change is available using at most four top and four
bottom blocks. Every list has distinct names, and every directed
pair a→b occurs in at most one list. Indeed two identical pairs
in different lists give two parallel edges in the connectivity
test. In particular a given unordered pair can occur together
in at most two lists, in opposite orders if twice.

Write λ(x,z) for the unique top block containing x before z,
when it exists. These labels have the cyclic order of the
current path closed by the extra edge. We use two more tests.

* Suppose a label c contains z before z', and y→z, y→z'
  have distinct labels different from c. In cyclic order after
  c the label of y→z' must come before that of y→z.
  Otherwise the pairs z→z', y→z, y→z' in that order give a
  triangle in the connectivity test.
* Suppose x→z, y→z, y→z', x→z' occur at four distinct
  labels, for distinct x,y,z,z'. Then the four labels must
  follow this cyclic order or its reverse. To check, number
  these pairs 1,2,3,4 in the displayed order and start at 1.
  In orders 1234 and 1432 the test gives two doubled edges.
  In each of 1243, 1324, 1342 and 1423 it gives a single
  four-cycle.

We record a consequence of the second test. Suppose two
different rows x,y both point to three common columns 1,2,3
at six distinct labels. Rows and columns here are distinct
bottom block names. Then the cyclic order of the three labels
in row x is the **reverse** of the order in row y.

Indeed write A_i = λ(x,i), B_i = λ(y,i), cutting the order
at A_1. For each of j = 2,3 the four-label test forces

    A_1 < A_j < B_j < B_1   or   A_1 < B_1 < B_j < A_j.

If the alternatives differ for j = 2,3, the two rows have
opposite cyclic orders directly. If both use the first
alternative, the intervals [A_j,B_j] must be nested by the
test on 2,3. Their left endpoints and right endpoints occur
in opposite orders. The second alternative is the reflection.
This proves the consequence. In particular three rows and
three columns cannot have all nine labels distinct, since
three cyclic orders on three objects cannot be pairwise
opposite.

## Repeated labels

Fix three distinct rows x,y,w and take all columns z such
that x→z, y→z, w→z exist at three distinct labels. A column
differs from each row since the lists have distinct names.

No label occurs in two different rows among these columns.
Otherwise, for instance, it contains x before z and y before
z' with z before z' after renaming. It also contains x before
z', contradicting distinctness in column z' by uniqueness
of the label of x→z'.

Fix the label c in row x and restrict to columns with this
label there. If a label c' in row y repeats on three of these
columns, their order in c' reverses their order in c, by the
two-pair test. The labels in row w there must be distinct,
since each pair of the columns is together in both c and c'
and cannot occur together in a third list. By the three-pair
test the w labels in cyclic order after c must reverse the
order of those columns in c. They must also reverse the order
in c' when read after c'. This is impossible since changing
the starting label preserves cyclic order. Thus any y label
occurs at most twice on this restriction, and likewise for w.

If there were seven columns with label c in row x, we could
choose three with distinct labels within each of y and w.
Choosing one excludes itself and at most one other for each
of the two rows. The three-pair test orders both sets of three
labels after c in the reverse of their order of columns in c.
This contradicts the opposite cyclic orders just proved for
the six labels of y and w. Hence every label occurs at most
six times in any row of the original three-row array.

Finally if there were 33 columns, we could choose three
with all nine labels distinct. Each choice excludes itself
and at most five other columns in each of three rows, hence
at most 16 columns. This too is impossible. Thus the number
of columns for any fixed triple of rows is at most 32.

## Counting and iteration

Let S denote the number of retained rungs. Let d_z count the
number of rows x pointing to z. There are at most m rows and
at most m columns, and each top list has at most t entries.
Let D be the sum of the d_z. Counting pairs in lists of sizes
s_i, padding by zeros to m terms, gives

    D = Σ_i binom(s_i,2) ≥ S²/(2m) − S/2.

At a column z at most t rows have any specified label. The
number of unordered triples with distinct labels there is
at least (d_z − 2t)_+³ / 6, by choosing the rows successively
and dividing by six. Here a_+ = max(a,0). The column bound
for each triple and convexity therefore give

    m (D/m − 2t)_+³ ≤ Σ_z (d_z − 2t)_+³
                     ≤ 6 · 32 binom(m,3) ≤ 32 m³.

Thus if there is no indicated change then

    D/m ≤ 2t + 4 m^(2/3).

For n ≥ 2^16 take m = ⌊n^(3/4)/8⌋ and write R = n/m.
Then R ≥ 8 n^(1/4) ≥ 128 and 4 m^(2/3) ≤ n^(1/2) ≤ R²/64.
As long as S ≥ n/2, the lower estimate gives

    D/m ≥ R²/8 − R/4 > 2(R+1) + R²/64,

a contradiction since t ≤ R+1. The first inequality uses
monotonicity of S²/(2m²) − S/(2m) for S ≥ n/2.
Consequently a change using at most four blocks on either
rail is available whenever at least n/2 rungs are retained.

Such a change gains at least two rungs in the path and
retires at most 8t ≤ 16n/m rungs from possible future use.
Thus at least m/32 changes can be made, giving at least
m/16 ≥ n^(3/4)/256 rungs. For 2 ≤ n < 2^16 simply replace
one top interval using any two rungs and the intervening
bottom interval. This gives the stated uniform bound.

## Small independent checks

Run `python3 permutation_rungs_check.py` in this directory. It traces
physical paths for the small cyclic tests and checks all 120 cyclic
orders of the six distinct labels in the two-row test. Of these,
114 give an immediate four-cut switch and the remaining six
require opposite orders. This check supplements the argument
and does not extrapolate the theorem from small permutations.
