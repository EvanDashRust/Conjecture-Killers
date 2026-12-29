# Excluding six high branches at four even highs

29 December 2026 UTC. A finite character-sum certificate for the comparison at the [two-defect minimum M](tight_two.md#application-to-a-maximum-cut-at-m), with exactly three monochromatic edges in a maximum cut. This is conditional on the stated cut and degree assumptions. The preceding comparisons include computer-assisted inputs.

**Result.** If the total number E of even-degree high vertices is four, there are at least **seven high sites on each side**. In this class
\[
                     88\le M\le298,\qquad M\text{ even},
             \qquad 7\le h_A,h_B\le16,\qquad\Delta\le5.
\]
Indeed the [five-branch theorem](five_high_two_free.md) gives at least six high sites on either side and the other upper bounds. For the lower order bound use its same two inequalities
\(M/2\ge4+h_B+5h_A-E_A\) and its reflection with \(E_A+E_B=4\).

## The six outputs

Suppose a side has exactly six high sites. By [the transfer at six branches](essential_high_pairs.md#every-transfer-is-invertible-when-there-are-six-high-branches-and-four-even-highs) the opposite side has four degree-five middles, and after any fixed trimming at the degree-four middles we obtain a binary linear map L. Write \(V_k\) for the space of even subsets of k symbols. Each input is in \(V_5\). Outputs are in \(V_5\) or \(V_6\) before padding. Add a zero coordinate to each \(V_5\) output, so
\[
                              L:V_5^4\longrightarrow V_6^6 .
\]
The necessary conditions are:

1. For nonzero input x,
\[
             2\#\{i:|x_i|=4\}+\#\{j:|(Lx)_j|=2\}\ge3.
\]
2. Every one of the 24 input-output component maps sends \(V_5\) bijectively onto the even subsets of five symbols among six.
3. On taking outputs modulo their full six-sets, any four of the reduced outputs give a linear isomorphism on the input space.

These statements concern actual binary incidence operations in the preceding comparison. In particular the input constraint at weight four uses just one pair at that middle. Padding changes no weight and turns a four-dimensional unreduced coordinate into an isomorphic reduced one.

## Word and character types

Consider the subspace \(S=\{(x,Lx)\}\). Record the counts
\[
        X=(X_0,X_2,X_4),\qquad Y=(Y_0,Y_2,Y_4,Y_6)
\]
of the respective input and output weights. Of the 1,260 possible pairs of histograms, the following necessary conditions leave 491:

* When \(X_0=4\) use \(Y_0=6\).
* Otherwise \(2X_4+Y_2\ge3,\ Y_0+Y_6\le3\) by 1 and 3.
* For \(X_0=3\) we also have \(Y_0+Y_6=0\) by 2.

Characters on \(V_k\) are the signs of intersection parity with a subset, with complementary subsets defining the same character. Indeed the orthogonal complement of \(V_k\) is the all-ones line. A product character uses one such subset per position. Use histograms of the **smaller** sizes in these pairs, writing
\[
         U=(U_0,U_1,U_2),\qquad V=(V_0,V_1,V_2,V_3).
\]

Each individual character summed over S gives either zero or \(|S|\), by translation by a word where the character takes sign minus one in the nonconstant case. The following types necessarily give zero.

* \(V_0=6,\ U_0<4\): the input is unrestricted.
* \(U_0=4,\ 2\le V_0<6,\ V_1+V_3=0\): the selected output characters are nontrivial on at least one of at most four blocks, and all descend to the reduced outputs since the sizes are even. Apply 3.
* \(V_0=5,\ V_1=0,\ U_0>0\): the one output character has smaller size two or three. By 2 it restricts nontrivially to the image of **each** single input block, since a five-symbol set cannot fit on one side of its partition. Vary an input where the input character is trivial.

No multiplication of prices or additional graph interpretation of these characters is needed.

## Integer certificate

Give all characters of one type \((U,V)\) the same integer coefficient, zero except for the [112 lines of the table](six_transfer_weights.txt). Each line is
\[
                U_0\ U_1\ U_2\quad V_0\ V_1\ V_2\ V_3
                       \quad\text{coefficient}.
\]
Let F be the resulting linear combination of the characters. The [exact verification](check_six_transfer.py) checks every positive coefficient belongs to one of the three zero-sum cases. Therefore \(\sum_{v\in S}F(v)\le0\).

On any single word the sum of signs over one character type is an elementary product coefficient. In one block with word weight w form the polynomial whose coefficient at variable \(x_j\) is the sum of the signs of all characters of smaller size j. Take the first w positions as the word by symmetry, and in a tie choose only character subsets omitting the first position. Multiply the resulting linear polynomials across all input blocks and take the monomial specified by U. Do the same for the outputs and V. Their product is the desired sum. This calculation depends only on X,Y.

The checker forms these products by integer convolution. On **every** allowed \((X,Y)\) it finds \(F\ge9,705,222\). Since S is nonempty this contradicts the previous inequality. The coefficients were found by numerical linear programming. Only the plain integer evaluations above enter the proof; no solver status or rounding assumption is used.

Run the checker with Python 3 and assertions enabled and compare with the [receipt](check_six_transfer.txt). The result is a finite exclusion under the displayed assumptions, without a proof-assistant certificate. It does not settle the other high profiles or force the maximum-cut hypothesis.

An [independent integer evaluation](check_six_transfer_binomial.py) enumerates sorted word representatives and takes each local coefficient by the binomial formula
\[
                 \sum_l(-1)^l\binom{w}{l}\binom{k-w}{j-l},
\]
halved for \(2j=k\) to count each character once. Its [receipt](check_six_transfer_binomial.txt) agrees on all counts and the extrema.
