# Adjustable returns that stay on one perimeter or change perimeter scale

The [access theorem](maximal_perimeter_switches.md) gives many private adjustable returns in bounded degree. Here a choice of the packing bounds physical prices and eliminates nearly all links between distinct perimeters of comparable sizes. The packing can be sparse in the ambient graph.

Fix an integer L≥4 and a real 0<eta≤1. For x≥L set

    w(x) = 2x − eta*sqrt(Lx).

In a finite simple graph maximize the sum of w(length) over vertex-disjoint cycles of length at least L. Assume the packing is nonempty. Write m for its total physical order. A family of private returns uses simple paths between distinct sites of the union, internally disjoint from it, with disjoint supports across returns.

**Dispersion.** For an absolute C, provided eta*L exceeds an absolute constant, and for every R≥1, the number of returns between *different* perimeters whose lengths have ratio at most R is at most

    C m R / (eta² L).                                           (1)

Prices can be arbitrary positive integers. This is a constraint on actual socket placement.

Consider two size bands [V,2V) and [U,2U) with U≥V≥L, taking band floors at L times powers of two. Choose independently on each of their perimeters a uniform circular subpath of k consecutive sites, with k=floor(eta*sqrt(LV)/16). Retain inter-band returns with both tips selected; for U=V use within-band returns on different rims. The multigraph on the perimeters is a forest. Indeed a circuit, parallel pair included, visits r≥2 distinct rims of lengths x_i. On each take the longer arc between its actual tips. With the chosen returns these arcs give one simple physical cycle of length at least S−rk, where S is the sum of the x_i. It qualifies since each short arc has length less than a quarter of its perimeter. Starting with a largest x_i and adding lengths y≤x to a current total x gives sqrt(x+y)−sqrt(x)≤sqrt(y)/2. Hence

    sum sqrt(x_i) − sqrt(S) ≥ (r−1)sqrt(V)/2.

The gain in w on merging without loss is at least eta*(r−1)*sqrt(LV)/2. Its derivative is positive and at most 2 for x≥L. Shortening S by at most rk costs at most 2rk, strictly smaller than the gain. Replacing the rims by this one cycle would improve the objective. This is where distinct rims and a physical simple cycle enter the proof.

If p_V,p_U count rims in the bands, the probability any link survives is at least k²/(4UV). Thus the number of relevant links is at most C U(p_U+p_V)/(eta² L), also when U=V. For U=2^j V the numerator is at most 2^j(Vp_V+Up_U). For fixed j summing over V counts each rim's length at most twice in parentheses. A ratio at most R can use only 2^j<2R, or j=0. Summing the geometric series proves (1).

**Physical prices in this packing.** On allowable lengths w(x)/x lies in [2−eta,2]. This packing covers at least (1−eta/2) times the maximum coverable order. Among k private returns costing >T≥L discard at most p−1 to get even degree on each rim, where p≤m/L is the number of rims. On each touched rim keep the alternating arc pairing of larger total length. By the [physical pairing argument](maximal_perimeter_switches.md#simultaneous-pairing-of-the-actual-tips), all new cycles qualify. For touched old mass M their total length is at least M/2 plus the retained prices, and their total weight is at most 2M by optimality. Their total length is therefore at most 2M/(2−eta), proving k≤p+3m/(2T). This bounds the full return price, including both stems.

**Localized prices for one bin per rim.** Use the [gap-preserving pairing](localized_perimeter_prices.md) on an even set of returns all costing at least L, with only one occupied bin on each touched rim. Let B be the sum of the bin widths. The total omitted old arc length is at most B, and the whole exterior arc of each rim of length x_i remains in some *one* new cycle, with surviving arc length at least x_i minus its bin width. This works when several such exterior arcs lie on a single new cycle. Write w(x)=x+g(x) for x≥L and extend g to x≥0 by

    g(x)=max(0, x − eta*sqrt(Lx)).

This function is nondecreasing, convex, 1-Lipschitz, zero at zero, and therefore superadditive. Consequently the total g of the new cycles is at least the sum of g on the disjoint exterior arcs. It falls below the old total g by at most B. Optimality then bounds the sum of return prices by 2B. In particular any pair of bins on *different* rims obeys the aligned-column density bound n/2+O(L+sqrt(n)) on every n-position window by the same two-image argument as in [localized prices](localized_perimeter_prices.md). For bins on a single rim, two large exterior arcs can land on two different new cycles. That case was bounded without this loss for the pure total-order optimizer; it is a different optimizer.

**Application in a putative minimum.** Fix t≥1 and a maximum degree bound Δ. At sufficiently large L the access theorem in a graph attaining the one-defect minimum supplies cm mutually private returns to this packing with c=c(t,Δ)>0 independent of L. Select the largest physical price in each offered step-two menu. Discard the O(m/L) menus costing more than L. Take R=epsilon*eta² L in (1) with sufficiently small epsilon>0 depending only on c and the absolute constant. For fixed eta and large L at least cm/2 adjustable returns remain. Their whole t+1 term menus cost at most L. Each either joins sites on a single perimeter or joins perimeters with length ratio exceeding R. Unless at least cm/4 of them each have both tips on one rim, at least cm/4 distinct sites already lie on perimeters of length exceeding epsilon*eta² L². One may take eta as small a fixed constant as desired to retain coverable physical order close to its maximum.

The conclusion uses a normalized square-root penalty. A single unnormalized power x^alpha or an arbitrary maximal family need not have its quantitative comparison at the packing threshold. The remaining obligation is to exploit the real degrees within the returns concentrated on one rim or to control connections that pass between widely different scales. This argument neither gives a power price on an arbitrary switch nor asserts a positive ambient fraction uniformly in L. It is a written proof with no Lean replay.

