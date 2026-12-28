# Audit of [arm chain bound](arm_chain_bound.md)

I found no failure in the omission estimate, numerical chain bound or logical-distance implication under the stated independent pair tests. The conclusion concerns the chosen lower prices. The weighted premise in the last section is still an input.

## Absorption and residuals

Count the reserved term as the first exception. With \(f=1+1/(4R)\), the width before exception number \(h\ge2\) is at least \(w_0 f^{h-2}\). At width \(w\ge4R\max(w_0,n)\), the small-d branch is forced if a gap is too large. It would add excess \(>w/(2R)\ge2n\), while all other full terms and the two end intervals can lose at most \(j+2t\). Thus the ceiling in the count is sufficient, including equality at the threshold. For \(w_0\le n\), use \(\log f\ge1/(4R+1)\ge1/(8R)\) and \(w_0\log(n/w_0)\le n\). This gives the stated C with two units of slack. On infinite menus, use the stated reduced margin also when evaluating C.

For a path of r steps the minimum of each tested sum is at least three. If D precedes its chosen low L, independent interval avoidance gives \(2L-\text{signed cost}<2D\), exactly the strict residual bound. The two endpoint steps in the short-window argument enclose at least \(3w/4-F-2\) other steps. Subtracting the four power identities cancels all four arm prices. The resulting positive Y is smaller than the smallest of the four powers, which divides Y under the proposed station threshold.

For a large entry orient toward K available steps, starting an offending step at its near endpoint. With \(m=16(t+1)\), the clean scale range supplies \(B\ge(m-3)r\) and \(i\le2r\). The difference of the powers is at most \(AK+Z+t+tK/2<Q-t-tK/2\), so they agree. The difference of the residuals would require \(B<2t+2tr+2Z-2\), incompatible with \(Z\le r\). These checks use no bounds on omitted steps outside the chosen range.

For the ray transfer, a common site of nonconsecutive connecting paths forces at least one mark-graph shortcut. Unique tie-broken geodesics make adjacent intersections single path segments. After trimming, keep the tail beginning with the first interior overlap. The private access segments meet the remaining ray only at their stations, and the consecutive original marks on this tail have chosen-lower distance at most \(3Q\).

## A useful distinction about the omission set

The largest E chosen uppers may be discarded for (1). For the extra sentence on true maxima when \(w_0>n\), the statement now specifies **the exceptions selected by absorption**. The two choices can differ materially. For \(R=2,\gamma=1/2400,t=1\) use no end intervals, one term \([2400,4801]\), eighteen \([2,5]\), 1780 bare terms, and one changing term
\[
 [1,3]\cup\{9,27,81,243,729,1500\}\cup\{2^k+1:12\le k\le100\}.
\]
Its chosen upper is three. The others sum to \([4216,6671]\), and every translate avoids all dyadics. Here \(E=19,\ C=4874,\ n=1805,\ w_0=2401\). Discarding the nineteen largest chosen uppers keeps the huge true maximum. Absorption instead sees the gap after 1500. This numerical example respects the menu requirements and makes no physical realization claim.

## Replay

Run `python -B check_arm_chain.py` with assertions enabled. Compare `check_arm_chain.txt`. The script tests 2,268 omission parameter combinations, 707 dyadic-avoiding samples including both exceptional cases, the example above, 846 scale ranges in 147 chain parameter tuples, and 18,141 admissible residual quadruples. It uses integer arithmetic and exact fractions.
