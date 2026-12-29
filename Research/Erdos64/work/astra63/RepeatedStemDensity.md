# Density restrictions on a repeated bare stem

29 December 2026 UTC. Written argument for the repeated-name situation. It strengthens an arm test when the same two actual labels are available repeatedly. The negative control in [RepeatedStemBarrier.md](RepeatedStemBarrier.md) shows why some quantitative or structural input on the arms matters.

## 1. A two-label test

Take a bi-infinite unit path with integer coordinates and two different actual labels y,z outside it. At positions left of zero allow simple private accesses to y, and at positions right of zero allow simple private accesses to z. They meet the path only at their specified base, and do not meet other labels. On any route using one access of each kind the supports are disjoint. Assume two disjoint copies off the labels of every finite pattern used here are available with its exact label names and chosen prices. This is a finite-pattern hypothesis. No actual infinite graph through the labels is needed.

Let A be all positive costs of reaching y from position zero going first left on the path and then along such an access. Let B be the analogous set going right to z. Thus two sites at distances i,j from the origin with respective prices a,b contribute i+a to A and j+b to B. Use lower asymptotic density denoted by d. Suppose at least one of A,B occupies two different residues modulo three infinitely often each. For example, a recurring finite arm menu with difference gcd one or two suffices.

**Claim.** If every actual finite realization avoids powers of two, then

    d(A) + d(B) <= 1/2.                                      (1)

We require A,B infinite. This condition can be relaxed to both nonempty if the modulo-three hypothesis is kept. For a finite set on one side, density above one half on the other side would already give the result by translation.

Indeed every member of S=A+B is the length of a genuine y,z passage. Every member of S+S is an actual cycle price by using disjoint copies, even for two copies of the same summand. A single physical realization may be taken for any finite choices. Since S+S avoids all dyadics, d(S)<=1/2. Otherwise the subsets S and n-S intersect in [0,n] for every sufficiently large n.

If (1) fails then d(S)<d(A)+d(B). By [Kneser's theorem for lower asymptotic density, stated in Jin, Theorem 1.1](https://jinr.people.charleston.edu/research/kneser-banach2.pdf#page=2), S agrees outside a finite prefix with a union of residue classes modulo some q. Take X,Y to be the residues attained infinitely often by A,B modulo q. Every class in X+Y is then eventually full in S and every class in 2X+2Y eventually full in S+S. Factor the finite cyclic group by the stabilizer of 2X+2Y. Write m for the resulting order and retain the letters X,Y for the images. The density estimates still give |X|+|Y|>m/2, since d(A)<=|X|/m and likewise for B. Pulling back the sumset is exact because we factored by its stabilizer.

By [finite Kneser, e.g. DeVos](https://arxiv.org/abs/1303.3539), now

    |2X+2Y| >= 2|X|+2|Y|-3.

Apply the two-set bound successively. A period of any partial sum would also be a period of the final sum. The resulting sumset misses at most one residue if m is even and at most two if m is odd. It must miss **all** residues attained infinitely often by powers of two.

* For even m, the eventual power residues can number at most one, so the odd part of m is one. The missing residue would then be zero. But X+Y has size at least |X|+|Y|-1>=m/2. If twice this sumset omitted zero, it would be disjoint from its negative and could contain neither zero nor m/2, giving size at most m/2-1.
* For odd m, the order of two modulo m is at most two, so m divides three. The trivial quotient is impossible. For m=3 one of X,Y has at least two residues by hypothesis and its self-sum fills this group.

This proves (1). The argument does not require the access prices themselves to include powers or complementary pairs.

## 2. A finite local consequence

For example, let a bounded price cutoff H be fixed. Suppose at every left index i there is some integer 1<=b_i<=H such that the access prices to y include more than b_i/4 different members of [1,b_i]. Require the analogous property to z at every right index. Suppose also that one side at every site has two prices at most H incongruent modulo three. Such stems cannot have unbounded length under the two-copy condition.

For a bi-infinite layout, choose successive distances i on one side, starting at 1 and moving from i to i+b_i. The intervals [i+1,i+b_i] are disjoint and cover the tail. They contribute density at least 1/4+1/(4H) on that side. The same holds on the other. The modulo-three hypothesis supplies two recurrent classes by finite pigeonhole, so this contradicts (1). In the sequence of finite stems truncate to prices at most H and pass to a diagonal limit about middle sites with both half-lengths growing. Any particular offending finite sum uses a finite pattern and two disjoint copies, so would also be an offense in a sufficiently late finite graph.

The same reasoning allows a fixed translation of the test intervals [1,b_i] on either side, and different lower density thresholds whose sum is above one half. The unshifted version is convenient for comparing with the natural minimum arm price. No such quarter-density assertion for all actual leaf blocks has been proved here.
