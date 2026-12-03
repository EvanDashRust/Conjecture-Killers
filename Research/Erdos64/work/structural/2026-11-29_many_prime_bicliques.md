# An even cycle avoiding any fixed set of odd primes

Let P be a set of t distinct odd primes, where t is positive. Set r=2^t+1. When t=2 one may instead take r=4. For any subdivision of K_{r,M}, fix a vertex v in its part of order r. With at most

    B = 2^{t+1} binom(r,2)

exceptions, every branch path incident to v whose length is coprime to the product of P lies on a simple even cycle whose length is also coprime to that product. In particular, for two prescribed primes a subdivision of K_{4,49} having 49 unit spokes at a vertex contains such a cycle through that vertex. The bound 48 on exceptional edges applies even when its spoke lengths differ. For K_{4,4} with four unit spokes the earlier finite certificate forces a coprime even cycle anywhere in the graph.

## The Boolean cube step

Let a be coprime to every prime in P. Given N≥2^t arbitrary integers x_1,...,x_N, some nonempty S satisfies

    gcd(a+sum_{j∈S} x_j, product(P)) = 1.

For each p choose a primitive complex p-th root of unity ζ_p. For I⊆P write z_{Ij}=product_{p∈I} ζ_p^{x_j} and c_I=(-1)^{|I|} product_{p∈I} ζ_p^a. The linear functional on complex polynomials

    T(f) = sum_{I⊆P} c_I f(z_{I1},...,z_{IN})

satisfies T(1)=product_p(1−ζ_p^a)≠0. If the assertion fails, T annihilates every nonconstant squarefree monomial, by expanding product_p(1−ζ_p^{a+sum x_j})=0. Give each subset I a distinct coordinate j(I), possible since N≥2^t. The polynomial product_I (1−X_{j(I)}/z_{I,j(I)}) has constant coefficient 1 and every other monomial is squarefree. Its value under T equals T(1), yet the polynomial vanishes at every support point of T. This contradiction proves the assertion.

