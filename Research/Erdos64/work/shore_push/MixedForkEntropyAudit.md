# Entropy bound with increments from the leaf poles

Consider a clean heterogeneous tree of same-sided binary forks with 3-connected capped leaf poles as in MixedForkEntropy.md. Let d be its terminal distance and let Δ=b−2d. Then

    Δ ≥ (10/143)d − O(log(d+2)).

If the root is narrow, d≤5281. These conclusions use the six-site middle-piece profiles in SerialWidthMargin.md.

The tree leaf masses, successive split levels and offset intervals in MixedForkEntropy.md check directly. For a color class of at least 2^(−k) total Kraft mass at one depth h, at most k stages can lack a split. Begin with the first surviving index i≥3k+2. It is at most 4k+2, and each next surviving gap is at most k+1 indices, which ensures adjacent offset intervals meet or abut. For h≥7k+5 this supplies the entire interval of integers

    I = [L,U] = [24k+17, 8h−8k−2],    W=|I|=8h−32k−18.

If Δ≤d one can take k to be the ceiling of the binary logarithm of (3d+1)^3, by coloring by (h,a,b₀), the common leaf depth and two terminal extrema. For Δ≤0 use (2d+1)^3. The case Δ>d already satisfies the claimed asymptotic. Set δ=b₀−2a.

All leaves in the class physically supply a+3i and b₀−i for 0≤i≤x, where x=max(0,ceil((22a−46δ−126)/31)). In the serial case this is the lower bound for the count of U pieces. In the primitive case δ≥a−4 and δ≥3 make x=0; the global bound b₀≥17 excludes d≤2 as a source of any positive x. All these lengths are common even for nonisomorphic leaves of the specified color, so one can take their sums at **every** surviving stage before forming the interval I. Adding that interval to the near-extremal sums gives the three physical intervals

    [2a+L,       2a+6x+U],
    [a+b₀−x+L,  a+b₀+3x+U],
    [2b₀−2x+L,  2b₀+U].

Consecutive increments of size three create no gaps after adding I because W≥3. The centers are ordered from left to right since a+3x≤b₀. If W+5x≥a+δ, both gaps close. The final right endpoint is at least twice the first left endpoint minus two, since δ≥3 and h≥7k+5. The combined interval must then contain a power of two. Consequently cleanliness requires

    W+5x < a+δ.

Using x≥0, 31x≥22a−46δ−126, and δ≤2h+Δ gives respectively

    a > 6h−Δ−32k−18,
    79a < 274h+261Δ+992k+1188.

Eliminating a gives 200h<340Δ+3520k+2610. Since d≤a+3h, substitution in the second inequality yields

    20d < 286Δ + 2528k + 1989.

For h≤7k+4 use 15d≤127h+41Δ+117 and Δ≥3−2h (since 3≤δ≤2h+Δ). For Δ≥0 the stronger of these implies the displayed bound by increasing the harmless constant if needed. For Δ<0 both d and −Δ are O(k+1). These facts establish the all-orders asymptotic for arbitrary signs of Δ.

For a narrow root, the large-depth branch gives d<126.4k+99.45. The small-depth branch gives 15d≤889k+625 and hence the same strict bound. The earlier verified bound d<32768 first gives k≤48, then d≤6166, then k≤41, then d≤5281. All integer rounding is outward.

More generally, if every leaf obeys δ≥αa−β for fixed α>1/3 and β, even without local increments the same split argument gives Δ≥[(6α−2)/(3α+11)]d−O(log(d+2)). Indeed 8h−a−δ≥(6−2/α)h−(1+1/α)Δ−β/α and d≤(3+2/α)h+(Δ+β)/α. This gives slope 2/7 when all capped leaf roots avoid cyclic three-cuts. The numerical constants in the displayed 10/143 result concern arbitrary 3-connected capped leaves.

## A larger asymptotic margin from a second long path

One can keep the preceding explicit distance bound and strengthen the uniform asymptotic to

    Δ ≥ (2/25)d − O(log(d+2)).

Refine the leaf colors to include primitive versus serial type. For each serial leaf, also record its counts X,Z of cheap six-site and four-site middle pieces, and the integer J defined below. All counts and lengths are bounded polynomially in d when Δ≤d. The loss in passing to one positive-mass color is still k=O(log(d+2)). A primitive color gives the stronger 2/7 result directly. As before assume h≥7k+5; otherwise the width and margin estimates for the leaf suffice to bound both d and the negative part of Δ by O(k) if Δ<0, and to prove the asserted linear inequality if Δ≥0.

In a serial leaf write A for twice its seam count plus the two end distance sums and the sum of the smaller middle matching sums m. There are two complementary physical routes of combined length A, giving A=2a+S with S≥0. Make the independent longest-matching choices instead. The combined length of those two routes is exactly 2A+B−2, where B is total charge (the number of middle pieces is one less than the seam count). Write b₀−J for the length of the longer of these two routes. Then

    B+2S+2J ≤ 2δ+2.

For any U the selected route has length five and can be reduced to four. For Z, the maximum matching is the off-diagonal of its actual maximum matrix ((0,3),(3,2)). Both selected passages have lengths two and three. The choices on disjoint pieces are independent. Hence the entire interval [b₀−J−X−Z,b₀−J] is physical, as are the original b₀ and the values a+3i for 0≤i≤X.

On every nonrung, 4+m≤2E+3·1_U+1_Z. This follows from the small-piece catalog and m≤E+2 for E≥7. For an end, D−2·1_triangle≤2E+1: the only possible excess of one occurs for a seven-site end of charge two. The rung-count estimate therefore gives

    A ≤ 2B+3X+Z+6.

Indeed twice the seam count is at most four per nonrung plus four minus two per triangular end, apart from the already excluded square at two adjacent triangle ends. In particular 3X+Z≥2a−4δ+4J−10 and 3X+Z≤3B/2.

If J≤W, adding the interval I joins the high band to the single value b₀. Allow the low endpoint to move up by Y=3X and the high endpoint to move down by G=J+X+Z. For two equal-color leaves, the sums low+low, low+high and high+high each produce their full enlarged interval after adding I, since the low stride is three and the high gap is at most W. This applies to both high summands successively, using the shifted extrema 2b₀, 2b₀−J and 2b₀−2J. If the three resulting intervals join, their combined interval again contains a dyadic. Thus

    W+min(2Y+G,Y+2G) < a+δ.

The minimum is at least 3X+Z+J. Using W=8h−O(k) and δ≤2h+Δ, first omit the nonnegative shifts and then apply their charge bound. This gives

    a > 6h−Δ−O(k),        a < 2h+5Δ+O(k).

Consequently h≤3Δ/2+O(k) and d≤a+3h≤25Δ/2+O(k).

Finally, if J>W then 2a≤A≤7B/2+6≤7δ+13−7J. Consequently 2a+42h≤7Δ+O(k), and d≤7Δ/2+O(k). This suffices as well; for Δ<0 the nonnegativity of the left hand quantities forces both d and the negative part of Δ to be O(k).
