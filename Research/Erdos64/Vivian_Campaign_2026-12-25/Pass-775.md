# Pass 775 — Chorded large-cell tilings: fixed radial expansion without induced cycles

1 January 2027 UTC. **Open.** The dense-region family of Passes 769–774 used a tiling by *induced* cycles of the triangle contact graph, so all remaining canonical ports within a cell were either intercell or exterior ports. This pass removes the induced-cycle hypothesis across the entire sufficiently large common band: arbitrary real chords inside each chosen cycle, arbitrary intercell reconnections including parallel contacts, and arbitrary ambient exterior degree are allowed. A short-chord compression bill and the earlier sublinear parallel theorem leave a definite positive density of true exterior ports. A new binary-translate gap argument then converts even that reduced density into independently projectable exact power paths. The resulting fixed expansion factor is small but uniform, independent of the cell lengths and of the unknown ambient graph order.

## 1. Setting: choose any disjoint cycles, even heavily chorded

Let H be a true order-minimum dyadic-free graph in the ordinary or one-defect class, with secondary edge minimization permitted. Let U be an actual induced triangle region of induced physical maximum degree at most three. Its triangle contact graph Q is simple and subcubic; all its cycles avoid each band \([2D/3,D]\) for dyadic D, by actual triangle inflation. Assume Q has a complete vertex-disjoint tiling by cycles C_i of lengths \(P<L_i<4P/3\) for one common dyadic \(P\ge2^{64}\). **These cycles need not be induced.**

Every Q vertex has two original cycle incidences, leaving at most one port. Thus actual chords of an individual cell form a matching, and a chord consumes two canonical free ports of that cell. Contacts between different cells use the remaining distinct ports. There are \(u=|U|=3\sum L_i\) physical sites. The aim is a bound on the genuine external vertex boundary S, not merely a count of unused intercell edges.

## 2. All internal chords have a near/far bill

Fix one cell cycle of length \(L=P+\Delta\), \(0<\Delta<P/3\). A chord has shorter cyclic distance d≥2, and gives two actual simple Q cycles of lengths \(d+1,L-d+1\). The latter satisfies \(P/2<L-d+1<4P/3\). Since it cannot be in \([2P/3,P]\), either
* \(L-d+1>P\), so \(d\le\Delta\) (near chord);
* or \(L-d+1<2P/3\), so \(d>L-2P/3+1>P/3+1\). In this case \(d+1<P\) (P≥32) and \(d+1>P/3\); avoiding \([P/3,P/2]\) implies \(d>P/2-1\) (far chord).

Thus there is no medium chord.

### 2a. Near chords: an amortized physical shortening bill

Each near chord can replace its shorter physical interval of d Q-cycle edges by the one chord edge, saving \(d-1\). A family of disjoint shorter intervals including endpoints gives independent real shortcuts in the actual cycle. If total savings reach \(\Delta\), choose a minimal prefix reaching it. Every individual saving is at most \(\Delta-1\), so the resulting actual cycle length lies between
\[
                   P-\Delta+2>2P/3\quad\text{and}\quad P.
\]
This is forbidden. Thus every disjoint-shorter-interval family has total savings at most \(\Delta-1\). This also means if \(\Delta\) is too small to admit a near chord, there are simply none.

Greedily select a longest remaining near interval of length d and discard all intervals intersecting it. Each discarded interval has length ≤d, so its two endpoints lie in the extended cyclic interval of at most 3d edges, or 3d+1 sites, around the selected interval. This extension never covers the entire cell because \(3d\le3\Delta<P<L\). Chords form a matching, hence this group contains at most \(\lfloor(3d+1)/2\rfloor\) chords including the chosen one.

