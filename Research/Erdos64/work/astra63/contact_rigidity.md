# A rigid price requirement on the long-contact obstruction

This is an exact extension test in the regime of [the numerical obstruction](phase_obstruction.md). Take the same independent u,v arm geometry as in [mixed aperture](mixed_aperture.md). Fix a sequence of distinct arms joined successively by N private cross contacts in order, with mutually disjoint open supports missing all arms and both labels. Traverse consecutive contacts by the canonical turn within each intervening arm. Require every foot to have chosen prefix low at most a from the **same** end u. Put
\[
                         H=4(a+k+1),\qquad P>8H.
\]
Assume each contact has at least one actual price in \(I=(H,3P-2H]\). No restriction is imposed on its logical length. Then, if \(N\ge3\),
\[
    \sum_{j=1}^{N}\operatorname{diam}(A_j\cap I)
      +\sum_{j=1}^{N-1}\operatorname{diam}(T_j) <11H,            \tag{1}
\]
where \(A_j\) is the full actual menu on contact j and \(T_j\) is the chosen interval of its following intermediate-arm turn. Any two distinct prices contribute at least one to diameter. Thus the number of independently nonconstant contact or turn choices in these ranges is bounded **independently of N and P** for fixed k,a. In particular a positive proportion of actual changes at this scale is impossible on a sufficiently long such sequence.

## Proof

Write each selected contact price in I as \(2P+e_j\), and any selected turn price as \(z_j\in T_j\), including zero at coincident tips. All \(0\le z_j\le H\) since the turn is inside the prefix bounded at its farthest foot. For any contiguous section of m whole contacts let E be the sum of their e's and the prices of the turns **between** them. Close through v using the two suffixes on the endpoint arms. This gives an independent integer interval
\[
               [2P(m+1)+E+l,\ 2P(m+2)+E-d].
\]
In fact \(l=s_i+s_j-x_i-x_j\) for the two prefix lows and
\(d=\delta_i+\delta_j+X_i+X_j\) using their uppers. Thus \(|l|\le H,\ 0<d\le H\). The entire interval is realized on simple cycles since the internal arms are distinct, the endpoints were only met at their own tips, and closing through v uses no u.

* For \(m=1\), the suffix upper plus the actual contact price is above \(4P\) since that price exceeds H. The lower must therefore exceed \(4P\), giving \(e_j>-H\).
* For \(m=2\) the lower is below \(8P\) since each e is at most \(P-2H\) and one turn costs at most H. Thus \(E<d\le H\). Together these two cases give \(e_j<2H\) on every contact by using an adjacent contact.

Every section of length \(m=2^s-2\), \(s\ge2\), satisfies \(E<H\). For \(s>2\) split into two sections of length \(2^{s-1}-2\) and one of length two. By induction and the two connecting turns, \(E<5H\), so \(E+l<2P\). The interval begins strictly below the dyadic \(2P(m+2)\), forcing \(E<d\le H\).

Every section of length \(m=2^s-1\), \(s\ge1\), satisfies \(E>-H\). For \(s>1\) split into two sections of length \(2^{s-1}-1\) and one singleton. The turns are nonnegative, giving \(E>-3H\). Hence \(2P+E-d>0\). The interval ends above the dyadic \(2P(m+1)\), forcing \(E>-l\ge-H\).

Now choose the largest \(m=2^s-1\le N\), so \(m\ge3\) and \(N\le2m\). On each such m-window the bound on its first \(m-1\) contacts plus one final contact and one turn gives \(E<4H\), and the lower bound is \(E>-H\). The choices are independent. Therefore the sum of all the indicated diameters on the window is strictly below \(5H\), by taking the minima and maxima separately. The first and last windows cover every contact and miss at most one turn. That turn costs at most H, proving (1).

In (1) one can also use the larger range \(I'=(H,4P-5H]\) **after** verifying that each contact has at least one price in I. Indeed take any contact price in \(I'\) and a neighboring price in I. That neighbor's error is below \(2H\) by the first two steps. The two-contact lower endpoint is again below \(8P\), now by \(E+l<2P-5H+2H+H+H<2P\). Hence the new error is also less than \(2H\). The remainder of the proof applies unchanged.

The arithmetic obstruction with fixed price \(2P\) and zero turns has no such variation, which is exactly why the conclusion is compatible with that example. The proof does not assert that every long contact has a price in I, or that choices above \(4P-5H\) are close to the prices used here.

Run `python -B check_contact_rigidity.py` and compare [the receipt](check_contact_rigidity.txt). The script checks the endpoint inequalities including their strict sides, then tests the cumulants on synthetic chains with independently variable gains. The empty-variation configuration is only an arithmetic possibility.
