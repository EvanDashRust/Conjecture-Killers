# Odd Frobenius groups and weighted dumbbells

Burkhart proves that every Cayley graph on a finite group of odd order and at least three generators in its inverse-closed generating set has a simple dyadic cycle. His proof lifts a symmetric figure-eight over abelian normal subgroups and resolves primitive Frobenius groups by explicit words. Some of these words use consecutive steps in one generator. [Burkhart, 2026, Theorem 1.1 and Section 2](https://arxiv.org/html/2611.05060v1)

For a dumbbell with lobe lengths a and b and joining-path length d, a simple Cayley cycle in the two-generator alphabet yields a physical simple cycle by traversing a lobe per generator letter and traversing the joining path precisely when the generator changes. Its weighted length is n_t a+n_u b+c d, for its two letter counts and c changes of color. A strictly alternating simple Cayley cycle of dyadic length 2k therefore yields weighted length k(a+b+2d). Simplicity follows because the Cayley prefix sheets are distinct and each lobe and connector have their own base interiors. Thus the weighted question follows from the stronger alternating dyadic-cycle statement. The numbers n_t=n_u=k and c=2k are necessary for a fixed word to give this identity for all weights. Simply invoking the unweighted Cayley theorem does not supply them.

## Positive cases

Let a nonidentity generator u belong to a normal abelian subgroup, with t outside it, and set v=tut^-1. If t and u commute use the usual square, the equal-generator case using one traversal of each lobe. Otherwise v differs from both u and u inverse: inversion on the odd-order cyclic subgroup would have order two, impossible for conjugation by t of odd order. The eight-letter alternating word

    t u t^-1 u t u^-1 t^-1 u^-1

is the commutator of v with u. In the normal subgroup its four visited points are 1,v,vu,u. In its t-coset they are those same four points times t. All are distinct. This resolves the weighted lemma for case (4) of Burkhart's Frobenius classification. This construction only needs u and its conjugate to commute, since then t lies outside the abelian subgroup they generate unless it commutes with u.

Suppose the Frobenius complement has order three, in the affine form H=F^+ semidirect <r>, with r of multiplicative order three. With neither generator a translation, normalize t=(0,r), u=(1,r) after inversion, conjugation by a translation, and scaling in F. Both have order three. Form the bipartite graph whose left vertices are left cosets of <t>, right vertices are left cosets of <u>, and whose edges are elements of H according to the two cosets containing them. Distinct t- and u-cosets intersect in at most one element. Index both parts by their unique representative (v,1) in the additive kernel, where the second coordinate here is the identity scalar. The coset of (w,1) under u has additive coordinates w, w+1 and w+1+r at scalar levels 1,r,r²; a t-coset at label v has additive coordinate v on every level. Consequently this is a cubic abelian Haar graph with shifts 0,1,1+r. By the hexagonal-lattice/Haar lemma there is a simple cycle of length 4, 8, or 16. Read off its distinct edges in order. In each t- or u-coset a pair of distinct elements differ by the appropriate generator or its inverse because the coset has size three. The resulting Cayley cycle is strictly alternating and has the same length. This proves the weighted lemma for all noncommuting pairs in primitive Frobenius groups with complement C3. The coset argument more generally applies to order-three generators nontrivial in an index-three cyclic quotient for which the resulting three-shift Haar graph on the kernel is known to contain a dyadic cycle.

## An unbounded obstruction in Burkhart's equal-image case

For every fixed length bound N there is a primitive finite Frobenius group of odd order with a generating pair t,u that admits **no nonempty closed alternating walk of length at most N**. Thus a finite collection of uniformly bounded words cannot handle the equal-image Frobenius case.

Choose an odd prime p>N and a prime m>p^(2N+2), so the multiplicative order f of p modulo m exceeds 2N+2. Take r of order m in the finite field F of order p^f. Its minimal polynomial over F_p has degree exactly f. Let t(z)=rz and u(z)=1+rz. They generate F^+ semidirect <r>, since u t^-1 is translation by one and its t-conjugates span F. The scalar group acts irreducibly and all its nonidentity elements are fixed-point-free on nonzero translations. This is a primitive Frobenius group of odd order.

If a closed alternating even word existed, cyclically rotate it to start with t or its inverse. In a product taken from left to right record h equal to the sum of the preceding letter signs; the running scalar is r^h. Every u letter occurs after an odd number of steps, so h is odd. The contributions to the additive component are +r^h for a positive u letter and −r^(h−1) for a negative u letter. Positive coefficients are on odd exponents, negative ones on even exponents. No integer cancellation is possible, and coefficients have magnitude less than p. Multiplication by a suitable power of r turns this into a nonzero polynomial over F_p of degree at most 2N+1<f, so it cannot evaluate to zero at r. This contradiction holds for any alternating cyclic word of the specified bounded length.

The construction establishes an obstruction to bounded templates and to a direct use of the existing Frobenius words. It does not assert absence of longer alternating dyadic cycles. A separate basic obstruction to importing the figure-eight lifting proof unchanged is that all full laps of either alternating lobe, from a fixed contact and in a concatenation preserving alternation, must be traversed in their chosen direction. Reversing a lobe flips the outgoing color at that contact. Thus the commutator tour in Burkhart's abelian lifting lemma need not preserve alternation. Any extension would have to control these contacts or choose other loops in the full graph.

Finite searches can be reproduced using `python work/reviewer/frobenius_alternating.py 7 2 13 3 19 7 31 2 11 3 29 7`. The listed small instances all have alternating cycles of length 8 or 16. These checks are examples; they are not used in the proofs above.

## An alternating construction with unbounded word length

Let the two generator images coincide in a nontrivial odd cyclic Frobenius complement, after allowing inverse orientations. Normalize t(z)=rz and u(z)=1+rz in its irreducible affine representation. Write m for the odd order of r. Choose k>0 so m+k is the least power of two above m. An alternating word of length 4(m+k) exists under either of these conditions:

* m≥5 is prime, r has degree m−1 over the prime field, and the characteristic p exceeds k.
* m≥5 is any odd integer and p>(2(m+k))^phi(m), with phi the Euler totient.

For this word let P be the positive length-m lap t,u,t,…,t. Start the second lap with the complementary positive word u,t,u,…,u, then insert k pairs t,u inverse immediately after its first u to obtain Q. Each lap has odd length and begins and ends with one color. Thus the commutator P Q P inverse Q inverse is strictly alternating, including at the cyclic join. Its length is 4(m+k). The scalar of each lap is 1. The translation of P is A=−1/(1+r), obtained by summing odd powers from r to r^(m−2). The original complementary lap has translation −A. The k inserted pairs add −kr, so Q has translation B=−A−kr. The commutator closes.

At scalar level zero the four corners 0,A,B,A+B are distinct whenever k is nonzero modulo p and 1,r,A are independent over the prime field. At levels one and two the two Q traversals visit all values 1−jr, 0≤j≤k, and their A-translates. At each of these levels the P traversals contribute e and e+B, where e is 0 and r, respectively. Independence of 1,r,A and p>k distinguish these vertices. In characteristic zero use rational linear independence instead. The same-level ordinary step following the insertion is counted only once at its shared endpoint.

For 3≤h<m, define P(h),Q0(h) as the prefix translations at level h before making any insertion in Q. Then

    P(h)−Q0(h)=((−r)^h−1)/(1+r).

The four visits have values P(h), B+P(h), Q0(h)−kr, A+Q0(h)−kr. Aside from nonzero differences A and B, a collision would require

    (−r)^h in {1−kr(1+r), −kr(1+r), 0, −1}.

The last two alternatives are impossible because r has odd order and 0<h<m. In the prime m, degree m−1 case any four distinct elements of 1,r,…,r^(m−1) are linearly independent: the only relation on all m powers is their sum. Also 1,r,A are independent since the degree exceeds two. This proves the first assertion.

For general odd m≥5 use r=exp(2πi/m) first. Its degree phi(m) exceeds two, so 1,r,A are rationally independent. Also |1+r|=2 cos(π/m)>1. Thus |−kr(1+r)|>1. For k≥2 the reverse triangle inequality gives |1−kr(1+r)|>1 and for k=1 its squared modulus is 3−2cos(4π/m)>1. None of the possible mixed collisions occurs. This proves simplicity over the complex cyclotomic model. Every same-level vertex difference is a nonzero algebraic integer obtained by summing at most 2(m+k) signed powers of r: these are precisely the u-letter contributions between its two visits. Every algebraic conjugate therefore has absolute value at most 2(m+k). Its nonzero integer norm has absolute value at most (2(m+k))^phi(m). If the difference vanished on reduction at any primitive mth root in a finite field of characteristic p, p would divide this norm, by the cyclotomic resultant identity. The hypothesized bound excludes this. Different levels remain distinct because r has order m. This proves the second assertion.

The explicit word thus resolves the equal-image weighted case in all but finitely many characteristics for each complement order. Checks in the full coordinate module are reproduced by `python work/reviewer/frobenius_alternating.py --laps 5 7 7 3 11 7 13 17 17 37 127 3 257 263`. For these illustrative tests the literal words have lengths from 32 through 2048.

## All characteristics in the full cyclotomic module

The condition p>k in the prime-complement, full-degree theorem can be removed. In place of concentrating all k detours at height one, at EACH of the heights 1 through k in Q insert one pair that first uses the appropriate forward color and then the other color in reverse. There are m−2 available heights, and k≤m−2. All heights are taken before their original forward step. The resulting commutator remains strictly alternating and has the same length. We prove it simple on the module with m cyclic coordinates modulo the constant vectors, over a field of any characteristic.

At coordinate index z, let A_z be 1 for odd z and 0 otherwise, and B_z equal the even-coordinate indicator plus (−1)^z when 1≤z≤k. At level zero the visits are 0,A,B,A+B. At level h>0 write p_z=A_z for z<h, zero elsewhere, and write q_z=B_z for z<h, zero elsewhere. The two P occurrences have coordinates p and B+p. The Q occurrences are S and its translate A+S, where S contains q, additionally q+(−1)^h e_h when h≤k, and additionally q−(−1)^(h−1)e_(h−1) when 1≤h−1≤k. These formulas follow by inspecting the initial and final ends of a detour of voltage (−1)^h at coordinate h.

For fixed h>0 keep the distinct indices among 0,k,h−1,h,m−1. In each of their at most four open gaps retain up to three consecutive positions: leave gaps of size 0,1,2,3 alone, shorten any larger even gap to two and any larger odd gap to three. Because only an even number of indices are removed, the order, adjacency of h−1 and h, and parities of the retained positions are preserved. Thus restricting coordinates carries any collision modulo constant vectors to a collision among exactly the same two visit descriptions in the shorter configuration. At h=0 the same argument uses just 0,k,m−1. The new parameters have odd m'≤17, odd 1≤k'≤m'−2, and m'≥5. If any gap was shortened, at least the three basic markers and two gap positions remain; otherwise m'=m≥5.

The standalone finite test `python work/reviewer/frobenius_distributed.py` checks all 35 possible pairs m',k'. It recomputes the above visits both literally along the commutator and from the formulas. For every one of the 6972 same-height pairs the gcd of the differences of its coordinate differences from the first coordinate difference is **one**. This excludes a constant difference in every characteristic. The general word is therefore simple by restriction. For prime m and ord_m(p)=m−1 the quotient coordinate module is exactly the field with scalar r, so this gives the required alternating cycles for all such p, including p≤k.

## All characteristics and generator markings for complements 5, 7, 11 and 13

Let m be 5, 7, 11 or 13 and let the odd primitive Frobenius group have additive kernel F and cyclic complement generated by r. If neither member of a noncommuting generator pair lies in the additive kernel, both images generate the prime-order complement. Normalize t(z)=rz and u(z)=1+r^i z after an affine change of coordinate. By inverting the second generator we may take 1≤i≤(m−1)/2; the translation coefficient is rescaled to one after inversion. The case where a generator belongs to the kernel was handled above.

Run `python work/reviewer/frobenius_small_complements.py 5 7 11 13`. For i=1 the script explores variants of the two odd laps, including different insertion sites and signs. For other values of i it enumerates alternating words of length at most 16, retaining at most 15 successful words of each length as sufficient witnesses. If needed it takes the first ten literal length-32 words obtained by matching two half-words and checking the complete vertex list. All constructions first run in the characteristic-zero lattice Z[X]/(1+X+...+X^(m−1)), with scalar level modulo m. The implementation stores the coefficients as m entries modulo the all-ones vector, normalized by subtracting the last entry. It checks that each word closes and that every two distinct prefixes on the same level have a nonzero algebraic-integer difference.

For each such difference the script computes the absolute determinant of multiplication in the integral cyclotomic basis by fraction-free elimination. This is its algebraic norm. The least common multiple of these norms contains every possible characteristic in which the word could lose simplicity. Taking the gcd over several words leaves a common list of possible exceptional prime divisors. Prime 2 is outside the odd-group hypothesis, and p=m is impossible for an order-m primitive scalar in characteristic p. The surviving odd primes are as follows:

| Complement m | Exponent i | Candidate exceptional characteristics |
|---|---|---|
| 5 | 1 | 11, 41 |
| 5 | 2 | none |
| 7 | 1 | 29, 43 |
| 7 | 2 or 3 | none |
| 11 | 1 | 23, 67, 89, 199, 683 |
| 11 | 2 or 5 | none |
| 11 | 3 or 4 | 23 |
| 13 | 1 | 3, 53, 79, 131, 2731 |
| 13 | 2, 3, 5 or 6 | none |
| 13 | 4 | 3, 53 |

For each surviving p congruent to 1 modulo m, the verifier checks every nonidentity mth root in F_p, enumerating from the identity of its affine group an alternating word of dyadic length, then replaying its edges and checking all vertices are distinct. The sole other case in the final table is p=3,m=13. Here 3 has multiplicative order three modulo 13. The script enumerates monic cubics over F_3 whose root has order 13, obtaining four distinct irreducible factors, and builds the affine group over F_27 for each. Every check passes. Thus all weighted dumbbells with noncommuting twists generating a primitive Frobenius group of complement order 3, 5, 7, 11 or 13 have a simple cycle of length a power-of-two multiple of a+b+2d.
