# A deficit among assignments that can keep the whole rail order

2 January 2027 UTC. This transfers the [destination bound](radial_ap_joints.md) and [the supplemental insertion argument](radial_ap_exchange.md) to a single image count. Arms at the same ordinary destination inside one testing interval can conflict. Visits to a different path in the original family require a separate check in **both** the power-budget test and the projection of equal entries.

## 1. Statement

Use the [maximum-family assignment](radial_ap_start.md) and [the price transfer](radial_ap_owner.md), preparing the additional unbroken comparison in [the destination count](radial_ap_joints.md#3-removing-the-multiplicity-truncation) before the cleanup. There are q original maximizing paths, including any omitted links or cut sites. Call these the original carriers. We treat a family of m surviving bare-rail sites, \(m=(1-o(1))q(\ell+1)=qD^{1+o(1)}\). Let I be the first unbroken pieces, and J' the second. The deleted sites B have size through \(qD^{1-\epsilon}\) for some fixed \(\epsilon>0\). We use the [rise lemma](ap_rise.md) and [off-rail concentration](expander_ap_names.md) as in the insertion argument.

At each counted start x take one of the following true power offers of price through \(D^{1-\xi}\) to a label in B, for the fixed margin available at the retained tests.

1. The direct or one-joint offer of [the first assignment](radial_ap_start.md#1-result).
2. The power of an ordinary owner at x, if the offer avoids its other pole b.
3. An ordinary owner power allowed to visit b if b lies off the original carrier of x. This includes b on another carrier.
4. An ordinary owner power allowed to visit b if b lies on the same original carrier **outside I**, subject to the exception in §3.

Only one offer per station is needed, even when both poles select the same owner. The choices have disjoint open supports between different one-joint or ordinary tests, except at the specified ordinary destinations and actual B names. In case 1 we use the individual choices from the start classification, not arbitrary other incidences at an already selected owner.

The number counted under these permissions is at most
\[
                      \boxed{(2/3+O(1/\sqrt g)+o(1))m.}          \tag{1}
\]
The fixed coefficient is absolute. Thus in the terminal occurrence there are at least
\[
                         (1/3-O(1/\sqrt g)-o(1))m
\]
positions requiring another treatment. They can be restricted to the aligned list, ordinary destinations inside I with a compulsory visit to b in every tested power, and the specific on-carrier exception below. In particular approaches to **new** joints and to **different original carriers** are fully available for this comparison at their individual prices.

## 2. Interference

Discard the losses in [the joint count](radial_ap_joints.md) and [the same-carrier insertion](radial_ap_exchange.md#4-the-same-carrying-path-can-contain-a-destination), costing \(O(m/\sqrt g)+o(m)\). Thereafter any b outside the I of the sending job is used by at most four such jobs overall, and by at most two from the same J'. Here use the J' count where needed. The count concerns **jobs**. A power that avoids b need not use any permission at b.

Within each J' an offered path misses the line except at its named label and its start. Arms at different starts there can fail to be private through the same ordinary owner used in opposite directions, or by both visiting the same external b. These conflicts form a matching. For clarity, a shared owner with two starts on this J' has both powers avoiding their opposite pole by the assigned permissions. Neither can also visit an external b. When the same owner has its two ends on different testing lines, it does not introduce a second internal conflict. Neither an off-rail component nor a different owner can reach an open site of a selected part. Repeated arrivals at the final B contacts are allowed throughout.

Across different lines the only additional interference comes from those visits to other ordinary poles, including rail sites, and the same two-end ownership. The total number of other arms that meet any one arm off B is bounded by an absolute constant. Indeed a used rail endpoint is the start of at most one other power, and at most four offers use it as an external b. An offer with a pole internal to W has the same degree bound in the conflict count. Open interiors of all other tests miss it. For name estimates we can therefore separate the choices into a constant number of private lists by greedy coloring.

## 3. Actual labels and the on-carrier exception

Take [the whole-interval test](expander_ap_segments.md#1-statement) with J' as the source rails and allowance \(H=\lfloor D^{1-\xi/2}\rfloor\), using ten differences. If this test is chosen after the jobs, discard all arms whose open part meets its additional blocked list, charging the list size times the bounded multiplicity from §2. This is \(o(m)\). Keep all resulting unbroken intervals as the integer lines. There are \(qD^{o(1)}\) of them. Include any lost rail sites among the possible label names at cost \(qD^{o(1)}\), and omit starts there.

For an arm whose true label y is on its own line, if it uses any marked link, select one such arm per label in that line in each private list. They are disjoint even at their endpoints since starts avoid B. They are proper at the line, even if they visit an exterior old pole on another part of the original carrier. The ordered tip span and monotone test in [the marked-return count](puncture_rigid.md#4-every-short-marked-return) bounds the number of these names by \(O(k^3)\) per line. The actual routes, with marked links at their minima, have the required power saving in the price, and the line has length through \(J/(20h)\) as in the [maximum family](ap_mass_returns.md#3-select-the-packing-and-its-geometric-price-together). Retain all these names.

For bare arms to their own lines in cases 1–3, apply [the on-interval rise test](ap_rise.md#3-on-the-terminal-family). Here is the required budget for any sublist with disjoint spans in one private list. When no other carrier is visited, substitute in the original q paths. When an arm may visit a different carrier, independently color the original paths red and blue. Keep red sources with any visited different carrier blue. This keeps at least one fourth of the total price in expectation. Every kept open arm misses all the red carriers, and only a terminal y on its very own line is used at the end. Substitution on those red paths alone gives disjoint paths totaling at most \(2q(\ell+1)\) sites. Thus the W of the rise test is at most \(8q(\ell+1)\), a constant multiple of m. To be precise about its privacy hypothesis, apply the ordering and recursive menu argument **locally in one line**. A visiting b in case 3 can be on a different tested line. The argument constructs no joint route on different lines. The only common bound used in summing over their separate forests is the price sum on disjoint spans, including when bounding the sum of the recursively obtained maxima. The coloring above supplies that bound for every such list. Alternatively, keep a coloring retaining at least a quarter by number and apply the rise lemma on the red paths alone with all visited carriers blue, at the ordinary budget \(2q(\ell+1)\). The power-one exception is covered by simplicity, and spans below \(g/8\) cost \(O(g|B|)=o(m)\). Hence all these bare on-line arms together cost only \(O(m/g)+o(m)\).

For case 4 take a bare arm ending in its own line. Its second pole b is outside the **source J'**, though on its original carrier. Thus its entire price remains licensed, with the same off-line losses already omitted. Apply [the shortening bound](radial_ap_laminar.md#1-data-and-result) to each private list on that line. In applying it here use just this line and its own containing source J' as the old rail. Visits to other earlier bare paths are allowed since these are outside the source J' and avoid the extra blocks. Cost-one coincidences are again impossible by simplicity. We can pay all the cases where arm price is at most its span with \(O(m/g)+o(m)\) losses. Consequently the **exception** set aside in §1 needs all the following conditions at once:

* The power visits a b on the same original carrier, outside I.
* It ends at a site of B on its own final unbroken line and uses only bare links.
* Its length is strictly larger than the separation of its start and y; we may require the separation to exceed \(g/8\).

We have not charged the cost of simultaneous insertions through those b sites against the original carriers.

For all remaining offers to labels off their own lines use the [off-line name argument](expander_ap_names.md#1-setting-and-result), separately in each private list. Color the lines independently red or blue and keep red sources, requiring any line containing the actual label or an internal b blue. The probability is at least one eighth. There is no further crossing of an active red line internally, and the chosen final labels miss all red lines. Thus except for \(3000m/g+o(m)\) terms on the tested sublist the receiving names are in a list of size \(qD^{o(1)}\). As in [the rise calculation](ap_rise.md), choose a coloring retaining at least an eighth and remove all the offers to this new name set, including the unselected ones. Repeat while the residual size exceeds \(10^5m/g\). Each step removes a fixed fraction at large orders, so \(O(1+\ln g)\) choices suffice. The active red total order has the required \(qD^{1+o(1)}\) whenever such a trial is needed. The final price in lost starts remains \(O(m/g)+o(m)\), without summing identical charges over the repetitions. Combining all retained names gives a list Z of size \(qD^{o(1)}\).

## 4. Two entries per retained position

Use the ordinary two images at each retained price, with offset the smallest dyadic \(U_1\) above \(2D^{1-\xi}\). Delete the stations within \(3U_1\) sites of a line end or any Z label on such a line, at cost \(o(m)\). At any matched conflict between two sites on one line remove one entry of a possible coincidence. The two entries of one site have sum \(2i+U_1\) at coordinate i, so a conflicting pair costs at most one entry. At least 1.5 entries per retained site remain on average.

Pair coincident remaining entries on each line and in each bucket, leaving at most one per bucket. As in [the two-image calculation](ap_half_exits.md#4-the-two-images) each pair determines a true passage of power price between two true Z sites, or a forbidden dyadic cycle if they agree. In particular the internal visits to other poles are off that line and neither arm of a pair hits the other off Z. The number of positions in the intervening span is \(O(U_1)\).

At one power choose disjoint closed spans on the lines greedily. Each retained span accounts for \(O(U_1)\) pairs since its own line has bounded multiplicity at each position. The resulting passages could still meet on **different** lines. Their possible arm-arm conflicts have bounded degree apart from repetitions at final labels, by §2 and the bounded use of each arm in a pairing. An internal visit at b to a different line can hit at most one other chosen span, since the latter are disjoint on that line. There are at most two such visits per pair. Orient those possible conflicts away from the visiting passage. Thus in every sublist the total number of conflicts is at most a constant times its order. Keep a fixed fraction with none by greedy coloring at bounded average degree. Each such family is disjoint off Z. No span contains a Z site by the initial margins. The fixed-power projection therefore bounds the number retained by \(2|Z|\). Summing over powers costs
\[
                           O(U_1|Z|\ln(2n))=o(m)
\]
coincidences in total. The number of buckets on all lines is \(m+o(m)\). This proves (1) after restoring the stated losses. In the absence of all within-line matching conflicts the same argument gives \(1/2\) in place of \(2/3\).

The exceptional category in §3 is kept separately. If an equally eligible power avoids that opposite pole, use it first; it then belongs to case 2. A long inward contact of one of the paid types has not been assumed to make its entire ordinary owner longer than its span.

[The separate external-pole test](expander_ap_external.md#3-return-to-the-true-label-on-the-source-line) pays the exception in §3 under the same hypotheses. Thus in (1) the external pole b is unrestricted outside I. Also [the direct alignment charge](radial_ap_aligned_loss.md) removes the aligned list at the same accuracy. [Finite checks](radial_ap_joints_check.py) and [receipt](radial_ap_joints_check.txt) exercise the padded destination sample, pullback of disjoint price intervals, image conflicts and the short initial-leg identities including the [extra contact at a failed pole](radial_ap_missing.md). The graph inputs and the full comparisons use the written proofs.