The Fourier sparsity bound used here is also Theorem 2.2(i) of Fatemeh Ghasemi and Swastik Kopparty, applied to the common modulus equal to the product of P. Their Appendix B studies coverings by affine hyperplanes over one prime field. [Ghasemi–Kopparty paper](https://www.math.toronto.edu/swastik/fourier-sparse-delta.pdf)

For two primes three variables suffice. Divide each coordinate by a in its corresponding prime field, so the forbidden subset sum is −1. If each nonempty subset is covered by one of the two primes, two singletons, say x and y, equal −1 modulo p. Then x+y=−1 modulo q. If z is also −1 modulo p, each pair and the triple miss −1 modulo p since p is odd; hence each equals −1 modulo q. Subtracting the pairs from the triple yields x=y=z=0 modulo q, contradictory. Otherwise z=−1 modulo q. If z is nonzero modulo p, both x+z and y+z miss −1 modulo p, forcing x=y=0 modulo q, contrary to x+y=−1. It follows z=0 modulo p; the triple then misses −1 modulo p and must be −1 modulo q. Subtract z=−1 to obtain x+y=0 modulo q, again contradictory.

## From a common column to actual simple cycles

Give the rows labels 0,...,r−1, with v in row zero. Write l_{i,c} for the positive integer path length from row i to column c. Define

    H(s)=(1+(-1)^s) product_{p∈P}(1−ζ_p^s).

This vanishes at every odd integer and at every integer divisible by a prime in P. Its expansion is a linear combination of D=2^{t+1} exponential functions λ^s, indexed by a sign and a subset of P. For an unordered pair e={i,j} of distinct rows and a column c let V_e(c) be the D-vector with those entries λ^{l_{i,c}+l_{j,c}}. For each row pair e successively, reserve a subset C_e of at most D available columns whose vectors span all currently available vectors associated to e, and remove C_e before treating the next pair. If fewer than B+1 columns are present the bound is automatic. The sets are disjoint. For every column w outside their union, V_e(w) lies in the span of the V_e(c), c∈C_e, for every e.

Fix such a w with a=l_{0,w} coprime to all chosen primes and suppose no even cycle through the branch from v to w is coprime to all of them. For each nonempty subset S of the lower rows, arrange 0 together with the members of S cyclically. Each consecutive row pair specifies one traversal through a column. Freeze the first traversal, incident to row zero, at w. For each other pair e choose an arbitrary column of C_e. When |S|≥2 the successive unordered row pairs are all distinct; when |S|=1 the two pairs agree, but w and the second column are distinct. Thus each choice yields an actual simple cycle in the biclique subdivision going through the specified branch. Its length s has H(s)=0 by assumption.

Writing s as the sum of its row-pair traversal lengths, the expression H(s) is a multilinear form in the chosen traversal vectors, since every exponential of s factors coordinatewise across the traversals. The span property permits simultaneous replacement of all chosen vectors by those at w. Hence

    H(2(a+sum_{i∈S} l_{i,w})) = 0

for every nonempty S. The displayed argument is even, and every chosen prime is odd. Each subset sum is therefore covered, contradicting the Boolean cube step. This proves the claimed exceptional bound B and required simplicity in the original graph.

This theorem allows a different prime set for every application and a conclusion for each individual nonexceptional path. Unit spokes with all other edge paths of length six give an obstruction to replacing coprimality by an exact dyadic length. A cycle avoiding the unit-spoke vertex has length divisible by six. One passing through it has length two modulo four and exceeds two.

## The sharp number of rows for three primes

For t=3 the Boolean cube lemma holds with five variables. Consequently r=6 suffices, with B=16·15=240 exceptional branch paths. This number of rows is sharp even if M is arbitrarily large. Indeed, give every column of K_{5,M} the lengths (1,13,13,13,71). The even cycles through its unit-spoke vertex have lengths among 28,54,80,144,170,196,222; each has a factor in {3,5,7}. The three-variable cube lemma for t=2 is likewise sharp: uniform columns (1,9,5) give the covered lengths 20,12,30.

Here is the finite check for five variables, including why it suffices for primes of every size. Normalize a in each prime field to obtain forbidden sum −1. For a family F of nonempty subsets of five indices, being covered by p is consistency of the linear system with incidence rows of F and right side constant −1 over GF(p). Every minor of the coefficient matrix and its augmentation has absolute determinant at most six. For a 0/1 matrix of dimension k≤5 this follows from the determinant bound (k+1)^((k+1)/2)/2^k≤6.75, obtained by adjoining an initial row and column of ones and replacing entries by their ±1 signs before Hadamard's inequality. A minor containing the augmented constant column reduces after selecting its first row, subtracting it from all later rows, expanding along the column and reversing signs in suitable columns to a 0/1 determinant one dimension smaller. The two matrix ranks, and hence consistency, are the same for every p≥7.

For three distinct odd primes it now suffices to test (3,5,7), (3,7,7), (5,7,7), and (7,7,7), with each occurrence representing an independent congruence. For each field enumerate all five-tuples of coefficients and compute the 31-bit mask of nonempty subsets that sum to −1. Permuting variables permits restricting the first mask to representatives obtained by sorting coefficients. Enumerate a pair of masks from the first two families, then intersect the sets of third masks covering each still-missing bit. None of the four cases covers all 31 bits. Run the self-contained Python program `2026-11-29_cube_obstruction.py --three` to reproduce this enumeration and the lower witness. Thus the exact Boolean threshold is five.

More generally let n=t+1 and assume the prescribed primes all exceed the largest absolute determinant of a 0/1 n-by-n matrix. The same rank argument transfers each family of assigned Boolean points to a rational affine hyperplane avoiding the origin. The product of their t defining affine forms then vanishes on the punctured n-cube and has nonzero constant coefficient. This is impossible: its multilinearization has degree at most t<n, and the unique multilinear polynomial supported only at zero is a scalar multiple of product_i(1−X_i), of degree n. Hence r=t+2 rows suffice for such prime sets. The number of rows is sharp: use one unit row and t other constant rows, and choose the length in row i to be −1 modulo its own prescribed prime and zero modulo every other. Every cycle through the unit-spoke vertex meets a nonempty subset of the other rows, so its length is divisible by each prime associated to a row in that subset.
