# The fifth distance layer contains no five-site path

31 December 2026 UTC. This is a partial extension of [the radius-four result](center_radius.md), using the [path to a different destination](center_radius.md#2-why-a-deficient-site-has-one-of-the-listed-extensions) with one additional level. It does **not** exclude a nonempty fifth layer or settle the radius-five problem.

## 1. Claim

Let G be a simple graph with no simple cycle of length 4, 8, 16 or 32. Let o be a site at distance at most five from all sites. Suppose every site other than o has degree at least three. Then the sites of distance five from o contain **no simple path on five vertices**. There is no degree bound at o or in any tested configuration.

We use a local version. In a simple graph F with those same cycle exclusions let M be a mark set, with no simple path of length \(2,6,14,30\) between distinct marks. Suppose a path of five distinct positions, each of distance four from M, is present. It is impossible that the following hold within distance 92 of its first position:

* marks have degree at least two,
* unmarked sites have degree at least three and are within four steps of M.

Deleting o and marking all its old neighbors gives the claim immediately: a forbidden path would close with the two real edges to o.

## 2. Moves at the fifth layer

Use the initial path itself on five sites, with level zero at each position, where level means \(4-\operatorname{dist}_F(v,M)\). Every tested support is a connected real subgraph K containing that path, of order at most 84 by the check below. It need not be induced. The initial path need not be induced or longest. Marks have level four, and the levels at the ends of any edge differ by at most one.

At any support we may choose either of the following tests if its hypotheses hold.

1. At a site x below level four where there is no represented neighbor one level higher, insist on a path from x rising at every step, until the first visit to another old site y or a new mark y. Such a choice exists by following a shortest path to M. Every internal vertex is new. For target level b and starting level a this only uses \(b>a\) and length \(b-a\).
2. At any site x of insufficient degree in K, insist on an extension from x with new interior to a different old site or a fresh mark. As before every such tested path is of the form
\[
  \max(1,|a-b|)\le l\le a+b+1,\qquad
             \lambda_j=\max(a-j,b-l+j),\qquad 0\le j\le l ,       \tag{1}
\]
where a and b are the endpoint levels, using four for a fresh mark. An already present edge is omitted among the unit options.

Here is the justification that at least one option in test 2 exists. An unused old edge already works. Otherwise take a component outside K receiving an edge from x and choose one upward parent at every unmarked site outside K in the relevant ball. Stop at a mark or any old site, with old sites themselves given their own names. Sites whose chosen trajectories reach x are unmarked and within a steps of x. An edge from this region, counting x itself, to a different destination gives the required path. Follow backward parent edges, take the crossing, and use the other trajectory to its destination. A direct hit of an old y is permitted. There is no intersection between trajectories with different destinations. The levels have the form (1), allowing an equal-level crossing.

With no such crossing the whole outside component is unmarked, has no other contact and is within four steps of x. In the graph on this component and x all the sites other than x have degree at least three, contradicting [the radius-four theorem with x as center](center_radius.md#1-claim). The order of that graph is not being compared with an unrestricted minimum. These steps are local, since K lies within 83 steps from the starting site, and the two parent parts and the crossing use at most \(4+1+4=9\) more. In particular all neighbors of the sites flowing to x are in range. No assumption about a missing degree at any terminal of another block has been used.

## 3. Finite certificate

The [proof generator](check_fifth_layer.c) takes test 1 first whenever available. Only these tests are needed to obtain the initial ascending arms, with any actual sharing of old suffixes allowed. Otherwise it uses test 2. The body of the check follows [the radius-four stream](center_radius.md#3-finite-certificate-and-independent-replay). The high bit in each selected-site byte indicates test 1.

The [separate verifier](check_fifth_layer.py) checks the premise of each test. It enumerates all possible y and level sequences (all bottom levels, appearing once or twice), keeping only straight ascents for test 1. For every option it checks **one explicit entry** from the regenerated proof.

* An old simple path from x to the old y, giving a prohibited cycle on adding this new passage.
* Two disjoint old paths from x,y to marks whose total with the passage gives a prohibited marked length. For a fresh y only the old path from x is needed.
* A verified recursive proof in the extended support with new positions named consecutively.

Thus each refusal is checked by edge membership, actual lengths and disjointness. The generator uses a weighted heuristic only to choose an underfilled site, and caches old routes with masks to find disjoint witnesses. Every rejection must still present explicit old routes. The verifier sees no mask or claim of infeasibility in place of a path. It checks all options in increasing order of y, fresh last, and then in order of length. After reading all the option records at a support, it checks the child proofs in that same order. A missing child, a branch stopped on storage bounds or an unsupported refusal cannot certify a search.

[Generator and verifier receipt](check_fifth_layer.txt):

| item | count |
|---|---:|
| distinct search nodes, with separate branches counted separately | 112,110 |
| greatest support order | 84 |
| greatest recursion depth | 22 |
| recursive children | 112,109 |
| explicit cycle refusals | 10,422,982 |
| explicit marked-path refusals | 2,687,516 |

~~~sh
cc -std=c11 -O3 check_fifth_layer.c -o check_fifth_layer
python -B check_fifth_layer.py ./check_fifth_layer
~~~

As the full finite tree closes, a true starting path could be followed to an impossible support by the two move rules. This proves the assertion by a written reduction and a computer-assisted case check. It is not an all-order formal verification of the original conjecture.
