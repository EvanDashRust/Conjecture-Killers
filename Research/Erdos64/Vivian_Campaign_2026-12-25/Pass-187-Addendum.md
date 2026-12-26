# Pass 187 addendum — complete two-rail spectrum from the two-ear tests, without pruning

Dec 26, 2026 UTC. Strengthens the last section of [Pass 187](Pass-187.md). The four-extreme and phase statements remain useful structural constraints, but **the complete terminal-price congruence does not require removal of any ears**. This is an exact arithmetic/physical lifting statement for the pure two-rail system, not minimum-degree-three host closure.

## Line matching parity lemma

Let S be a finite even set of distinct points on a line, with coordinate z. For every perfect matching M, form W_z(M)=sum of the absolute coordinate differences for its pairs. For any positive modulus h, exactly one residue has an odd number of perfect matchings giving that residue. It is the residue of the adjacent matching: pair the first two points in line order, then the next two, and so on. The empty set gives price zero.

Proof by a weight-preserving involution. In the line order remove the initial adjacent pairs of M, stopping at the first remaining pair of consecutive sites u,v that are not paired to each other. Their partners a,b are distinct and both later than u,v. Replace ua and vb by ub and va. The weight is unchanged exactly, since a,b each lie after u,v and the sum is (z_a+z_b)-(z_u+z_v) in either matching. The same initial adjacent pairs are retained and the first nonadjacent pair remains u,v, so the operation is an involution without fixed points. Only the fully adjacent matching is unpaired. Taking parity on every residue proves the lemma. No sign convention about the two coordinate orders is needed.

## Full two-rail theorem

Use the same disjoint rails and private extra ears x_i,y_i of positive prices p_i as Pass 187. Suppose h divides every detour difference

```
D_ij = p_i+p_j+|y_i-y_j|-|x_i-x_j|.
```

Then every simple A-terminal path in the graph consisting just of the two rails and these ears has price congruent to the bare A length modulo h, **including paths using exceptional extreme ears**. No bound on the number of ears, and no assumption 2p_i=0 modulo h, is needed.

Take any even subset S of ear indices. For every perfect matching M on S the pair identities imply

```
W_x(M) = W_y(M) + sum_(i in S) p_i     (mod h).
```

Thus their residue distributions are translations of one another. Apply the line matching parity lemma in each order: writing M_x and M_y for their respective adjacent matchings gives

```
W_x(M_x) = W_y(M_y) + sum_(i in S) p_i   (mod h).
```

Now let S be precisely the ears used by a simple A-terminal path. Every ear is traversed in full (its interior is private in this subgraph); the number used is even since each changes rails. Along A the path necessarily consists of the initial prefix, the final suffix, and the segments between the second and third used contact, fourth and fifth, etc., in A order. Indeed each used contact must have exactly one A incidence in the path (except a contact coinciding with an original endpoint, interpreted as a zero-length prefix/suffix), and a rail segment between used contacts cannot pass through another used contact. Starting at the left endpoint forces this alternating set of chosen and omitted segments. Along B the used segments necessarily pair consecutive used B contacts, starting with the first two; neither B end can support an incomplete excursion. The *order in which the path traverses these segments* may be arbitrary and some may be reversed, but their physical lengths are fixed.

Consequently its gain over the bare A price is exactly

```
sum_(i in S) p_i + W_y(M_y) - W_x(M_x).
```

This is zero modulo h by matching parity. The argument includes S empty, and never requires M_x union M_y by itself to form the prescribed connected path; we started with an actual simple physical path and read off its lengths. Conversely every two-ear detour is itself an actual A-terminal path. Therefore, allowing a zero gcd where all differences are zero,

**gcd of the entire A-terminal price difference spectrum = gcd of the two-ear detour differences.**

This supersedes the pruning requirement for price congruence in Pass 187. The ≥5-ear phase theorem still independently shows nonextreme 2p_i divisibility, a common phase, and residue-run ordering, but these are not needed for exact full-gcd reduction. In particular a potentially exponential simple-path spectrum of any such pure two-rail piece has its exact difference gcd from just O(k²) detour evaluations. Short-menu extraction when g≤2 remains the same, at the same actual original terminals. Reintroducing other edges or attaching ears that share interiors is not justified by this lemma; nor does it solve prescribed source-tip selection or guarantee a good gcd in the actual host.

## Controls

`TwoRailFullSpectrumControl.js` includes the earlier controls plus 1,000 forced cases with two non-good extreme ears (all satisfy the pruned theorem), direct literal simple-path enumeration in 2,092 systems, 20,000 additional random attempts at a full-spectrum counterexample, and a generator solving the all-pair modular constraints using the first ear as an anchor. The latter produces 2,231 congruent systems of which 2,183 have at least one bad extreme; all 50,706 literal full-spectrum paths have the stated congruence even before pruning. No counterexample. Additionally 500 line systems at varying moduli, 113,208 perfect matchings enumerated, all agree with the exact parity lemma. The proof above, not the finite samples, yields full congruence. No unrestricted solution or new Lean verification.