The small exceptional spans are important: d=2,3 give the forbidden Q cycles 3,4, and d=5,6,7 give the forbidden Q cycles 6,7,8. Therefore d=4 or d≥8. For d≥8,
\[
                   \lfloor(3d+1)/2\rfloor\le(7/4)(d-1).
\]
At d=4 every discarded chord has span exactly four, since no smaller near span is allowed. In coordinates with selected interval [0,4], their starts are in [-4,4]. The distance-four matching lies on four residue chains modulo four, each contributing at most one edge once the selected middle edge on the zero chain is fixed. Thus this group contains at most four chords, also at most \((7/4)(4-1)\).

Summing the groups and the independent savings bill, the total number of near chords is at most \((7/4)(\Delta-1)\) when nonempty. Their total port consumption is at most
\[
                              (7/2)\Delta .                 \tag{1}
\]

### 2b. Far chords: sublinear port consumption

Partition the cycle into four contiguous intervals, each with at most \(\lceil L/4\rceil\) vertices. A far chord meets two different intervals, because its shorter cyclic distance exceeds \(P/2-1\) while an interval has span less than \(L/4<P/3\).

For each of the six unordered pairs of intervals, order the chords by their coordinate in the first, and consider increasing and decreasing subsequences of coordinates in the other. Two chords between these disjoint intervals together with the ordinary paths within the two intervals form a simple Q cycle of length \(2+|\Delta x|+|\Delta y|\). Along a monotone subsequence this is the difference of the compensated coordinate x+y or x−y, plus two. The analytic line-set theorem of Pass 772 bounds that set's size by \((6/5)W^{21/50}\). Here its coordinate width plus two is at most \(2\lceil L/4\rceil\le L/2+2\le P\). The increasing/decreasing subsequence product argument therefore bounds chords for an interval pair by \((36/25)P^{21/25}\). Across all six pairs the port consumption of far chords is at most
\[
                              (432/25)P^{21/25}.             \tag{2}
\]
This works for any chord matching, including arbitrary interlacing of chords.

## 3. A positive fraction of ports genuinely leave U

All previous representative contact/spectral arguments between distinct cells work unchanged even when the cell cycles have chords: their actual arc choices use only the original cycle edges. Extra chords are simply unused edges of the ambient graph, and cannot invalidate the physical cycles supplied. In particular sample compatible port intervals as in Pass 771–772; retain arbitrary parallel contacts, and restore the sublinear multiplicity bound \(B\le(42/25)P^{21/25}\). The selected simple representative graph has no cycles through at least four cells (Pass 769), hence at most \(3(k-1)/2\) edges, where k is the number of cells. Taking expectations with retention probability≥9/49 gives at most
\[
                       (49/3)B(k-1)
\]
total intercell port incidences.

Write \(h_i\) for the number of distinct canonical free ports of cell i at which we choose a genuine exterior edge. Those not used by a chord or an intercell contact have induced physical degree two, so must have an exterior incidence in H except for the possible one genuine bivalent defect. Subtracting (1), (2), and the intercell bill from the total ports yields
\[
 \begin{aligned}
 \sum_i h_i
 &\ge\sum_i\left[L_i-\tfrac72\Delta_i-\tfrac{432}{25}P^{21/25}\right]
                  -\tfrac{2058}{75}P^{21/25}(k-1)-1\\
 &\ge k\left[P/6-\tfrac{1118}{25}P^{21/25}\right]-1 .
 \end{aligned}
\]
Indeed \(L_i-\tfrac72\Delta_i=P-\tfrac52\Delta_i>P/6\). Since \(P\ge2^{64}\), \(P^{4/25}>1024\) and \((1118/25)/1024<1/21\). Therefore
\[
                 \sum_i h_i > (5/42)Pk-1
                               \ge \frac1{12}\sum_i L_i .    \tag{3}
\]
The last inequality uses \(\sum L_i<4Pk/3\), and the tiny end loss of one is covered by the strict surplus (P≥2^64, k≥1). This is an actual positive density of exterior port **vertices**, even in the presence of all chords and intercell contacts. Their other endpoints may repeat arbitrarily and have arbitrary ambient degree; we still need to convert to distinct labels.

