# Exact turn spectra at two parity exceptions

31 December 2026 UTC. This applies at the first unrestricted parity combination left by [the elementary turn proof](mixed_turn_rank.md) and [the half-integral rank theorem](half_cut_rank.md). It forces an actual cycle at every turn avoiding the other site, and near-spanning families at **every** prescribed pair of turns. No numerical bound on cycle or graph order is used.

## 1. Statement

Let Q be finite, connected, simple and cubic, of order n and cycle rank \(r=n/2+1\). At each site prescribe an integer start \(a_{ij}\) on each of its three possible turns between distinct edges. On every simple cycle C of length j put \(A_C\) equal to the sum of the starts used, and assume \(A_C\ge3\) and
\[
             [A_C,2A_C-j]_{\mathbb Z}\ \text{misses all dyadics},
       \qquad D_C=\lfloor A_C\rfloor_2\ge \lambda(C).
\]
Here \(\lfloor\cdot\rfloor_2\) rounds down to a power of two, and \(\lambda(C)\) is the rank lost by deleting the cycle edges. These are necessary conditions in a dyadic-free assembly with turn offers \([a,2a-1]\), \(a\ge2\) including one seam, independent on each circuit. In fact in this case \(D_C>j\). For smaller starts the rank condition is separate and the interval must be nonempty.

Suppose the sums of the three starts at a vertex all have **one common parity except at exactly two vertices** x and y. Then \(r\ge4\), since the cut form must have rank at least four. At each of these vertices index the three turns by \(1,2,3\), using 0 for no visit. For a family of disjoint cycles use score
\[
                           S=\sum_{C}(A_C-D_C).
\]
Define \(P_{ij}\) to be the sum in the binary polynomial ring of \(t^S\) over families with states i,j at x,y respectively. Include the empty family. Write \(u=1+t\).

**The entire four by four table is fixed.** For every i,j,
\[
                         P_{ij}=t^{[i\ne0]+[j\ne0]}u^{r-4}.       \tag{1}
\]
The polynomial counts parities. Thus whenever the right side has a nonzero coefficient there is a genuine family with those states and that score. All its cycles are separate physical tests in the assembly application.

## 2. Proof by changing one chosen turn at a time

Each cycle contributes at least one to S and twice its contribution is at most \(j-1\) by avoidance. Thus the unrestricted polynomial P over all families has constant coefficient one and degree at most \(n/2-1=r-2\). The two-exception rank estimate gives order of vanishing at least \(r-2\) at one. Indeed each site toggle adds a form of rank at most two, since its cut has size three, and the two fractional cuts add by symmetric difference. Alternatively use [the direct argument](mixed_turn_rank.md#2-a-direct-inequality). Thus
\[
                              P=u^{r-2}.
\]

Choose any one of the three turns at x and increase its accounting start by one. Optionally choose any turn at y and do the same. Keep the old \(D_C\)'s in the polynomial, which are **not recomputed** from the raised weights. This makes no assertion that the physical offers were enlarged. If h sites were changed, the sum of scores on each family increases by at most h and all nonempty scores stay positive.

In the deletion proof the new principal monomial of C and its new score monomial still differ by an expression with a factor \(u^{D_C}\). This follows by increasing both exponents by exactly the same number of visits. All but \(2-h\) of the local triples now have the common parity. The rank argument gives order at least \(r-2+h\) since the restriction to the residual cycle space costs at most the same \(2-h\) and \(\sum_{C\in W}D_C\ge\lambda(W)\). The degree is at most \(r-2+h\). Thus the new polynomial equals \(u^{r-2+h}\) as well, using its constant coefficient one.

Subtract P from the polynomial with just turn i at x increased. The result equals \(u\sum_j P_{ij}\), since every counted visit changes the monomial by a factor t. Thus \(\sum_jP_{ij}=t u^{r-3}\) for \(i\ne0\), and symmetrically at y. For \(ij\ne0\) sum the four polynomials for neither, either and both changes. Only families using both turns survive, with multiplier \(u^2\). This gives
\[
                         u^2P_{ij}=u^r+u^{r-2}=t^2u^{r-2}.
\]
The row sums, column sums and total P now give (1), since there are three nonzero choices per site.

## 3. Two tests on actual cycles

* For any turn i at x, there are an odd number of **single cycles** through that turn avoiding y with \(A_C=D_C+1\). This is the coefficient of t in \(P_{i0}\), since every nonempty member of a packing has positive score. In a physical application in which the starts themselves are genuine individual prices, any single independently available reduction by one at a visit of that cycle would contradict dyadic avoidance. The same assertion holds with x and y interchanged.
* For any prescribed turns at x and y, an odd number of families in that cell have score \(r-2\). In such a family the number of unused sites plus the number of cycles is at most two, since
\[
        (n-\text{covered sites})+
                \sum_C(|C|-2(A_C-D_C))=2 .
\]
  Each summand is at least one. Thus each pair of turns is represented by a Hamilton cycle, a cycle on all but one site, or two disjoint cycles covering all sites. In the last case both cycles are odd. If two specified turns each permit a unit increase **above the original upper price**, they cannot be prescribed together: the two gains increase the left-side necessary budget by two while at least one cycle is still needed. More explicitly the interval for each visited cycle extends by the number of gains on it, so \(|C|-2(A_C-D_C)\) is at least one plus that number.

In particular the two exceptions cannot have two common neighbors. Prescribe precisely those two contacts at each. This seals a square as one whole component, which has even order and misses at least two vertices since \(r\ge4\). It cannot be one of the allowed top families. Adjacent exceptions are already excluded by [deleting their edge](mixed_turn_rank.md#4-two-adjacent-exceptions-and-cuts). These arguments exclude two exceptions at order six, since two nonadjacent cubic vertices on six sites have at least two common neighbors.

On a bipartite Q **every pair of turns is on a Hamilton cycle**. Indeed odd cycles are impossible, and two even ones would have combined deficit at least four. Consequently the exceptional vertices cannot even have one common neighbor. Prescribing omission of that neighbor at both ends would make the common neighbor impossible to visit. These are necessary conditions only. Even a very long cycle in a quotient need not hit a power at its physical prices.

The [finite check](check_two_turn_table.py) verifies the polynomial inversion and the top-family consequences in small cubic hosts. The sample includes a bipartite host with a two-edge cut. [Receipt](check_two_turn_table.txt).
