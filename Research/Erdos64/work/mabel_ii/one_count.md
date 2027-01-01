# A single count of true prices can replace the moving windows

1 January 2027 UTC. A further alternative to [the low nominal result](low_windows.md), now for a prefix of length comparable to the true maximum. It uses the [fixed runs in each fixed prefix](prefix_runs.md) and [very short rail estimate](short_fan.md). In this proof an accounting price in a projection is never used in place of a physical step.

## 1. Theorem

Use the ordinary setting of [all prices §1](all_prices.md#1-statement) at a rigid opening with a marker-free cycle C of at least \(cM\) logical steps. Fix \(J,\delta>0\) for the cheap, actual unit or positive interval alternatives, and \(0<\lambda\le1\). There are a fixed large H, a fixed small \(\epsilon>0\) and a finite ceiling on M under the following test. Except at edges with both ends among \(\epsilon M\) exceptional sites, every other edge f beyond the fixed alternatives has true maximum \(p_f\ge H\) and, at **some** integer \(b_f\in[\lambda p_f,p_f]\),
\[
                   |A_f\cap[1,b_f]|\ \ge\ b_f/2-\epsilon p_f.     \tag{1}
\]
Here \(A_f\) is the true price set. In particular **one count at \(b_f=p_f\)** suffices. There is no test of subintervals. One can also leave untested, beyond the same threshold, edges of actual consecutive width at least a fixed fraction \(a_0 p_f\). In this latter version constants can also depend on \(a_0>0\).

Argue on a denial with \(M\to\infty,\ h=\min_F p_f\to\infty\), \(o(M)\) exceptional sites, errors uniformly \(o(p_f)\). As in [nominal §2](nominal.md#2-charging-the-minima-without-any-count-near-zero), reclassify a further fixed positive-excess class so the remaining designations F have \(R d_f\le p_f/2\) for the fixed donor ratio R. If needed decrease the common fixed margin. This uses [signed pricing](../astra63/signed_global_tradeoff.md#4-closing-the-terms) independently of (1). The following consequences of [the donor comparison](unit_toll.md#2-keeping-the-entire-exterior) remain available:
\[
 \begin{split}
    \sum_{D\cap F,\ p_f\le b} p_f &\le C_1(|E(D)|+b),\\
    |E(D)|&\ge\beta s j\quad\text{if j designated edges have }
                p_f\in[s,2s),\ j\ge j_0 .                       \tag{2}
 \end{split}
\]
Here D is any one real logical simple cycle in the entire original opening. The first estimate uses interpolation with endpoint losses \(O(b)\) on just the chosen positions, and the second follows by absorbing the additive term at a large fixed \(j_0\).

Take a parameter \(K\to\infty\) sufficiently slowly so that \(K^{20}\le h\), the error in (1) is at most \(p_f/K^2\), and
\[
                       E_f\ge a d_f-p_f/K^2                      \tag{3}
\]
uniformly on F for the fixed signed coefficient a. No rate of the fixed-fraction run estimates is needed. This parameter is independent of the later choice of support. For clarity K here is a dimensionless allowance, not the circuit-minimum parameter of the original notation.

## 2. A support and the short paths that it would need

Use the maximizing system of [all prices §3](all_prices.md#3-a-largest-admissible-support) with normalized rank allowance **K** instead of \(K_2\), a fixed large minimum-cost coefficient \(K_3\) and the same small fixed \(\sigma\). Thus the real 2-connected support L contains C, has m edges, cycle rank \(g\le Km/P\), and total realized minimum length at most \(K_3m\). The available domain U has cap \(P\ge h\) on true F prices and at most \(\sigma m\) marks and missing sites respectively, with full stars off its marks. Allow also the initial C without a cap. Choose \(K_3\) above the initial minimum bound and above \(2J(1+1/\min(\delta,a))+2\) after decreasing the fixed coefficients.

The sum of available F maxima on L is \(O(m+gP)=O(Km)\) by averaging (2) on actual simple circuits as in [all prices §2](all_prices.md#2-inputs-with-their-uniformity). Thus the number of such positions is \(o(m)\), since \(K/h\to0\). Use real clipping on the initial C. The [nested activation](all_prices.md#3-a-largest-admissible-support) therefore supplies \(k=\Omega(m)\) private paths with at most \(z\le k/100\) off-L labels, disjoint roles and highest designated bands \(s_i\le P\), each inside the corresponding nested available graph \(U(s_i)\). On the initial system only \(s_i\ge h/2\) is required. They have distinct starts on L and no L edges or further L sites except possible final contacts. It suffices to show that on at least half of them their logical lengths satisfy
\[
                                  q_i\ge100s_i/K.                 \tag{4}
\]
The numeral 100 allows room for the rank cost of the reserved mates.

Take the list violating (4). On a path Q write b for its total maximum and d for its total minimum. Its best actual interval excess E satisfies
\[
             E\ \ge\ a' d+c'\sum_{\rm fixed,\ p>J}p_e
                                      -O_J(q)-b/K^2
\]
for some fixed \(a',c'>0\) by (3), the fixed positive alternatives and addition, using offered units alone where chosen. Since \(q=O(b/K)\), all paths with \(E\le b/K\) have \(d=O(b/K)\) and fixed expensive bill \(O(b/K)\). Every such path has a designated slot f with \(p_f\asymp b\asymp s_i\). Otherwise on a contrary sublist all individual maxima are \(o(b)\) and the nonbare terms with unit differences and linear excess cardinality have total maximum \(b-o(b)\). [Uneven interpolation](../astra63/uneven_sumsets.md) gives \(E\ge b-o(b)\), impossible. Use the largest designated slot as f.

Those with \(E>b/K\) cost at most \(z+o(m)\). Omit sole arrivals at external labels in this positive list. Each remaining path is cyclic in its union with L, and charging the positive arm intervals against the realized minimum length of L as in [rail systems §5](rail_system.md#5-logical-application) pays \(O(Km/h)=o(m)\) paths. No aspect of this charge uses a bounded rank constant.

It remains to count paths of \(q_i\le100s_i/K\) with their indicated whole slot f in the band \([s_i,2s_i)\), all other costs fixed at minima. Denote that additional cost by \(v_i=O(s_i/K)\). We can use the full true slot at this offset, or individually test its \(b_f\) prefix with that same offset. Distinct band tests never create two visits to any slot on the same circuit.

## 3. At or below the average rail length

Put \(W=\lfloor P/K\rfloor\) in the capped case. Thus \(g=O(m/W)\), and W diverges uniformly since \(P\ge h\). On any sublist with \(s_i=O(W)\), [rail systems §§1–4](rail_system.md#1-a-physical-statement) give a cost at most \(z+o(m)\). We give the exact changes to its hypotheses.

Each arm uses \(A_f+v_i\), with small minimum, linear excess cardinality and a unit step. The one-label and ordered tests now use [one prefix at each radius](count_fan.md#3-one-count-at-each-independent-radius) on the same arms, using the translated prefixes only, which have comparable heights and lower count of half up to little-oh. With a common last segment its minimum adds \(o(s_i)\) at different labels, and the unshifted same-label test uses neither copy. Use the tied version there. The proof of [two rails](two_rails.md), the [reserve construction](reserve.md), [several labels](several_hubs.md) and [shared stems](shared_stems.md) uses no further count beyond linear excess cardinality except for the comparable-distance **local** estimate. Obtain this last estimate from the two-rail conclusion by the subdivision in [shortcuts §2](shortcuts.md#2-a-local-count-and-a-consecutive-interval). The geometric sum uses the actual small minima, and the projection estimates can all use bounded projected circumference by interpolation. This is the dependency check of [nominal §3](nominal.md#3-short-private-paths-across-arbitrary-relative-prices). For the optional wide type use [nominal §6](nominal.md#6-wide-menus-may-be-left-untested), treating each of the two types separately.

The same proof holds on the initial system C for \(s_i=O(M)\), taking W equal to M. Higher prices with \(s_i/M\to\infty\) on C are excluded as in [all prices §2](all_prices.md#2-inputs-with-their-uniformity), at loss at most \(2z+o(m)\).

## 4. A summable local estimate above W

Now take a capped sublist with \(s_i/W\to\infty\) uniformly. For arrivals at an off-L label reserve one of **smallest** band at each such label in this sublist. This costs at most z. Regard its start as an anchor on L and its path as the common last segment, used backwards at minimum only at a genuine traversal to that anchor. The anchors are distinct from the other starts. At coincident labels turn immediately without using the common last segment. In a given class \(s_i=s\) the logical length and extra cost of any extended route are \(O(s/K)\). Use the same model with no extra segment at on-L labels.

Partition the realized L at junctions and into disjoint bins of physical diameter at most W, always cutting between logical vertices, skipping oversize edges. Junction sites are singletons. There are \(O(m/W)\) bins by the degree sum and total length. We claim that for any ordered pair of disjoint subintervals of bins (singletons allowed), the number of band-s routes going between them with starts on the first is bounded by \(B_s\), where
\[
                          \sum_{s} B_s=o(W)                     \tag{5}
\]
over the occupied high bands. All estimates here are uniform **per pair**. The pairs can be different at every scale.

Indeed any circuit in this two-rail layout using t indicated arms has logical length at most \(2W+O(ts/K)\). Its rail segments are disjoint. At \(t\ge j_0\), (2) forbids it for large members. It follows that the list length is at most an absolute constant times the maximum of one and the largest sizes of a single-label and an ordered sublist. To check the quantitative form of [the bounded-traversal argument](nominal.md#4-a-local-two-rail-test-with-a-bounded-number-of-traversals), strictly between two guards on the first rail and strictly on one exterior side on the second there are fewer than \((2j_0+2)^2\) different labels. Otherwise a monotone subsequence of distinct labels weaves into one simple path, closing with the guards to a forbidden circuit. Pay the two exterior lists of the extreme guards by this bound. The [inversion block procedure](two_rails.md#3-paying-every-inversion-block-on-a-single-simple-cycle) on the rest uses fewer than \(j_0\) blocks, by the same simple circuit bound with ties turned directly at the meeting label. Each block has at most the preceding exterior-list bound times the single-label load in partners. Only eleven times the number of partners need be removed. The rest are ordered.

At one label and on an ordered list use the physical first coordinate plus the oriented second coordinate, of total diameter at most \(2W\). For the latter keep the same additional cost of the reserved mate at a label only in comparisons between different labels. On the designated f truncate its menu at \(b_f\) **before** adding the designated extra costs. The resulting heights are comparable to s, and after dividing into boundedly many dyadic height classes, the deficit at each height, as well as any stem cost, is at most
\[
                              D=C_2s/K
\]
with a fixed \(C_2\). Both shifted and unshifted versions are covered. For each fixed \(A>1\), on the bands \(s\ge P/A\), there are just \(o(W)\) entries per ordered pair by [the short-fan theorem](short_fan.md) and [its tied version](count_fan.md#2-ordered-lists-with-tied-labels). Indeed \(\log^4 s=o(W)\), since \(K^{20}\le h\le P\). The true minimum of f is \(O(s/K)\). By [the fixed-fraction runs](prefix_runs.md), every fixed positive fraction of the tested range has the required linear number of starts **in its prefix**, even with the additional shifts \(O(s/K)\). This uses \(b_f\ge\lambda p_f\) at fixed \(\lambda>0\). In the optional wide class a pair with gaps \(O(W)\) is already impossible by the true mesh and interval test of [nominal §6](nominal.md#6-wide-menus-may-be-left-untested).

For \(s<P/A\) use [the quantitative estimate (3)](count_fan.md#2-ordered-lists-with-tied-labels), increasing the constant to include the single-label bound. It gives
\[
          B_s\le C_3\left(s/K+(1+K)^2\log^4(2P)\right)
                                   \log^5(2+P/s).               \tag{6}
\]
Here \(W/D=O(P/s)=O(K)\). The second term, summed over the \(O(\log(2K))\) possible high bands, is \(o(W)\). The first divided by W sums to \(O((1+\log A)^5/A)\) on this range. First hold A fixed, then let it grow. The constants in (6) do not depend on A. This proves (5).

## 5. Paying all high bands on the same support

For links between different bins, retain one representative per distinct unordered bin pair at one band s. A simple cycle of t bins lifts with at most \(tW+O(ts/K)\) logical steps. Two consecutive representatives that would use the same stem instead meet directly at that label. No other visit to it occurs. By (2) this simple projection has bounded circumference, hence \(O(m/W)\) occupied pairs by taking a longest-path endpoint in every subgraph. Sum (5), allowing both directions. This costs \(o(m)\) starts.

Inside individual bins work with the closed spans from each start to its anchor, on the linearly ordered degree-two vertices. For each band s, call a bin large if it has at least \(j_0\) disjoint closed spans of this band. Choose \(j_0\) in each large bin, all at this same s. They can be installed simultaneously, since spans in different bins are disjoint and any two spans using the same anchor would intersect. The actual substituted paths are private. Take one designated position on each substitution. In a uniform even subset of the changed support each changed bin occurs with probability one half, and when present all its designated positions belong to a single simple circuit by degree two. Each changed chain is cyclic by the old cycle and substitution. Apply (2) and average. If there are a large bins,
\[
                       \beta s j_0 a/2\le m+O(j_0 a s/K),
                    \qquad a=O(m/s).
\]
All starts in such bins together cost \(O(mW/s)\) in that band, since an individual bin contains at most \(W+1\) original sites. This is \(o(m)\) summed geometrically from a lower scale whose ratio to W diverges.

In any remaining bin stab the spans by fewer than \(j_0\) sites. At each stabbing site pay one possible start there. Count all spans meeting the site from the left by the ordered-bin estimate **before** requiring monotonicity, with the target interval on the right including the site. Reflect for the other direction. Hence the whole charge for those bins is
\[
                   O\left((m/W)\sum_s(1+B_s)\right)=o(m).
\]
This proves the high case after the initial mate loss. No disjointness across bands was assumed in the even-set charge.

Combining §§2–5 proves (4). More explicitly, a contrary list of \(k/2\) short paths leaves at least \(k/2-z-o(m)\) after the initial positive-excess charge. Split by the optional wide or counted type, then by a bounded relative price or diverging ratio. Some sublist of size at least \(k/10\) survives along a subsequence. The cost of at most two further losses per label is insufficient.

## 6. Growth without a repeated price cut

As in [all prices §4](all_prices.md#4-growing-by-a-factor-tending-to-infinity), reserve the least-band arrival per off-L label on the long list. Some band s retains \(d\ge m/\sqrt{s}\) paths, every one of length at least \(100s/K\). Adjoin these and any needed mates to L. They all lie in \(U(s)\). We have
\[
             m'\ge m+100ds/K,\quad m'/m\to\infty,\qquad
                  g'\le g+2d,\quad g'(2s)\le Km'
\]
eventually. Indeed \(d\ge m/\sqrt{s}\), \(s\ge h/2\), so \(\sqrt{s}/K\to\infty\). The new rank cost times \(2s\) is at most \(4ds\). The old rank costs at most \(2Km\) in the capped case, and at most \(2ds\) initially since \(g=1\). This leaves a new cap \(2s\) at the original allowance K. The marks and missing sites cost \(O(m)=o(m')\).

For the minimum bill, all new F positions cost \(O(m'+g's)=O(Km')\) in summed true maxima by (2) and averaging. Thus the error from (3) totals \(O(m'/K)\). Use positive excess at the fixed expensive positions and the cheap or unit minima, pricing the whole old L at its fixed minimum length \(O(m)=o(m')\). The cycle excess sum in [the minimum audit](all_prices.md#5-restoring-the-same-constants) gives the original bound \(K_3m'\). All enlarged paths are genuine ears, pairing each required first pair through its actual off-L label. The larger support is admissible at the same K, a contradiction. This proves §1.

This proof has a different purpose from [low nominal pricing](low_windows.md). A count on a single shifted window far from zero is not the prefix condition (1). Conversely (1) gives no moving half lower bound at arbitrary locations. The proof does not establish (1) for every genuine slot at fixed thresholds.