## 4. A binary translate bank for any positive port density

Here is a new elementary trick to turn the lower free-port density into private exact powers without requiring distance-two pairs.

Take six dyadic bases \(P_j=32\cdot8^j\), \(0\le j\le5\), and integer shifts \(t_j=13P_j/16\). Let \(\mathcal T\) be all 64 binary subset sums of the \(t_j\). Its largest element is below \(K=2^{20}\). For any two distinct shifts, let j be their largest differing bit. The sum of all smaller shifts is less than \(t_j/7\); their absolute difference d satisfies
\[
     2P_j/3 < (39/56)P_j < d < (13/14)P_j\le P_j-2 .
\]
Such a distance d is a genuine usable port-pair distance: along a physical triangle-cell segment of d contacts, appending both real exterior edges realizes every integral length in \([2d+3,3d+4]\), which contains the power \(2P_j\).

Let A be any set of selected exterior port coordinates in a contiguous block of at most K triangle positions. If A had no pair of distance usable in this manner, the 64 translates \(A+t\) for \(t\in\mathcal T\) would be pairwise disjoint (an equality between two translates would display a usable difference). Their union fits in an integer interval of at most 2K sites. Hence such a block has \(|A|\le K/32\). In particular a block with more than K/32 exterior ports supplies an actual proper power-price path between two of its ports, of one of the six prices \(2P_j\); choose the direct arc wholly inside the block. Same exterior label would itself give a physical forbidden cycle.

Partition every cell cycle, by a cyclic starting point of choice, into disjoint consecutive blocks of size at most K, all but perhaps the last of size K. As \(L_i\ge K\), their total number is at most \(2\sum L_i/K\). The low blocks, with ≤K/32 ports, account for at most \(\sum L_i/16\) ports. Equation (3) therefore guarantees at least
\[
                \frac{(1/12-1/16)\sum L_i}{K}
                       =\frac{\sum L_i}{48K}
\]
high blocks, since no block has more than K ports. Choose a genuine power path in every high block. Their interiors lie entirely in disjoint physical blocks, including within the same cell; no shared vertices other than possible actual exterior labels.

Project separately at each of the six equal prices. Each projection is simple and has no dyadic; a cycle in it would lift via actual disjoint interiors, and a repeated endpoint pair would be a physical dyadic of twice the price. Each is a strictly smaller graph when nonempty, so has at most 2|S| edges by the true-order-minimum comparison. In total the chosen high blocks number at most 12|S|. As a result,
\[
                  \boxed{|S|\ge \frac{|U|}{1728\cdot2^{20}}.}
\]
This is a uniform nonzero vertex-expansion coefficient for all cell lengths, all their internal chord matchings, all intercell contact patterns, and all ambient exterior degrees in the stated common-band range. For a nearly tiled ball charge untiled sites as part of the exterior of the actual tiled subset, as usual.

## 5. Interpretation and checks

[Arithmetic control](check_pass_775.js), [receipt](check_pass_775.txt) verify the near-interval local packing inequalities including the special d=4 case, the 2,016 pairwise usable binary shift differences and final constants. The chord, cyclic-arc and translate-packing arguments are written general proofs; the finite small-gap check is not an order census.

The result removes a substantial structural assumption from the large-cell family. In particular, a full cubic triangle-inflated region whose quotient is just one Hamiltonian cycle with arbitrary chords and allowed length \(L>2^{64}\) in one common band cannot have zero exterior boundary (apply the positive exterior-port count directly: all its canonical ports would have to be used by chords). This is a conditional structural exclusion, not a claim about non-Hamiltonian quotients or a new absolute vertex ceiling. The exact numerical threshold can be improved, but the new fixed coefficient does not deteriorate with cell size. Mixed arbitrarily unequal scales and general non-triangle regions remain open. Native Dot only.
