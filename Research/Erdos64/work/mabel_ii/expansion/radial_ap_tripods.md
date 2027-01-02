# A nearby aligned tip is necessary for almost all short initial legs

2 January 2027 UTC. This is a version of [the extreme-tip count](radial_extreme_chords.md) on an arbitrary path in the surviving [narrow occurrence](radial_ap_rigid.md). It applies to disjoint open tripod trees. In particular the position order need not come from a geodesic, and any or both later tips may be on other specified paths.

## 1. Hypotheses and conclusion

Use the path projection with fixed protection saving \(\eta>0\) of [the arbitrary-path proof](radial_ap_path.md). Let P be a simple logical path lifted at true price \(m\le D/16\). Let a disjoint list of exterior paths off P have total order at most D and count at most \(D^{1-\eta'}\) for some fixed \(\eta'>0\). At different logical positions x of P take genuine tripods with other tips on P or these exterior paths. A tip on P is also a logical site. Their open parts are disjoint from one another and from all these paths. The initial leg from x costs \(d=1\) or 2 and the other two each cost at most \(D^{1-\nu}\), \(\nu>0\) fixed. Put
\[
              \sigma=\min(1/2,\nu,\eta,\eta'),\qquad
                            \tau=\sigma/10^9 .
\]
Require at most \(D^\tau\) occurrences as a later tip per site, allowing repetitions or use also as a start. Then except for
\[
                           O(m/g)+O_g(D^{1-\tau})              \tag{1}
\]
starts, **one of the other tips lies on P at distance exactly d along P from x**. The first coefficient is absolute. This is only a positional alternative. When a third tip lies elsewhere we do not assert that the nearby tip was the middle tip in the original reference order.

We use [the power-saving donor bound](radial_ap_chords.md#1-arm-and-tripod-packing) throughout with \(\epsilon=\sigma/10^5\), allowing a decrease of each of the initial exponent margins by a factor two for the trimming costs. Its cost is \(O(D^{1-2500\tau})\). In particular this bounds the starts with both other tips on the exterior paths. Fixed constant factors in total donor order or path-price slack do not change that proof.

## 2. A local signed calculation

Let a portion J of a **genuine terminal route** be given, away from either terminal incidence. Suppose all three tips of a tripod are in J. If x is in the middle, the sum of the two consecutive-pair changes less the extreme-pair change is \(2d\), impossible in the signed test. If x is extreme and neither other tip is at displacement d, use [the ten-difference count](radial_extreme_chords.md#1-finite-signed-test) in each direction. Thus a list of these tripods missing the aligned displacement has size \(O(1+|J|/g)\), unless the ten-difference test fails at J. Here only simple options with the original J ends are compared. Each option is the original portion or uses a bounded number of the given trees, by the individual ear, spliced tripod and crossing-reversal tests in that proof. The bound applies also if only the strict interiors of the initial legs are private, subject to the hypotheses of that argument. Consequently a failing witness needs at most an absolute constant number of original trees. It has price at most \(O(|J|+1)\) plus an absolute multiple of the maximum total tree cost. This assertion is for the *particular* list of comparisons in the cited proof, by contraposition. It needs no arbitrary other prices of a component.

## 3. One other tip on P and one outside

Denote these tips by p and q respectively. Retain just the starts for which p lacks the aligned displacement. Project P with marks immediately following these starts to one genuine terminal route Q by [the endpoint method](radial_ap_chords.md#2-one-protected-path-and-the-unused-pieces). This retains at least one fifth apart from a possible last start. The price is at most \(m+O(D^{1-\eta})\). Discard trees meeting the non-P part of the added support or a P contact of that support, costing \(O(D^{1-\eta+\tau})\) by the disjoint interiors and tip multiplicities. Drop also starts within two physical steps on P of any such contact or a pole. Thus any other original P tip displaced by d on the new Q would already have had that displacement along P. In these applications the projection is only of logical paths with genuine realizations, and the two-step precaution includes any traversed partial link at a retained position.

Cut the exterior donor paths at hits of the support. Add the missing P portions to the donor list. This gives \(O(D^{1-\eta'}+D^{1-\eta}+1)\) paths of total order \(O(D)\), all off Q, exactly as in the cited argument. A p not on Q now gives two donor tips, already covered by §1. We may work with p on Q.

Split Q into successive intervals of at most \(D^{1-40\tau}\) sites, taking full intervals except the final remainder. Use the donor bound separately for x in each interval when p is outside it. Add the other two Q portions as donors. The source path can be trimmed to its first and last logical starts, the donors avoiding this subpath, since the two tips being tested are both exterior to the whole interval. Summing over \(O(D^{40\tau})\) intervals still costs \(O(D^{1-2000\tau})\). Drop the end intervals. Thus it remains to treat x,p in one interval and q off Q.

Divide the external donors into disjoint pieces of at most \(\lfloor D^{100\tau}\rfloor\) sites each. There are \(O(D^{1-100\tau})\). In a tested interval partition the remaining starts by residue modulo five in Q coordinates and by a three-coloring so no p is another start in its class. Such a coloring exists because the directed conflicts of outdegree at most one have degeneracy at most two on forgetting directions. In each class group by the donor piece of q. In each group pair the starts arbitrarily, leaving at most one out. Keep one per pair for the following count. Join its q to the q of its partner by the donor portion, allowing a trivial join. Then follow the partner's q and initial legs to its own start \(x'\). This makes a true tripod with tips x,p,\(x'\) on the interval. The three tips are distinct. Neither p nor \(x'\) is at displacement d from x. Its open part avoids Q, and the initial legs still have their strict interiors private. The joins on a donor may intersect. Section 2 allows these intersections, so no simultaneous traversal of these joins has been required.

If the signed calculation passes, this bounds the paired list by \(O(1+|J|/g)\) in that class. Otherwise charge the interval once and keep the bounded number of options certifying the failure there. Remove all used donor pieces from the remaining tests. The loss per such charge outside this interval is \(O(D^{101\tau})\) original starts since only boundedly many pieces were used. All charged comparisons are thus independent on Q in that class. Their prices through
\[
                      O(D^{1-40\tau}+D^{1-\nu}+D^{100\tau})
\]
permit [the accumulation test](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route) at \(t=10\). Hence only \(n^{o(1)}\) such intervals occur. One may fix the coloring and residues across all intervals and perform the argument in each of the fifteen classes separately. The unpaired terms cost \(O(D^{1-60\tau})\) in total. Thus in this case the bound is \(O(m/g)+O_g(D^{1-20\tau})\), allowing the initial constant factor from projection. This reasoning also works for subpaths of price at most \(D/8\), with the same cap slack.

## 4. Both other tips on P

Again project one fifth of the unaligned starts onto a genuine Q and make the support and distance exclusions of §3. Both tips missing Q are handled by §1 with the omitted P portions as donors. When only one is missing, §3 applies to the path Q with those same donors. The loss of the original unaligned property would require a cut inside the preserved two-step range, already excluded. We may thus take all three on Q.

Split this Q into successive intervals of at most \(D^{1-5\tau}\) sites, again omitting its end intervals. At x in a given interval, use §§1 and 3 with that interval as source and the two outside portions of Q as donors whenever at least one other tip is outside. Trim the interval to the extreme logical sites therein for this use. Inside tips are logical so are preserved by this trimming. The error \(O_g(D^{1-20\tau})\) per interval is sufficient even after summing over \(O(D^{5\tau})\) intervals. The length terms sum to \(O(m/g)+O_g(D^{1-\tau})\), since the source portions are disjoint.

For the remaining records all tips are in the same interval. Directly use §2. Witnesses at different failing intervals are automatically compatible on Q since all the original open parts are disjoint. Their individual prices are through \(O(D^{1-5\tau}+D^{1-\nu})\), so only \(n^{o(1)}\) failures occur. This proves (1) after restoring the fixed projection losses. The two successive applications use the same \(\tau\), since the new donor-list orders are at most fixed multiples of \(D^{1-\sigma}\) and the two-step and end-contact omissions retain the same exponent margins. All actual menu changes made after a second projection occur on that **new** terminal path alone.
