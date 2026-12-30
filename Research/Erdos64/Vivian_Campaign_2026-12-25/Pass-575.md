# Pass 575 — amplified exterior switches and typed implication kernels

30 December 2026 UTC. Strengthens the actual smaller-comparison transport result of [Pass 574](Pass-574.md) in two directions. A finite-cost comparison that is possible only on sufficiently large subfamilies still forces a positive density of double-sided pair witnesses, computed in their original pair-removal exteriors. In the mixed-bit case, the Boolean obstruction has an exact alternating kernel; a rank-two theta is not enough. Congruence and same-scale line tests give additional physical restrictions. No unconditional vertex ceiling is claimed.

## 1. Amplification to many exterior pairs, even if a two-copy comparison is too costly

Use the true one-defect minimum N as in Passes 573–574. Consider k distinct bases x_i of genuine private same-menu slots A to a single actual receiver y. All selected open interiors are private. For indices i,j write H_{ij} for the original exterior obtained by removing **only those two** slot interiors and edges. In particular all the other original slots are still present, with their proper degrees. Define two relations on the bases, using actual simple paths in that fixed pair-removal exterior:
~~~
     B_0(i,j): T_{H_ij}(x_i,x_j) contains a power of two,
     B_2(i,j): T_{H_ij}(x_i,x_j)+2 contains a power of two.
~~~
Include powers 1 and 2 as tiny witnesses where allowed in Pass 574. Let B be the simple graph of pairs satisfying both relations. We are not asserting the two power witnesses can use the same path, or even the same dyadic scale.

Assume there is a finite integer r>=2 such that for **every** selected subfamily F of r bases both uniform transport experiments of Pass 574 are licensed:
* all bases identified with the new core pole (access bit 0);
* all bases attached by actual unit leads (access bit 1).

The replacement cores and receiver connector charges in these two experiments can differ. Each must give a complete transit menu contained in the common old A, have a genuine strict smaller-order comparison, and pass the exterior degree guard. This is not an assumption that a two-record replacement already fits. If the replacement cores have bounded order C and each removed private slot contributes at least one open vertex, taking r>C+2 suffices for the order part using the source's displayed order formula (enlarge r for any permitted fixed receiver spine). The degree and menu parts still need to be checked, e.g. in the balanced bank of Pass 573. For the one-lead same-core transport of Pass 574 §3, r=2 works under its stated guard.

**Claim.** Put R=R(r,r), the usual two-color clique Ramsey number. Then
~~~
                      alpha(B)<R,
        |E(B)| >= ( k^2/(R-1) - k ) / 2 .                  (1)
~~~
One can use the elementary bound R<=binom(2r-2,r-1), from the standard recursion selecting a vertex and considering its two color-neighborhoods.

Proof: suppose a set S of R bases is independent in B. Each pair in S is missing at least one of B_0,B_2. Color it by one missing type, breaking a double absence arbitrarily. A monochromatic r-clique F has every pair missing the same type. Carry out the corresponding uniform actual transport comparison on exactly F, with bit 0 if type 0 missing, bit 1 if type 2 missing. Pass 574 gives a forced actual power witness between two distinct bases of F in its original exterior H_F, shifted by 0 or 2. But H_F is an actual subgraph of H_{ij} for that pair: it removes more selected cores, not fewer. So that very path was among the pair-removal paths, a contradiction. The proof is independent of how often the path visits the receiver; it does not traverse a removed body or combine witnesses. The second bound in (1) follows, for example, by the random-order independent-set argument, which gives alpha(B)>=sum_v 1/(deg v+1)>=k/(2|E(B)|/k+1). Thus the result is a genuine positive pair-density bound at fixed r, albeit with a possibly extremely small coefficient.

This amplification matters when the replacement type is larger than a single stopped core, so only a size-r or larger physical subfamily can afford it. It does not infer a type-specific replacement core from an arithmetic menu. It also cannot certify either degree guard by counting bare paths alone.

### Switch/spread consequence

