# Pass 184 — centred exact interpolation, improved unary exponent, and finite support budgets

Dec 26, 2026 UTC. Unrestricted Erdős #64 remains open, no Lean certification. This is an improvement to the arithmetic/physical closing step in the principal branch's [moving chains](https://github.com/EvanDashRust/Conjecture-Killers/blob/a5dd2549837d7d338fc12c10bba28c1b0aa732da/Research/Erdos64/work/astra63/moving_chains.md) argument, and a finite-support budget for its stated local comparison inputs. The conditional core-order proof in that branch is not independently certified here.

## 1. Mixed-gcd central interval

Use the setup and Kneser residue argument in [uneven sumsets](https://github.com/EvanDashRust/Conjecture-Killers/blob/a5dd2549837d7d338fc12c10bba28c1b0aa732da/Research/Erdos64/work/astra63/uneven_sumsets.md). Let A_i be integer menus with minimum 0, width 0<w_i<=H (integer H>=2), and gcd either 1 or 2. Let W=sum widths and K=sum (|A_i|-1), so W>=K. The menus are independently usable, not operations on one repeated support.

**New lemma.** If K>=256H, then their sum contains every **even** integer in [W/4,3W/4]. No single common gcd need be selected at the cost of discarding an uncontrolled fraction of width.

First recall a reserve refinement of the cited proof. Suppose a collection of menus with max width H has a subcollection of gcd-one menus whose K-mass is K_1 >=8H. Construct two disjoint reserves from gcd-one menus only, in order of decreasing excess-to-width ratio, stopping each reserve at K-mass at least 4H. They use at most 10H of K-mass and total width at most
```
                         10H W_1 / K_1,
```
where W_1 is the total width of the eligible gcd-one menus. The prefix-average argument applies within that subcollection. A reserve surjects modulo every packet width in [H,2H] by the residue argument of uneven sums: for q>1 dividing the packet width, a gcd-one menu has at least 2 residues mod q, and the number of elements in its occupied classes is at most r*g/q+1 if the width <=g. Hence r-1 >= (|A|-1)q/(2g), summing gives the needed bound q-1 at K-mass >=4H. The Kneser stabilizer argument then gives surjectivity. All remaining menus, of ANY gcd, may be assigned to the currently shorter side, so long as the two initial reserve widths are <= half the total width. Group each side's nonreserve menus into packets of widths in [H,2H] and one leftover shorter than H. Every packet offers 0 and its maximum; since the partial sum surjects modulo that maximum, maximal representatives translated by the maximum give at least that many new elements, independently of the packet's gcd. The two output hulls are balanced to within H. Their total holes are bounded by reserve widths plus 2H. If this is <=W/8, the box argument fills every sum between W/8 and 7W/8. This is the original filling proof with the reserve candidates restricted, not a claim that arbitrary gcd-two sets are themselves gcd-one.

**Case 1.** The gcd-one menus carry at least half the total K. Use those as reserve candidates. K_1>=K/2>=128H. Reserve widths plus leftovers are at most
```
                  20HW/K + 2H <= 22HW/K < W/8 .
```
The two hulls have minimum width >=(W-H)/2, so the box condition holds and the sum contains the full central interval, hence all requested evens.

**Case 2.** The gcd-two menus carry at least half the total K. Keep them all and normalize by 2. From each gcd-one menu with even maximum keep just 0 and that maximum. Pair the gcd-one menus having odd maxima arbitrarily, keeping just 0 and the sum of the two odd maxima in each packet. Discard at most one leftover odd-max menu. These are actual choices in separate independent menus. Normalize all these even choices by 2 as well. Max normalized width is at most H, all minima zero, and total normalized width W'=(W-delta)/2 with 0<=delta<=H. The original gcd-two menus become gcd-one with unchanged excess K_2>=K/2. Use them as the only reserves. Their selected width plus leftover loss is at most
```
                  20H W'/K + 2H < W'/8,
```
since W'>=(K-H)/2 and K>=256H. The same filling argument gives every integer in [W'/8,7W'/8]. Rescale by 2. The even-price interval [(W-delta)/8,7(W-delta)/8] contains [W/4,3W/4] because W>=256H and delta<=H. This proves the mixed-gcd lemma.

The selection is by **excess mass**, not by common residue or a move that assumes signed choices are all physically available.

## 2. Centre-width coordinates improve the closing observation from O(H^4) to O(H^2)

Use precisely the physical hypotheses of the closing observation in moving_chains: an ordered simple baseline with independent disjoint sections of minimum price chosen, each section offering actual positive-width alternative passages of price <=H, width<=H, gcd of differences 1 or 2. Connector prices are <=H. At a site of the baseline in each section there is an actual private arm to one external common apex, of price a_i<=H, meeting the baseline only at its start. An arm can conflict with alternatives in its own section, but not any other. The baseline is oriented, and x_i is the actual baseline coordinate of the arm in section i. Section i has price-difference menu A_i, width w_i, excess K_i. All coordinates, arm lengths, and prices are actual integer edge counts.

**Theorem.** Let
```
 z_i = x_i + (1/2) sum_{j<i} w_j,
 Gamma = max_i (z_{i+1}-z_i)/K_i.
```
The augmented span z_last-z_first is O(H Gamma); in particular, a dyadic-free such graph has O(H^2) sections. This improves the previous O(H^4) bound. Since 1<=K_i<=w_i<=H and x_{i+1}-x_i<=3H, we have 1/2<=Gamma<=4H. Every augmented step is positive, at least 1/2 and at most 4H. The degenerate one-section case is trivial.

Proof. Suppose the augmented span is greater than a sufficiently large constant times H Gamma. Take a dyadic D in [4096H Gamma,8192H Gamma). We can choose the initial arm, then the first two arms at augmented offsets >=D and >=2D. Their overshoots are <4H. Color the three arms by the bit x_i+a_i modulo two. Two share a color; name them i<j. Their augmented separation is within 4H of a target Y, either D or 2D. The original simple baseline segment closed by the two arms gives even base B=x_j-x_i+a_i+a_j. Exclude both endpoint sections from substitution, so both arms remain disjoint from all substitutions. Every other complete section between the endpoints is available, with total excess K_mid and total width W_mid. From the definition of Gamma,
```
 K_mid >= (z_j-z_i)/Gamma - K_i
         >= (4096H Gamma - 4H)/Gamma - H > 256H .
```
Here Gamma>=1/2. The centre of the intended interval of achievable cycle prices is
```
 B + W_mid/2 = (z_j-z_i) + a_i+a_j - w_i/2 .
```
Consequently |Y-B-W_mid/2| <= 7H. As W_mid>=K_mid>256H, the exact required gain Y-B is in [W_mid/4,3W_mid/4]; it is an even integer. Section 1 supplies that gain using independent actual substitutions in the middle sections. The two unchanged arm routes close a simple physical dyadic cycle, contradiction. QED.

For illustration one may take a span threshold 20,000 H Gamma; then the two target crossings exist with plenty of room. The argument avoids the earlier fixed deficit of order H^2. Rather than choosing two sources at baseline distance D minus a predetermined deficit, it targets the **centre of actual available width** via the augmented coordinates. This also gives a useful quantitative variant when rich menus make Gamma smaller than its trivial O(H) bound.

Independent finite controls in CenteredClosureControl.js: 52 large mixed-gcd menu families (106,496 menus, 143,569 central even price checks, max total width 29,016) used literal exact bitset sumsets, all central intervals present. 300 centered-crossing/parity tests (max H=20; 44,559,449 sampled section increments including the deliberately sparse coordinate case) all passed; minimum number of intervening sections divided by H was 1,337.375, maximum absolute center error divided by H was 4.5. These test the arithmetic construction, not the existence of the required physical sections in a least graph.

## 3. Consequence for the principal congruent-core order estimate

Read the now-current principal [congruent core order proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/a5dd2549837d7d338fc12c10bba28c1b0aa732da/Research/Erdos64/work/astra63/congruent_core_order.md), [direct unary test](https://github.com/EvanDashRust/Conjecture-Killers/blob/a5dd2549837d7d338fc12c10bba28c1b0aa732da/Research/Erdos64/work/astra63/direct_unary.md) and moving chains. It independently resolves the T-accounting which was left open in Pass 183.

In the moving-pole lemma, each packet and intervening buffer has O(1+h) transitions of bounded bare size; the proof obtains a nonconstant price menu of difference gcd one or two at any chosen packet ends, and a direct apex contact in the packet. For the resulting sequence of sections and connectors all costs are H=O(1+h), and the paths to the common apex are private (the same support argument as in moving_chains). Apply the strengthened closing observation: **O((1+h)^2) packets**, hence O((1+h)^3) transitions rather than O((1+h)^5). This uses the full original packet congruence and direct-contact results, not just a count of bivalent sites.

In the persistent-pole argument the successful chunks have an absolute bound on their sizes, so the new closing lemma still gives an absolute bound on consecutive successes. That part of the charge and the threshold h=ceil(C0 L) are unchanged. In the final moving-chain accounting replace the O((1+h)^5)-transition group size with a sufficiently large O((1+h)^3) group; trimming 2h+4 at each end remains negligible. All fold-failure projection counts stay exactly the same.

Thus conditional on the principal graph proofs and their finite support comparisons, the pooled core order estimate improves from
```
                 sum |K| = O((u+|Y|) L^8)
```
to
```
                 sum |K| = O((u+|Y|) L^6).
```
Indeed A_0=(|B|+|Y|)L=O((u+|Y|)L^3), and the moving cost is now O(A_0(1+h)^3), h=O(L). The persistent cost and all other layer charges are unchanged and smaller. This reduces the exponent two powers without changing the order convention or making a claim that a fixed finite minimum can be sent to infinity.

## 4. Local finite-support budget for that conditional proof

The principal statement takes N=infinity for clarity in an unbounded-order contradiction. A useful finite variant is available **for small enough physical supports**, not for arbitrary sections of an unknown fixed minimum. Here is a budget audit to keep that distinction explicit.

Let N be the actual least one-defect order, and let all cores, marks, private decorations and actual labels be embedded in one physical dyadic-free X with |X|<=N. Require the order of each core together with all its private decorations (excluding common outside labels) to be <=N-100. If cores share original marked vertices as allowed in the principal theorem, count them in each support for this budget. Subject to the same graph dependencies, its local comparison argument and the improved O((u+|Y|)L^6) estimate then remain valid at finite N. In particular this is not an estimate for a core whose support nearly fills the least H.

The reason is that the local comparisons visible in this proof chain are bounded-additive over their actual physical supports:
- Folding a selected core piece and its attached contacts or marked poles identifies exterior ends to one apex; it adds at most one fresh site. Pruning a leaf decreases order. This includes the initial markings, leaf and persistent-pole folds, and moving-group folds.
- The W terminal edge/two-edge comparisons and the W+triangle comparison in [unbounded group strands](https://github.com/EvanDashRust/Conjecture-Killers/blob/a5dd2549837d7d338fc12c10bba28c1b0aa732da/Research/Erdos64/work/astra63/unbounded_group_strands.md) use one physical private pole with its folded fresh end plus at most three additional physical vertices. The two-pole spacer comparisons in [folded spacers](https://github.com/EvanDashRust/Conjecture-Killers/blob/a5dd2549837d7d338fc12c10bba28c1b0aa732da/Research/Erdos64/work/astra63/folded_spacers.md) use two private poles once each, with at most one/two extra connector interiors and their own folded ends. The three-arm and D/W theta tests use at most three disjoint poles once each and bounded connectors; even counting all fresh endpoints separately, fewer than 20 extra vertices suffice. The direct-unary extra three-arm rule is the same three-pole comparison for connector prices at most three.
- The finite congruent-piece theorem uses its selected piece with decorations and one shared apex, plus these same local comparisons. The two-extra-bivalents fixed-pair input is an order-free theorem; the weighted interior-link and SPQR geometry comparisons are abstract path calculations, not invocations of minimality at some larger graph. The direct-unary final finite classification is a bare graph/path test. The moving-chain closure is an explicit physical dyadic on the route and needs no larger-order comparison.
- In a successful persistent-pole chunk, deleting the fixed pole and folding it among the actual labels creates a new decoration only from the original private interior/pendant link pieces and one folded apex. The selected new groups are again private; when a local rule copies at most three of these groups once each, the copies do not multiply their original support size. They only require separate fresh apex ends and the same bounded connectors. The large common folds have one shared apex, not one for every interior decoration. Thus the preceding slack is conservative for these comparisons.

Global projection sparsity does not require a slack assumption on the size of the **union** of all actual labels. If a dyadic-free projection has <N vertices, every nonempty subgraph with min degree>=3 would contradict the finite minimum, so it is 2-degenerate. If it has exactly N vertices, remove one vertex; the remaining graph is 2-degenerate and the removed degree is at most N-1, so e<=3N. Every projected label set consists of actual sites of X, thus has size <=N; the O(|S|) per-price count still holds. All local opening lifts and support disjointness are as in the principal proof.

This budget variant does not rely on an asymptotic maximum to license a comparison larger than N. It audits the specified finite inputs; any future substitution with multiple copies of the *same* physical pole, or a large number of additional unshared connector sites, needs a fresh order check. The remaining unrestricted difficulty includes proving that the relevant cores and their attached pieces can be chosen with this slack and appropriate marks/labels, and obtaining a finite global contradiction rather than another growing-order statement.

## 5. Computational continuation

Cubic width-six 22,500 ->23,495 states, cursor 2,423 ->2,591, cut3..6 =5/65/1,139/22,286. Stage 423,147 pairs,1,486,650 pair cuts,1,134,211 count rejects,343,250 Hall rejects,83,371 CSP nodes,22,738 pair and 2 four-port prunes,24,648 accepted (995 new,23,653 dominated); no empty, time cap, not closure. Restored the entire checkpoint during the following continued wedge scan.

Wedge suppression screen continued cursor 5,523 ->5,968: 445 more cubic states, 15,720 candidate wedges,10,475 cycle rejection,4,771 distance rejection,474 exact; 406,817 path vertex masks,1,103,408 family tests. 77 additional safe maps, all raw and connected-safe, from 64 distinct old shapes. Literal independent verification 208,677 path masks,553,598 disjoint families,9,338 cycle tests, max order24, all valid with exactly one introduced defect. Cumulative 863 maps among 618 shapes; immediate smaller comparison still only when the host has no prior genuine defect. General width-six unchanged 53,221, all unrestricted questions remain.

Files: CenteredClosureControl.js; Pass184Results.json; CubicCarvingSix23495Delta.json; WedgeSuppression5968DeltaCertificates.json (use the existing independent WedgeSuppressionVerifier.js to replay); WedgeSuppression5968DeltaScan.js.
