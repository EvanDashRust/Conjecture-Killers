# Long disjoint paths forced outside a short terminal support

2 January 2027 UTC. We can test full stars for a growing modulus without assuming that the chosen support inherited them. The normalization is over a **family of genuine disjoint transits** in G. It ensures that the old zero stations still have an affordable total charge on the particular through route chosen by damaged service. We only use the true path cap on the parts where no long path can be charged.

## 1. Result

Use [the terminal setting](radial_terminal_fan.md#1-result-and-scales), with its stabilized P, old central block B and list Z. Require \(z=o(h/L^3)\), where z is the actual low count of the simple 2-connected dyadic-free G at order \(n\le2N\). Here we use the numerical one-defect comparison strictly below N, [damaged service](../../astra63/damaged_gcd_service.md#setting), and the [power signature and batch proof](optional_batches.md). For the statement at \(s\to\infty\) alone we do **not** need (1) of the terminal setting or its wave inputs. Use
\[
                 D=\lfloor h^{1-\xi}\rfloor,\qquad
                   r=\lceil h^{1/2-\xi/2}\rceil .
\]

If \(s\to\infty\), G has \(\Omega(h/L^3)\) **vertex-disjoint simple paths in \(G-Z\)** of length at least \(D/10\), each starting at a different actual anchor in U. In fact at one cleaned trial there is a matching of that order in its 3-connected skeleton, with one such path starting at one pole of each matching edge. Each path may be kept off all the other anchors of the trial. Its only B visits are within the corresponding string of old opening parts and their poles. Consequently
\[
                      n\gtrsim h^{2-\xi}/L^3 .                \tag{1}
\]
On the additional input of [the all-scale path bound](radial_uniform_all.md#1-statement-and-order-convention) at fixed \(\delta>0\), this strengthens to
\[
              \boxed{\displaystyle n\gtrsim
                      (h/L^3)\,D^{1/(1-\delta)} .}              \tag{2}
\]
Taking \(\xi<\delta\) in particular puts the exponent of h strictly above two, under the corresponding support and p conditions. Indeed use just \(\Theta(h/L^3)\) of the paths, all in the 2-connected G. Their summed order there is at most a constant times \(n^{1-\delta}(h/L^3)^\delta\).

In particular at \(z\le1\) and polynomial h, [the bounded-modulus wave](width_wave.md#3-a-bounded-private-change-cannot-be-reached) excludes bounded s at the same assumptions on the support, using the additional inputs there. The long-path conclusion then holds without making an assumption on s. It applies to the whole physical host. No upper bound on the number of disjoint paths **with a free end** in G has been deduced from the bound on disjoint terminal-to-terminal paths in K.

### Enlarging only the exterior price budget

At the original scales one can take \(D=\lfloor rL^2/100\rfloor\) throughout, obtaining the same path count. For the stated D put \(T=100D\). Use [the power regime for the ranks and target lengths](expander_terminal_trials.md#4-scales) also when p is \(O(h)\). Rerun [the stabilization](expander_terminal_congruence.md) allowing price through T on the initial passage, on its exterior subgroup offers and on the additional optional power visits below. Keep every ordinary cycle bound unchanged. Here are the checks for this version.

* At a current witness suppress up to \(T+1\) touched hanging groups in addition to two openings. This loses \(O(TL^3)=o(h)\) terminals. The [one-joint argument](expander_terminal_closing.md#1-working-witnesses-and-free-joins) still preserves the demand bound after the openings are suppressed. The conditional loss of remaining terminals after one additional site is still \(O(L^3)\). In the initial construction the extra excluded joints, besides the passage itself, cost \(O(T)\). No price or size of the discarded hanging groups enters.
* The integer H, obtained before the exterior selection, is still bounded by \(O(h^{\xi/100} L^3)\), using only the short ordinary cycles. The same inclusion of witnesses and monotonicity of the exterior subgroup hold with this common T. Both optional stages combined take \(O(H+L)\) visits, with total price and total off-tree reservation at most a constant times
\[
                (H+L)(T+rL^2)=o(M_0),
       \qquad M_0=\lceil h^{1-7\xi/8}\rceil .
\]
Indeed \(1-\xi+\xi/100<1-7\xi/8\). The sampling bounds in [the closing argument](expander_terminal_closing.md#3-short-exits-at-subsequent-switches) allow avoidance of these actual sites since \(M_1=o(K_7)\). A selected pair of arms with its common label uses just one of the visits. The trial and history budgets count precisely the same held trees and explicit operations as before.
* For the ordinary integer calculation the step cap remains \(D_0=\lceil rL^{12}\rceil\), so \(D_0^2=o(M_0)\). No price-T visit is inserted during its \(O(D_0)\) arithmetic switches, or during subsequent extensions. Previously installed longer visits can all be disabled in the ordinary divisibility check. Therefore [the ordinary finish](expander_terminal_congruence.md#5-ordinary-prices-and-exact-finish) applies with these costs. The T budget is linear in the exterior-step count in this argument.

We now use the resulting fixed P,Z,s and its avoidance rule through T. Its smaller \(rL^2\) tests remain valid. All uses of the bounded-modulus wave in §1 need only those smaller tests.

## 2. A shortest disjoint family

In all that follows choose one representative \(C_e\) for every old link e, initially inside B. We may replace these all at once by shortest total length subject to the following conditions.

* Each \(C_e\) is a simple G path through at most \(r+1\) edges between the same poles, missing Z. Its internal B vertices are in the open link e and its B edges are in e.
* Interiors of different representatives are disjoint, and miss all the old anchors.

This finite choice exists by cleaning. Every price \(\ell_e=|E(C_e)|\) obeys the old congruence modulo s by a single suppressed-opening test. Hence \(\ell_e\) is a positive multiple of \(g=s/\gcd(2,s)\). Define zero positions at the multiples of g, including both ends. A path in P between old anchors obeys the stronger congruence modulo H. The new representatives are only used at s here.

We record the precise locality supplied by [the two-flank test](width_residue.md#3-a-common-exit-with-two-genuine-starts). Begin at a nonzero site of \(C_e\) and travel through price \(4D+4r+10\), avoiding Z and, after that site, all of \(C_e\). Such an approach cannot meet B outside the open e. At the first hit outside the opening take the reached anchor, or use a through passage **in B** of the other opening to the common allowed far pole. Since \(C_e\) internally misses that other opening, and the new approach was stopped at first hit, the appended flank causes no repetition. Both starting flanks of \(C_e\) work and give \(2i=0\bmod s\) by subtraction at the nonzero position i. The budget fits T.

Such an approach cannot even meet another **representative** \(C_f\), apart from the already excluded common pole. Otherwise stop at its first hit on \(C_f\), appending its portion up to a common allowed far pole of f in exactly the same two-flank argument. If this hit is an old anchor use the anchor case. The actual B visits of both new flanks are within the two indicated openings, and the chosen representatives are disjoint away from shared poles. This extra test is necessary because the hit may be outside P.

For each e consider the components of
\[
                            G-(V(C_e)\cup Z)
\]
adjacent to at least one nonzero position of \(C_e\). For the moment keep only sites reachable from such a position at cost at most D within that component after the first edge. The reached sites for different e are disjoint and avoid every representative except for their own excluded starts. Indeed if they intersect, trim the two approaches at a meeting to get a path of length at most \(2D\) between the two representatives, otherwise missing them. The same two-flank contradiction applies, choosing the common far pole at the second representative. Only the actual reached sites and the chosen representatives need to be assigned to an old link. A reached site in a first-round part of P need not have that part's old joint in the same link.

## 3. When a whole short part is available

Call e long if one of the components in §2 admits a simple path of D edges from a nonzero start with every later site in that component. Retain one such prefix for these e. Otherwise every one of those components is included in the reached sites, since each of its vertices has some simple access from a nonzero start. Keep the graph \(F_e\) on \(C_e\) and these **whole** components, with their internal edges and all incidences to \(C_e\). Add the chords of \(C_e\) with at least one nonzero end. At every retained site except zero positions record all its edges to Z for later folding. No other edges are used. The interiors of these graphs, and those of the long prefixes, are private off the old poles by §2. A nonzero position and every retained component site have their full G stars when the recorded Z edges are included.

There are no new internal B visits outside e, by §2. Every B edge in this construction belongs to e, since it meets an internal B site of e if it is in B at all. In particular no extra edge between two old poles is included. We have
\[
                         d_{F_e}(u_e,v_e)=\ell_e .              \tag{3}
\]
For a shorter path would itself be an admissible representative missing all the other representatives off its two poles. It has length through \(r+1\), contradicting the minimum total length in §2. In this argument we do not insist on the new path agreeing with the old route **in B**. The successful suppression test requires only the specified restriction on B visits.

One detail will matter at a current trial. In P the part outside B may be very large. When preparing actual reservations, charge occupied ordinary sites in the private interiors of \(F_e\) to e directly, including the interior of the chosen representative itself. Their ownership is unique even in the parts outside B. Occupied old poles will be paid separately. This uses the bound on the number of actual tree sites from [the terminal trials](expander_terminal_trials.md#3-a-fresh-cycle-and-a-short-tree-of-prescribed-capacity), rather than a bound on all vertices inside a discarded part.

## 4. A link of the current skeleton

Use the [same optional stage and trial geometry](radial_terminal_fan.md#4-later-trials-and-actual-availability-of-the-arms) before the standard stabilization finish, with \(O(\ln(2s))\) visits. Begin with a real P closing link at its two held contacts. In each fresh cleaned trial W take **one actual W transit for every current skeleton edge j**. Its original transit is a string of old transits and old poles inside B. No old link in such a string can belong to another string. Any two current transits using that old link would share the two old poles although different current links share at most one site. Each internal old pole of a chosen string likewise belongs to just one current link.

If the selected string contains an old long e, charge j as long. Otherwise form \(F_j\) by concatenating the graphs \(F_e\) over its string, sharing exactly the intervening old poles. The current poles of j and these intervening poles are the only old anchors in it. All these graphs are in \(G-Z\); the recorded edges to Z are still held separately. Between different j the graphs meet at most at a common current pole. Put
\[
                l_j=\sum_{e\text{ in the string}}\ell_e .
\]
By (3) its least through price is \(l_j\). We require the following bounds and tests.

1. If \(F_j\) has a simple path of D edges from either of its two poles, charge j as long.
2. Otherwise every simple path in \(F_j\) has length at most \(2D\). Join a pole to its first hit on that path and take the longer portion. Thus every offered price to Z will be at most \(2D+1\) on adding just one recorded incidence. Every proper transit of an individual \(F_e\) has price congruent to \(\ell_e\bmod s\), by §2's B restriction and this length bound. Hence all through prices of \(F_j\) are congruent at s to \(l_j\) by the series rule. They agree with the prescribed sum of potentials at the current poles by telescoping.
3. An old long e gives a path rooted at a current pole as required, by approaching its nonzero start along the string from the nearer end through the other old representatives and then \(C_e\). For earlier long edges in this same string use their representatives only. These portions have pairwise private interiors and miss the D-edge prefix after its start. For type 1, if the path meets the other current pole, split there. Use the longer of the prefix ending there with the last edge dropped and the suffix starting there. This still gives at least \(D/10\) edges off every other current anchor. For a matching of long j, these paths are mutually vertex-disjoint by §2 and the ownership of internal old poles. In particular a prefix for a long e has no other B sites beyond the old opening. There is no assertion that its last vertex can be joined to a further terminal cheaply.

A potential issue with type 3 is that new representative prices can differ from the original W lengths. The proof needs no budget on a long path for the charge. In type 2 the bound comes from the actual one-pole test, not the original W length.

Exclude all current links affected by previously reserved sites, by deleting \(o(h/L^3)\) current anchors. Indeed a previously used site off Z in the present constructions blocks at most one string if it is not a current pole, so delete the two poles of that string. A current pole can be deleted directly. The total number of actual sites of all trees and commitments in these trials is \(o(h/L^3)\), including all unused options and earlier off-P sites. The prior Z contacts in this first phase are precisely the already visited labels Y. Hence each remaining type 2 test through a fresh Z label avoids the previous commitments.

## 5. True arms and the exceptional links

Assume there is no matching of long edges of size \(\Omega(h/L^3)\) at any trial used below, working on a contrary sequence. Remove the ends of a maximal matching of long edges. Remove the ends of links containing a G-low site in their open parts, at cost at most \(2z\), using also the stringent low-site condition in §1. The graphs \(F_j\) that remain are private except at current poles. Drop the ends of any j with \(|F_j|+1\ge N\), at bounded cost by \(n\le2N\) and disjoint open interiors. These estimates work also for a maximizing selection among the trials. More explicitly if each matching number is below \(c h/L^3\) for sufficiently small c, these losses total at most \(2ch/L^3+o(h/L^3)\).

On each remaining test feed the recorded Z edges into one folded vertex y. A duplicate or a new dyadic opens to a power path between different actual Z names, with its internal sites in \(F_j\). Use a maximal matching of such failed links, so the paths chosen one per link have disjoint open parts, even if they use both of the current poles. For each power the projection to Z has no repeated pair and no dyadic cycle by doubling and simple physical lifting. All these projected graphs have order strictly below N since \(|Z|=o(h)\). Thus each has at most \(2|Z|\) edges, using also power two in this count. All powers are at most \(2D+2\) by §4, so the total matching cost is \(O(|Z|L)=o(h/L^3)\). Discard the ends of this matching. No exterior edge between labels is in a fold.

Take the through core on \(F_j\) between its two current poles, without Z. It consists of the sites and edges occurring on simple through routes. It includes every representative and all their zero positions. It is 2-connected on adding a marker between the poles. Each component off this core attaches to it at just one joint, by the block containing that marker. All its open sites have their entire G stars in this local graph with Z incidences restored, since the only possible missing sites are the original zero positions in the core. A component with no incidence to the folded vertex is impossible by strict comparison at its joint, pruning a possible leaf. Thus each internal bivalent in the core except at the zero positions has a direct edge to y or a genuine private full decoration to y. Indeed it has an extra incidence by its original degree, and any extra incidence off the core goes into one such component. A direct edge in \(F_j\) between core sites cannot be omitted from the core unless it is the artificial marker, since any such real edge would lie on a circuit with the marker. Choose only one decoration at each such bivalent. They are private by the single-joint property. The successful local fold has strict comparison order.

The number of exceptional internal bivalents is at most the number of zeros, at most \(2l_j/g\). Every through path in this core has length at least \(l_j\ge g\). Thus [damaged power service](../../astra63/damaged_gcd_service.md#setting) supplies an actual through choice of length \(a_j\ge l_j\) and power offers at at least \(0.9 a_j\) internal stations. In detail the number missed is at most
\[
                            110a_j/s+O(1+l_j/g)=o(a_j).
\]
Here (3) is essential. An error measured against the original W price would not automatically have been small on the actual chosen service route. Each offer uses one terminal incidence to y. Restore that true Z label. Offers miss the rest of the through choice and are private except for a matching of possible conflicts within the link. All powers, allowing one and two, cost at most \(2D+1\). If no Z incidence exists then no such offers are possible and that link itself gives a contradiction.

## 6. Repeated power signatures in the current trial

At every step use the links still available in §5. A fresh signature is a true label \(v\in Z-Y\), a power w and a corrected station position \(b=\phi(x)+i\bmod s\) from the first current pole x of its selected through passage. Count as repeated if it occurs on different current links, even when those links are incident. A pair at the same signature gives corrected residues
\[
                              2w,\quad 2w\pm2b\pmod s .
\]
Indeed both signs from a station are available individually, by the congruence at the through choice, and at least one opposite and one equal orientation are usable by [the giant four-choice test](expander_physical_bags.md#3-two-edge-choices-with-physical-giants). For incident links choose different starts. For each selected orientation the two arms and flanks together form just one simple path. The graphs of different links have no open overlaps, and a shared current pole not chosen is not traversed by an arm or a flank. The complete price is at most \(8D+2<T\) by §4.

For eligibility relative to W, an internal site of its central block in an old opening used for j lies in j. Otherwise a current passage in another link through that same old opening would also use both its old poles. An old anchor visited internally is on the chosen W string, and is not a current anchor. Thus all current central-block visits are in the two specified openings. The [touched first groups](expander_terminal_closing.md#1-working-witnesses-and-free-joins) can be suppressed. All ordinary joins miss the chosen path away from its ends and all suffixes can avoid it in their probability tests. Thus these offers work even though an old representative need not be in P and even though an old interior passage uses edges not present in U. The chords added inside a local graph cannot be edges of a third current opening, by their actual B incidence. Only one selected pair and one orientation are installed at any step.

Fix a dyadic M in the licensed range. Use [the stopping and batch calculation](optional_batches.md#1-the-offer-lemma) modulo s, with repeated signatures just defined. If at least \(s/100\) different b repeat in each fresh trial then the difference set has size at least \(s/200\), and each opposite corrected price \(2w\) generates a subgroup containing M. Every selected visit has an independent disabled alternative in P. Each step and renewal costs \(O(T)\), so the logarithmic total fits by §1, with the same use of two held contacts as in [the previous optional phase](radial_terminal_fan.md#5-a-logarithmic-number-of-labels). When the desired residue is reached use [the stabilized subgroup and ordinary finish](expander_terminal_congruence.md#4-actual-exterior-choices-and-cost-of-reservations), retaining the initial query, just as there. This gives a forbidden cycle. Thus some trial stops with fewer than \(s/100\) such b and \(|Y|=O(\ln(2s))\).

On a remaining link through length \(a_j\), each b occurs at most \(\lceil a_j/s\rceil\le3a_j/s\) times. Thus at most \(0.03a_j\) of its stations can be at a repeated b. Outside those positions all fresh signatures are confined to single links. Links with at least \(0.05a_j\) such other fresh offers require at least \(s/60\) signatures apiece, so they number \(O(|Z|L)\). Delete their poles too. The remaining links each have at least \(0.8a_j\) power offers to Y.

## 7. Counting on a genuine long lift

The current skeleton has bag size at least \(c_0 h/L^3\) for fixed positive \(c_0\). For example use the [terminal centroid test](width_wave.md#2-the-precise-geometric-inputs) in W with the terminal pruning inequality instead of a cardinality bound on lost ordinary sites. More directly, under fewer than \(c_0 h/L^3\) anchor deletions the projected giant contains surviving anchors and a majority of terminal weights, by [terminal retention](expander_terminal_trials.md#1-input-and-working-domains). In a tree decomposition of the skeleton allocate each hanging weight at its anchor and each opening weight to a bag containing its two poles. A smaller centroid bag is impossible since all surviving attachments of that giant belong to a single branch. Discarded pieces with both poles removed do not enter the giant.

For sufficiently small c in §5 all deletions still leave bag size at least \(c_0 h/(2L^3)\). Restoring deleted anchors in every bag would increase bag size by at most the number deleted. A depth-first path of the surviving skeleton therefore has \(\Omega(h/L^3)\) edges. Lift that single path with the selected service routes. This is a genuine simple path of length a, avoiding Z, with
\[
                                a\gtrsim g h/L^3 .
\]
At least \(0.8a\) different stations have their indicated power offers to Y on this one path, still private off Y except for a matching. If an offer uses another current pole besides its own two the privacy could fail, but §4 excluded every such visit.

Use [the two-image calculation](expander_finite.md#7-paying-for-all-original-low-sites) with the first dyadic \(V>2(2D+1)\). For clarity the entries at a station i with its offer w are \(i+w,i-w+V\). Remove at most one entry per conflicting pair to eliminate coincidences of their entries. This leaves at least \(1.2a\) entries in at most \(a+V+1\) buckets. Pair equal entries within each bucket. Each gives a power opening between its two actual labels by using the rail section and the two indicated arms, and a repeated label is itself impossible. At each power \(P'\le V\) greedy disjoint-interval and conflict selection costs \(O(P')\) entries per retained pair. The retained pairs project to a simple dyadic-free graph on Y, so they number at most \(2|Y|\). Summing the powers gives
\[
                         0.2a\ll V(1+|Y|)\ll D L,
\]
impossible. Thus a trial used in the argument has the required large matching of long links and (1)–(2) follow.

The matching cost here is a count of long **paths**, not a charge for all the vertices in large groups or many encounters with a single Z name. In particular (2) falls short of an order contradiction for an arbitrary polynomial relation of h with n.

The volume exponent in (2) alone is already available at polynomial h from [the general terminal estimate](radial_path_rate.md#1-a-lower-requirement-on-paths-and-the-upper-rate) with its different inputs, and at bounded damage from [the physical balls](physical_terminal_growth.md#1-statement). The added conclusion here specifies a simultaneous matching of rooted paths retaining the old-link confinement in \(G-Z\). In particular at a fixed small coefficient one may insist on paths of exactly \(\lfloor D/10\rfloor\) edges, each with at least half its vertices outside U. Indeed at most \(O(|U|/D)=O(h^{1/2})\) of the truncated paths can violate this by disjointness. Thus \(\Omega(h/L^3)\) distinct first **outside** vertices of U are required, with the paths to them starting at actual separate anchors.

[Finite controls](radial_terminal_paths_check.py) and [receipt](radial_terminal_paths_check.txt) check shortest disjoint transits and rooted paths with replacements off the old block, the sign test with one orientation missing and the distinct exponents for ordinary and exterior requests. The geometric fixtures test the indicated placement operations without assuming global dyadic exclusion.