Write d_{ij},p_{ij} for the min and max of the actual pair-removal menu T_{H_ij}(x_i,x_j) wherever it is nonempty. Every edge of B has either two actual path prices differing by two or
~~~
                          p_ij+2 >= 2 d_ij.                 (2)
~~~
Indeed if the opposite strict inequality holds, [d_ij,p_ij+2] contains at most one power. The two relation witnesses must use that same power, so their actual path prices differ by two. Consequently a large eligible bank has a positive density of such switch-or-spread pairs, not just one abstract implication cycle. In particular if all pair-removal menus have p+2<2d and exclude difference two, the bank has fewer than R members.

The pair-removal formulation is important: H_F usually changes when the transported subfamily changes, and can contain fewer of the other stopped pieces. Both witnesses in (2) live in the *same* H_{ij}, not necessarily in the actual H_F of some other comparison, and not necessarily in a private bare side. Thus (2) supplies candidates for physical local switch proofs; it does not yet extend Mabel's same-label gate congruence law to those candidates.

## 2. Modular restrictions on the actual pair-removal relation

These are arithmetic screens on true path menus, not a replacement for the physical privacy tests.

If all path lengths in one pair menu are multiples of g>2, then the pair cannot be in B. If g has an odd factor, a positive multiple of g cannot be a power of two, so B_0 is missing. If g is a power of two at least four, a positive multiple of g plus two cannot be a power of two, so B_2 is missing. In fact if g is divisible by four and all actual pair lengths are greater than two, *any one residue class modulo g* precludes a double-sided relation: the powers in both shifted sets would be divisible by four and differ in residue by two. This supplies an alternative to the small-spread assumption of (2). For a pair with path length two excluded, the same screen modulo four works even without lower bounding the minimum by three: length-one tiny witnesses cannot give a second hit on a different offset at that residue, and the only potential residue-two tiny hit would be length two itself.

Thus if all pair-removal menus in a bank are each congruent modulo four, with length two excluded, and the uniform comparisons in §1 hold, the bank has size <R. The residue classes may differ from pair to pair. The condition that the paths have one congruence class must hold for the **whole actual pair-removal menu**, not for just an unrelated fixed gate interval. One can also use the multiples-of-g version above, with a separate modulus per pair.

In the stronger mixed-interface case of Pass 574 §4, if a two-base comparison is licensed with every sum of two access bits 0,1,2, then its one exterior menu must hit powers at all three offsets. If lengths one and two are excluded as in that pass, this immediately rules out a single parity class. More generally if that menu has a fixed residue r modulo an odd g, the powers of two modulo g must contain three consecutive residues r,r+1,r+2. Thus if g has a divisor m>=3 whose power orbit has no consecutive triple, it is excluded. In particular:
* For m=2^j-1 (j>=2), the orbit is exactly 1,2,4,...,2^(j-1). There is no triple, including around the modulus because zero is absent.
* For m=2^j+1 (j>=3), the orbit consists of the positives and negatives of 1,2,...,2^(j-1). Here the two middle adjacent values 2^(j-1),2^(j-1)+1 have their next neighbors at distance at least two, and the only other possible adjacency is at the ends of the two power lists. There is no consecutive triple. The case j=2 (modulus five) is deliberately not included.

This also excludes every odd modulus divisible by three, seven, seventeen, thirty-one, and the continuing stated families. A finite odd modulus in which powers of two fill the nonzero residues need not be excluded by this argument. We do not conclude that arbitrary local moduli >2 are impossible.

## 3. Exact reduced typed obstruction (background refinement, independently checked)

In the all-bit comparison of Pass 574 §5 the implication formula assigns bits to real bases: E_0 forbids 00, E_1 enforces equality, E_2 forbids 11. Contract each connected component of E_1 to one vertex, retaining E_0 and E_2 with their original type, including loops and parallel edges. The formula is equivalent after this contraction. Do not delete a mixed parallel pair or simplify a loop to an ordinary edge. Call the reduced types c=0,1 for a clause forbidding (c,c), so the corresponding old physical type is s=2c.

The independent background audit supplies three useful exact facts.

