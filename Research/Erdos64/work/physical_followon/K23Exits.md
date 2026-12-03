# A kernel K₂,₃ forces two unit exits

Fix a global maximum cut in the simple triangle- and square-free cubic substrate with private unit, length-two and length-three kernel links. Suppose the specified cut has no crossing or two-mate C8. Consider an ordinary K₂,₃ subgraph of the simple kernel, with poles x,y and intermediate branches p₁,p₂,p₃.

Each of its three physical x–y arms has length between two and six, of the same parity as the others. If they are even, avoiding pair sums four and eight leaves only (4,6,6) and (6,6,6). Two length-six arms contain three consecutive distinct heavy links, which force a two-mate C8. If the arms are odd, mixing three and five gives a crossing C8. Three length-five arms each consist of a weight-two and a weight-three link. The poles have complementary numbers of incident heavy links summing to three. A three-heavy pole is impossible by the forced-mate argument, and a pole with just one heavy here would have signature (3,2,2), impossible since the branch plus its four marked neighbors/subdivision sites needs an internal mate and has no admissible same-color nontriangular pair. Thus all three physical arms have length three.

Write these arms x–Aᵢ–Bᵢ–y. On arm i exactly one of Aᵢ,Bᵢ is a port pᵢ (an original kernel branch), and the other is a marked site mᵢ. Call two arms equally oriented when both ports are A sites or both are B sites. Any two same-colored marks share x or y, so they cannot be matched to one another. The eight-site block therefore has three outgoing matching edges and at most three outgoing crossing edges, one available at each port. Its maximality forces equality. In particular there is no additional direct crossing edge between its ports. Flipping all eight sites is tied and yields another global maximum cut.

If the external kernel link at pᵢ is nonunit, its first exterior site qᵢ is marked. Its mate must be in the block, since otherwise the tied flip would create two monochromatic edges at the cubic site qᵢ. Color compatibility permits only mⱼ from an arm equally oriented with i, and j=i would form the triangle pᵢqᵢmᵢ. Hence each such exit produces a private one-mate ear pᵢ–qᵢ–mⱼ with j≠i.

Suppose two ports pᵢ,pₖ have nonunit exits. Their orientation must agree: otherwise both orientation classes would contain at least two of the three arms. Label the poles so pᵢ,pₖ are A sites adjacent to x. The two respective mates mⱼ,mₗ are distinct B sites adjacent to y. The exterior first sites qᵢ,qₖ are distinct. If they coincided, the tied flip would make two edges incident to their common cubic site monochromatic; alternatively, the common site and x would give a crossing C4. Now the cyclic order

$$
p_i,\ q_i,\ m_j,\ y,\ m_l,\ q_k,\ p_k,\ x
$$

is a simple C8. Even if j=k or l=i the two sites on each arm are distinct, since the ports are A sites and the target marks are B sites. Its only matching edges are qᵢmⱼ and qₖmₗ. Thus at least two of the three ports have unit external links. A possible remaining nonunit exit must be at a member of an orientation class of size at least two. A link cannot use two of the same block's ports.

The internal crossing-path spectra depend only on the positions on the physical arms:

| Distinct sites | Lengths of simple internal paths |
|---|---|
| Aᵢ and Bᵢ on one arm | 1, 5 |
| Aᵢ and Aⱼ on distinct arms, or Bᵢ and Bⱼ | 2, 4, 6 |
| Aᵢ and Bⱼ on distinct arms | 3, 5, 7 |

For distinct arms a path goes either directly by one pole or through both poles using the third arm. For sites on the same arm it either uses their common edge or detours through one of the other two arms. In particular a single forced nonunit ear makes local cycles of lengths five, seven and nine, each with one mate; the crossing cycles inside the three-arm theta have length six. Those edges alone do not force an eligible dyadic. The unit-exit conclusion concerns this specified maximum cut and requires no leastness.
