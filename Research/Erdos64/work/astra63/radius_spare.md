# Radius four allowing a further bivalent

31 December 2026 UTC. Computer-assisted strengthening of [the finite center test](center_radius.md). All incidence constraints here refer to physical simple graphs. No comparison to a least counterexample is required.

## 1. Result

Let G be finite and simple with two distinct vertices o,q. Suppose o has eccentricity at most four, q has degree at least two and every other vertex except o has degree at least three. Then G contains a cycle of length **4, 8 or 16**. The degree at the center o has no lower bound beyond connectivity.

In particular in any graph in the one-defect class the eccentricity of **every** vertex is at least five. This applies directly even when o is the only bivalent, by [the original center test](center_radius.md).

A useful cut formulation is the following. Suppose a nonempty set Z has all its vertices of degree at least three and every neighbor outside Z is either a or b. If a has at most one incidence into Z, then in \(G[Z\cup\{b\}]\) all sites other than b have degree at least three except possibly one of degree two. Thus in a graph excluding the three lengths it is impossible for all of Z to have distance at most four from b in this subgraph. This formulation requires the indicated internal distances after omitting a. It does not replace those distances by the ambient ones.

## 2. The marked test

In \(F=G-o\) mark all the old neighbors of o and assign level
\[
                    3-\operatorname{dist}_F(v,\text{marks}).
\]
Every mark requires two incidences in F, every unmarked site three. Deduct one from this requirement at q only. At an assumed failure there are no cycles of length 4, 8, 16 and no simple paths of length 2, 6 or 14 between different marks.

Use as seed a shortest path from q to a mark. For \(p=d_G(q,o)=1,2,3,4\) the path has p vertices of respective levels \(4-p,\ldots,3\). When p is one the seed is the single site q. The lower level available to other sites is always zero, regardless of p.

Whenever a site x of the current support K has too few incidences, apply the [different-destination rule](center_radius.md#2-why-a-deficient-site-has-one-of-the-listed-extensions). Explicitly, first allow every missing edge at x with both ends old. For any outside component touching x, point each unmarked site one step up, stopping at K or a mark. A crossing from the set flowing to x to a site flowing elsewhere supplies a path with fresh interior and a distinct old target or a fresh mark. The first step may itself be the crossing, and a site with destination x may see another old site directly. If no crossing exists, the component has no marks and no other contact. It is full since q was in the seed. It has radius at most three from x upon restoring x. This contradicts the earlier center test. In particular there is no circular invocation of the new degree allowance inside a smaller piece.

For endpoint levels a,b, all tested sequences first decrease by units to a bottom level \(j\in[0,\min(a,b)]\), use that level once or twice, and increase by units to b. The length runs from \(\max(1,|a-b|)\) through \(a+b+1\), omitting the zero-length option and a duplicated unit edge. The generator may also ask for a missing strictly ascending route at a site with no neighbor one level higher. This is always available by stopping the upward parent chain on reaching an old site or new mark. It uses just the strictly increasing rows of the same list.

## 3. Case certificate

The [generator](check_radius_spare.c) chooses the site at a support and supplies a proof for every option. For speed it uses path masks and a numerical weighting of branch sizes to decide which site to test. The [separate verifier](check_radius_spare.py) needs neither of these calculations. It checks the selected degree shortage or absence of an ascent, generates all targets and all permitted level sequences from scratch, then checks one of three items per option.

* A simple old route between the two old ends, closing the new path to a 4-, 8- or 16-cycle.
* Two vertex-disjoint old paths to marks from the different old ends, or one old path to a mark for a fresh marked end, giving total length 2, 6 or 14 on including the proposed extension. A path to a mark may have length zero.
* A recursive proof after adding the proposed path.

All rejection witnesses are checked as literal vertex lists. After receiving the option records at one support, the verifier reads and checks its recursive children in the same order. It fails on missing or surplus data. A complete finite proof with these checks suffices because every truly embedded support must have at least one embeddable continuation. No graph order, branch depth or degree cap is used to certify a leaf.

[Recorded replay](check_radius_spare.txt):

| Distance from q to o | Nodes | Largest tested order | Depth | Cycle refusals | Mark refusals |
|---|---:|---:|---:|---:|---:|
| 1 | 101,997 | 52 | 19 | 3,868,935 | 2,938,954 |
| 2 | 110,825 | 66 | 21 | 4,239,229 | 2,821,390 |
| 3 | 92,938 | 50 | 19 | 3,589,759 | 1,949,376 |
| 4 | 29,821 | 51 | 16 | 1,122,335 | 572,990 |

~~~sh
cc -std=c11 -O3 check_radius_spare.c -o check_radius_spare
for p in 1 2 3 4
do
  python -B check_radius_spare.py ./check_radius_spare "$p" || exit 1
done
~~~

The large binary stream is regenerated during replay. This is a written graph reduction and finite case verification, not an end-to-end proof-assistant certification.