* A loopless bipartite reduced graph is satisfiable by assigning opposite bits along every edge, regardless of type. In particular an unsatisfiable component contains an odd cycle, counting a loop as length one.
* Every tree or unicyclic component is satisfiable. Choose opposite bits along an even cycle. For an odd cycle choose one edge's allowed equal bit and alternate along the remaining edges. For a loop this is just that forced bit; parallel pair is even. Extend the attached trees outward, because each typed edge has at least one permitted child value for either parent. Thus an unsatisfiable component has cycle rank at least two and is nonbipartite. Equality contraction can be done by contracting a forest and deleting the remaining equality edges; it cannot increase the cycle rank. In particular original pseudoforests are excluded rather than just forests when each pair is assigned one relation.
* A reduced literal implication from bit 0 to 1 uses a type-0 edge; from 1 to 0 it uses a type-1 edge. Every implication flips the bit. Unsatisfiability is equivalent to two opposite typed odd closed walks at one reduced vertex: one starting and ending with type 0, the other starting and ending with type 1, with alternation along each walk (not cyclic alternation at the seam). These witness the two implications between the opposite bits.

Use implication paths that are simple at the level of literals to keep the finite evidence short. To reconstruct the original exterior evidence, expand the equality connections only where needed between consecutive typed edges in a contracted class. Equivalently work directly in the original implication graph with equality steps that preserve a bit. Record an actual ordered exterior path and its exact power offset for every chosen edge. Neither the walk nor these equality expansions imply pairwise disjoint physical paths.

### Exact path projection and rank-two topology

There is a further structural sharpening. Take a typed **thread** with fixed ordered endpoints u,v; its interior variables have no other constraints in the chosen relation subgraph. Project its constraints onto the two endpoint bits. If the edge types c_1,...,c_l alternate, the exact endpoint relation is all four assignments except (c_1,c_l). If two consecutive types agree, set their common interior vertex to the opposite bit; this removes the link between the two sides, both of which can be filled outward for either prescribed endpoint. Thus in this case the endpoint relation is full. For the alternating case, choosing the left bit c_1 forces successive opposite bits until the right end, giving the forbidden pair. If the left endpoint starts with the other bit, its first constraint places no restriction; induction from the right, or composition with the first relation, gives both right values. This proves the assertion including a one-edge thread.

In an inclusion-minimal unsatisfiable reduced subgraph, a leaf can be assigned after the rest, so min incidence degree is at least two. Any degree-two vertex incident with two distinct edges of equal type likewise can be removed (assign it the opposite bit regardless of neighbors), so each unbranched thread consists of alternating types. A single loop is counted twice in degree and is a unary forcing edge, not two distinct edges. If the connected core has cycle rank r>=2, sum_v(deg v-2)=2r-2, hence at most 2r-2 branch vertices of degree at least three. Suppressing ordinary degree-two threads leaves at most 3r-3 links (including loop threads); record their exact endpoint constraints, not a conflation of signs.

This particularly distinguishes the possible rank-two cores:
* One degree-four branch vertex, two returning threads: the figure-eight (loops allowed). It is unsatisfiable exactly when the two threads are odd alternating cycles forcing opposite bits at that branch.
* Two degree-three branch vertices joined by three threads: the theta (parallel links allowed after suppression). Each thread can forbid at most one endpoint assignment, so three of them cannot exclude all four. **A rank-two theta is always satisfiable.**
* Two degree-three branch vertices, each with one returning thread and with one connecting thread: the barbell. It is unsatisfiable exactly when both returning threads force bits, and the connecting thread is alternating and forbids that forced pair.

These are all possible connected rank-two multigraph cores after removing attached trees and suppressing degree-two sites: either one vertex has excess degree two or two vertices each have excess one. This yields a precise physical target for a small surviving obstruction: two opposite forcing odd cycles with a constrained connecting corridor, not an arbitrary theta. At higher cycle rank no such classification is asserted; in particular it is false that every unsatisfiable reduced graph must contain a rank-two unsatisfiable subgraph (a triangle with all edges doubled in opposite types has cycle rank four and every single clause is essential).

