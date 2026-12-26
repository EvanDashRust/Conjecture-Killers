# Pass 235 addendum — A stronger, local bit-union bound for parallel bundles

**Status: OPEN.** The incidence-rank condition (8) of [Pass 235](Pass-235.md) strengthens further for a single parallel direction. It can be evaluated using only the binary positions actually occupied by the path lengths, even if the field is much larger.

Let a_1,...,a_p be the positive weights of trace-one paths and let S_i be the set of one-bit positions of a_i in s binary positions, with 0<a_i<2^s-1. Put U=union_i S_i, u=|U| and L=sum_i(|S_i|-1). Then

    L >= u   implies   F_(a_1,1) * ... * F_(a_p,1) = 0           (10)

as an entire function of the aggregate terminal flow, not just at zero. Thus any nonzero parallel-bundle response necessarily has L<=u-1. This is stronger than the earlier s-2 bound when the total-weight cutoff holds and the bit union omits more than one field position. No total-weight cutoff is needed for (10) itself, only the individual positive residues in the stated range. The exact arbitrary-incidence analogue remains open.

## Proof by cyclic borrowing in the moment polynomial

Use the moment isomorphism (2) and explicit polynomials (4). Denote the square-zero variables at positions j in U by X_j and treat all outside-U variables as coefficients in a commutative square-zero-variable algebra C over K. Filter by **inside-U** degree.

For a with set S contained in U, subtract a binary power 2^i modulo h=2^s-1, taking the representative in [0,h-1]. If i is in S, this removes one bit. Otherwise cyclically borrow from the first occupied bit j encountered at or above position i (wrap from s-1 to 0). This removes j and inserts all bits on the cyclic interval from i up to but not including j. This is the usual binary carry rule, with 2^s congruent to 1. In either case at least |S|-1 of its original U bits remain. The additional all-bit monomial for a power of two has higher inside degree.

Equality of inside degree to |S|-1 requires the entire borrowed interval to avoid U. For each j in U, let P_j be the sum of the monomials of all suffixes of the consecutive outside-U gap immediately preceding j in cyclic bit order, including the empty suffix with value one. In particular P_j is a unit of C. This polynomial depends on U and j, not the individual path carrying j. Then the inside-degree |S|-1 component of the moment polynomial is exactly

    sum_(j in S) P_j product_(k in S minus {j}) X_k.             (11)

The empty suffix is subtracting 2^j directly; nonempty suffixes are precisely the borrowing intervals contained in that gap. A borrowed interval containing another site of U contributes higher inside degree and does not enter (11).

Make the invertible rescaling Y_j=X_j/P_j for each j in U. Equation (11) becomes

    (product_(j in S) P_j)
      sum_(j in S) product_(k in S minus {j}) Y_k.                (12)

The square-zero Y variables form the exterior algebra over C (commutative in characteristic two). Apart from its unit factor, (12) is the wedge of the |S|-1 contrasts Y_k+Y_j0 for a fixed j0 in S and k in S minus {j0}. All the contrasts for all paths belong to the common free rank-(u-1) submodule of degree-one forms with coordinate sum zero, with basis Y_j+Y_j_ref for j other than a fixed reference. Therefore their combined wedge is zero if L>=u. If L>u all terms of the product already exceed the number of inside variables. If L=u, higher inside-degree terms vanish for the same reason, and the only possible leading product is the zero wedge. This proves the entire moment polynomial zero, and (10) follows by invertibility of Phi.

One consequence for all-nonpower bundles: p<=u-1 regardless of a larger field's dimension. In particular all the binary positions occupied by a nonzero response with many long nonpower paths cannot lie in a small common bit alphabet. This is a necessary algebraic condition; it does not establish physical dyadic closure.

## Checks

The accompanying replay deterministically generates positive-weight bundles in field orders 8 through 256 and tests all instances with L>=u using literal multiplication of their exact moment polynomials. It also constructs a case where the previous field-size condition is silent: the nonpower lengths 3,5,6 use only bits {0,1,2}, so L=3=u, and their response vanishes in a large field regardless of the ambient graph. The proof applies to odd or even numbers of paths (the translated support coset need not be trace zero), and does not require equality of their lengths. No unrestricted proof or Lean certification is claimed.
