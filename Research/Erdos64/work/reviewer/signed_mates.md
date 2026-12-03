# Inverse Hamming bounds and nearly disjoint mates

For a cubic bipartite graph with square binary biadjacency matrix B of size m, let X be its binary inverse when it exists. If it is singular the smaller cubic zero-syndrome case already applies. In this note matrix entries of B and X are interpreted as 0 or 1 when taking ordinary integer products. All row and column weights of X are odd and are at most (2m+1)/3, by counting incidences in each unit syndrome.

## Removing forced long pairs from the mean

Put Y=J−X. Both BY and YB have the form J−I+2Z, with possibly different binary matrices Z. For the second product, let z_c be the weight of its correction column at c. The three columns Y_i whose indices are neighbors of c sum to column c of YB. At an off-diagonal coordinate covered exactly once, the three pair distances jointly contribute two. Hence these three distances have sum at least 2(m−1−z_c). All 3m pairs of indices appearing in these triples are different, since a repeated pair would give a 4-cycle in B. Meanwhile the total distance over all pairs of columns of Y (equivalently X) is Σ_i w_i(m−w_i), with w_i the row weights of X. Summing the integer relation for YB gives 2Σz_c=Σ_i(2m+1−3w_i). After excluding the 3m pairs, the mean of the others for m>7 is consequently at most

    2[Σ_i w_i(m−3−w_i)+3m] / [m(m−7)].

If w_i≥K>(m−3)/2 for every i, this is at most [2K(m−K−3)+6]/(m−7). The smallest remaining pair distance is also even. For example m=61,K=39 give upper bound 1488/54<28. The order-26 two-port check then applies. This numerical conclusion uses the independently tested one-defect exclusion below order 39 to discard any small row or column weight of X.

## Small corrections to the disjoint-mate product

If all row and column weights of X are the same odd K, then Z in BY=J−I+2Z has common row and column weight h=(2m+1−3K)/2. If h≤1 pick any two distinct columns b,c; if h=2 pick two columns of Z sharing a row. In all these cases Z_b−Z_c has total positive mass at most one. The two equally sized sets Y_b\Y_c and Y_c\Y_b are colors in the signed auxiliary graph, each of size t≤m−K. In each row pair opposite signs, if present, and discard any remaining incidences. As row degree is three, each row yields at most one pair. Since the integer row-difference vector is e_c−e_b+2(Z_b−Z_c), at most three unpaired incidences lie on each side. The resulting balanced bipartite graph has at most three total degree deficiencies in each part. It is a uniform two-subdivision descendant, with a 4-cycle already giving an immediate witness if it has parallel edges.

If t≤12 the original two-syndrome auxiliary graph on 2t vertices is covered by enumeration through order 24. Otherwise all the cubic columns in one part number at least t−3; they have at most t rows. If their binary matrix is injective its image has codimension at most three in the ambient t-coordinate vector space. As t>7 there is a zero or repeated parity-check label, giving a unit or two-syndrome support. A nontrivial kernel works as well. The terminal auxiliary graph has at most t vertices. For K=39 and m=58,59,60 we have h=0,1,2 and t≤21. Thus all these orders are eliminated with one-defect exclusion below order 39 and two-defect exclusion through 24, assuming the previously established size bounds.

The uniform-weight product with h=0 is a negative Lehman incidence matrix, up to notation. The signed construction above tolerates a small correction h and does not require exact disjoint covers.