## 4. Same-scale witnesses on a genuine fixed line

The preceding odd-walk certificate gives one more geometric filter when its actual exterior witnesses all lie along **one fixed simple physical path**, i.e. the length of each selected witness equals the absolute difference of the endpoint coordinates on that path. We do not assume this property from a logical matching or from separate support sizes.

Work before equality contraction and use actual literal implications. An opposite-bit implication walk is closed in its base coordinates. On every E_s edge choose its physical witness of length D_e-s, where s in {0,1,2}, D_e a power at least four. An E_1 step preserves the bit; E_0 and E_2 steps flip it. The flip types alternate when ignoring the equality steps. The number of flips is odd. The number of equality steps is even on a closed coordinate walk: the sum of the actual traversed edge lengths is even by parity of the coordinate differences, and D_e-s is odd exactly for s=1. Hence the full walk length l (number of relation edges including equality) is odd. The sum of its nonnegative shifts is
~~~
       sum s = l-1       for a 0-to-1 opposite-bit walk,
             = l+1       for a 1-to-0 opposite-bit walk.
~~~
If sigma_e is the sign of the coordinate movement, closure is the exact equation
~~~
                         sum sigma_e D_e = sum sigma_e s.   (3)
~~~
In particular if all the chosen powers on such a walk are the same D, the left side is a nonzero odd multiple of D, while the magnitude of the right is at most l-1 or l+1. So a 0-to-1 walk takes at least D+1 steps, the opposite walk at least D-1 steps.

If both contradictory directions can be witnessed in a same-power line-supported implication subgraph on k base variables, choose the shortest literal paths in that subgraph (at most 2k-1 steps). It follows that
~~~
                               D <= 2k-2.                   (4)
~~~
This excludes a sparse same-scale exterior implication obstruction on such a line. For varying powers all at least H, with H itself a power, (3) still implies that whenever the shift sum is <H, both signed sums must vanish since the left is a multiple of H. In particular the multiplicity of the actual smallest power in that walk is even by reduction modulo twice that power. Odd walk length in this short case therefore requires genuinely mixed scales. This is a sign/scale restriction, not a method to concatenate overlapping physical path witnesses into a simple cycle. The path comparison must verify the fixed line coordinates, and the argument does not apply to arbitrary routes of equal price whose projection to a chosen line is not exact.

## 5. Controls and frontier

[check_pass_575.js](check_pass_575.js) and [receipt](check_pass_575.txt) contain independent abstract tests. All 8,190 two-type thread words of lengths one through twelve agree with the endpoint projection formula. Across 4,164 typed multigraphs on up to three sites (loops and mixed parallel edges allowed), literal satisfiability and opposite-walk criterion agree; all 724 rank-two components match their thread projections, including all 12 theta cases satisfiable. Independently all 125 possible triples of thread constraints (full or one forbidden pair) are satisfiable. The Ramsey condition and density were checked against 1,000 small random synthetic pair matrices, 55,604 triples, with the full color condition in the 28 qualifying matrices. The modular orbit checks through 128 agree with the explicit exclusions. These are arithmetic and abstract Boolean tests, not a sampled proof about actual stopped types.

[check_pass_575_line.js](check_pass_575_line.js) and [receipt](check_pass_575_line.txt) independently test 600 synthetic integer-coordinate same-power systems: 64 were unsatisfiable, giving 128 opposite walks totaling 980 witness edges; all obeyed the parity, sign equation and length bounds. No body or physical candidate graph is asserted to realize those systems.

The independent background audit provided equality contraction, opposite odd alternating walks and the rank-two necessity. The exact thread projection and theta exclusion, actual pair-removal Ramsey density, modular screens and signed line bound are the extensions here. Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. The finite Ramsey threshold depends on a real licensed replacement size/degree guard; the pair menus may still wander through the whole exterior. Next decisive step is to localize the forced double-sided pairs or alternating corridors to actual private bare regions, or to evaluate the independent finite ceiling certificate. The unrestricted problem remains open.
