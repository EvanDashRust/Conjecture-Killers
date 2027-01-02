# Pass 950 — Leviathan: direct wide-bank gap extraction with only cross-pair banks

The cheap-rail quadratic maximum threshold in Pass948 is unnecessary in a sufficiently wide actual bank. The original bank already excludes a common interval of transverse prices; Pass915's sharp low-hull and opposite-color fan apply to that interval even when **no same-color exterior banks exist**. This handles cheap rails, expensive fans, and no-packing states together whenever the bank has the stated width. It also isolates the entire first high price in one physical owner.

## 1. Bank window without an all-pair assumption

Use the actual two-class state of Pass946/947. A and B are nonempty disjoint sets of actual labels, U is a connected ordinary region of strict closed order <N, and every actual opposite-color pair has an exterior full interval [l+e,u+e], |e|<=sigma, internally outside U. Old same-color pair banks are NOT required. The shortest transverse price is t, and its actual chosen pair has shift zero. Put W=u-l, E=u-2l, T the next power of two at or above t+l (t+l>=3), g=T-t-u. Avoidance gives 0<g<t-E; E may be negative. All cross prices in the common integer interval

    [t+g+sigma, t+g+W-sigma]

are forbidden, since every actual pair shift then covers T. Define

    a0=t+g+sigma-1, b0=t+g+W-sigma+1.

If b0>3a0+2 and the actual maximum transverse price P<=a0, the whole transverse ratio is bounded by a0/t; in particular P<2t-E+sigma. Otherwise P>=b0. Take a the largest actual transverse price <=a0 (exists since a0>=t), and b the least >=b0. These are adjacent actual transverse prices, with b>3a+2. A sufficient width condition independent of the unknown gap g is W+1>=4t-2E+4sigma: substituting g<t-E gives b0>3a0+2. The precise condition is W>2t+2g+4sigma-2.

## 2. Direct physical descent; no demand for same-color banks

Form the induced low hull F of all actual old labels and all ordinary sites on actual transverse proper paths of price <=a. By Pass915 §2, no transverse proper path wholly inside F exceeds a (the proof involves transverse witness tails only). A path of price b must therefore contain a nonempty ordinary excursion outside F, in a real connected component Z of U minus its ordinary low hull.

Keep every actual adjacent contact as a new label, retaining original labels' colors. Color ordinary contacts freely to separate the two distinct ends of that excursion; if both are old labels they are the opposite-color terminal ends of the old path. The cut is nonempty. For every opposite-color pair of new labels use the true disjoint opposite-color low approaches of Pass915 §1. If an end is an old label its approach is trivial. The two approaches end at distinct original labels of opposite colors and cost c<=a in total. Thus only old cross banks are ever used. Each new cross pair receives its old bank shifted by the actual c. The concatenation is simple, because the two approach interiors lie entirely in F and avoid all old labels, the old exterior is internally outside U, and the new proper interior lies in Z. New exterior paths are allowed to use other new labels as usual. Pair-dependent shifts can be chosen independently; no simultaneous arbitrary path choices are installed.

Every new cross path p lifts to an old transverse path of length p+c visiting an ordinary site outside F. It cannot be <=a, hence is >=b. Consequently

    d' >= b-a >= W-2sigma+2,
    d' <= b (the selected old-price-b excursion),
    e'_xy in [-sigma,sigma+a],
    W'=W.

The reference bank remains [l,u]; if instead normalizing the shift of the child's shortest pair, its new absolute shift spread is at most 2sigma+a (and its signed surplus must be rebased by the actual shift). Every ordinary star of Z is retained relative to the parent, no new low ordinary site is created, the original defect is not duplicated, and the ordinary rank strictly decreases. The child never increases physical closed order. No max-degree, connectivity beyond the actual ordinary-region hypothesis, all-pair bank, packing, or new minimum assumption is imported.

This replaces the wide-bank large-maximum test in Pass948, previously quadratic in t, by a direct linear maximum threshold. It also bypasses serial separator factoring in this regime. The earlier cheap/fan/zero-packing results retain value for conditions outside this wide window and for their independent packing information.

## 3. A first high path has exactly one outside excursion

The lower bound b-a on excursion price holds for **every** excursion of any original transverse path, since its two distinct endpoints are either original opposite-color labels or include an ordinary low-hull site. These ends have the same disjoint opposite-color approaches with total <=a, regardless of how other contacts were colored. The lifted path visits an ordinary site outside F, so its price is >=b. If a path of actual price b had two nonempty outside excursions, their edge lengths alone would total >=2(b-a)>b (as b>2a), impossible. The closure from §2 guarantees at least one. Therefore it has precisely one, costing p in [b-a,b], with total remaining old path cost <=a. This is an actual single connected owner, not merely an arithmetical residual price. The uniqueness assertion also holds for a b-price path already known to leave the hull when b>2a without the stronger closure condition.

For a high old path of price P0, the number of outside excursions is at most floor(P0/(b-a)); each must physically pay the full gap cost. We make no assertion that distinct excursions lie in distinct owners, or that they can be installed on a shortest path.

## 4. Status

With W+1>=4t-2E+4sigma there is either a bounded transverse maximum P<2t-E+sigma or a strict full-star physical child whose minimum is at least W-2sigma+2. This is a direct, gap-based way to reach the comparable-width regime without the high-damage or cheap-quadratic intermediate alternatives. It does not bound P' or the label count of this child, and does not imply that its signed surplus is positive. If the original width is merely comparable to t, or the spread/debt is too large, the displayed separation may fail. That is the next physical obstruction, not an absolute class ceiling. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass950.js) enumerate exact common dyadic windows, finite actual colored hosts including explicit long-gap corridors, opposite-color lifts and one-excursion controls. [Receipt](check_pass950.txt). These tests are artificial finite graphs and do not constitute new minimum-counterexample existence evidence.
