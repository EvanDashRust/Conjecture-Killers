# Complete parity-preserving contacts avoiding every two-link dyadic

Take two disjoint rings of odd length p+1, each consisting of a rail indexed 0,...,p and its closing mate. Here p=2^(m+1). Include one direct link from i on the first rail to f(i) on the second for every i, with f a parity-preserving permutation. A cycle using just two links is even only if it uses no mates or uses both. Its two possible even lengths are T+2 and 2p+4−T, where T=|i−j|+|f(i)−f(j)|. Both are at most 2p+2. Their dyadic candidates 2^a therefore satisfy 2≤a≤m+2.

Suppose A and B are coprime odd divisors of 2^m+1 with multiplicative orders of 2 modulo each strictly greater than m+1. Put M=2AB and choose an odd c with c=1 modulo A and c=−1 modulo B. Let P=p+2 and label rail index i by z=i+1, so the two sets of labels are the nonzero residues of Z/P. Any permutation g of these labels with g(z)=cz modulo M gives a parity-preserving matching f(i)=g(i+1)−1, interpreting g in {1,...,P−1}. Such permutations exist since M divides P, c is a unit modulo M, and the unique residue class shortened by deletion of zero is fixed by c.

For i<j, if f(i)<f(j), T is divisible by B, while if f(i)>f(j), T is divisible by A. Write Q for this odd divisor. If T+2=2^a, then 2^(a−1)=1 modulo Q, impossible by the order bound. If 2p+4−T=2^a, then Q divides 2P−T and hence 2^a, also impossible. Thus *all* two-link even cycles have nondyadic lengths, irrespective of the ordering inside congruence fibers.

The explicit example p=1024 uses A=27, B=19, M=P=1026 and c=379. Both multiplicative orders are 18. On the native indices,

    f(i) = (379(i+1)−1) modulo 1026,    0≤i≤1024.

Since c²−1=140·1026, the omitted index 1025 is fixed and the formula gives the desired permutation. The accompanying modular_rail_contacts.py independently exhausts all 524800 unordered contact pairs. This example can have four-link 8-cycles.

## An infinite family with many orders inside each fiber

Take an integer h≥2, t=2^h, m=15t and x=2^t. Factor N=2^m+1=x^15+1 into

    F=x+1,   C3=(x^3+1)/F,   C5=(x^5+1)/F,
    A=N/(F C3 C5),   B=C3 C5 .

These factors are integral and pairwise coprime. Indeed gcd(x^3+1,x^5+1)=x+1, by the Euclidean algorithm for their odd exponents. A prime dividing x+1 and C3 or C5 would divide 3 or 5 respectively, whereas x=1 modulo both 3 and 5. For a prime dividing x^5+1, the quotient N/(x^5+1) is 3 modulo that prime; for a prime dividing x^3+1 the corresponding quotient is 5. Neither 3 nor 5 divides N. Hence x^3+1 and x^5+1 account for the full prime multiplicities from their union. A>1, since (x^3+1)(x^5+1)<x^15+1 for x≥16.

The multiplicative orders modulo C3 and C5 are 6t and 10t. For C3, the order divides 6t but not 3t since 2^(3t)=−1. A proper divisor of 6t not dividing 3t would divide 2t because t is a power of two. Yet gcd(2^(2t)−1,2^(3t)+1)=2^t+1, coprime to C3. The factor C5 is handled likewise since the only proper possibility not dividing 5t divides 2t. Thus ord_B(2)=30t. For A, the order divides 2m but not m; a proper such divisor would divide 2m/3 or 2m/5. For r=3 or 5,

    gcd(2^(2m/r)−1,2^m+1)=2^(m/r)+1,

which is coprime to A. This proves ord_A(2)=2m as well. Now P/M=F=x+1. All nonzero residue buckets have F matching edges, and the zero bucket has F−1. Thus each can be independently permuted while retaining the two-link result.

## Eliminating all short cycles, including four-link cycles

Start with any of these full matchings, and suppose the current graph has girth s below both the desired target g+1 and the bare ring length. Choose a matching edge e on a shortest cycle. In its own residue bucket select a matching edge e' whose endpoints all have distance >s from both ends of e. A cubic radius-s ball has at most 3·2^s−2 vertices, so F−1>6·2^g suffices for the choice. Swap the destinations of e and e'. The new graph again has the same two rails and a full parity-preserving matching in the required buckets.

No new cycle of length ≤s is introduced. One using just one changed edge would require an old path of length <s crossing between the two far endpoint sets. One using both, after their removal, either has such a cross path or has one old path between the two ends of each deleted edge. Each such path has length ≥s−1, since adjoining the old edge makes a cycle, giving new cycle length at least 2s. Thus the number of current shortest cycles strictly decreases. Repeating first at length s and then at successive lengths achieves girth >g after finitely many switches.

Taking g=t−3 gives F−1=2^t>6·2^g. As p=2^(15t+1), these are complete parity-preserving matched rings with no two-link dyadic at any size and no cycles of length at most (log2(p)−1)/15−3. Their girth can therefore grow without bound. This result does not settle the presence of four-link dyadics at larger lengths.
