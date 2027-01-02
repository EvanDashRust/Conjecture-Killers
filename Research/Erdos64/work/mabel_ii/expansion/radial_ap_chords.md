# A power saving on light crossings of one cut, even off a terminal route

2 January 2027 UTC. This combines [the large-bin calculation](radial_ap_donors.md) with [the arbitrary-path projection](radial_ap_path.md). It handles reverse-ordered as well as interlacing contacts. The proof uses the locations of all the portions retained on the **one** actual terminal route, not an assumption that one long uninterrupted portion of the old path survives.

## 1. Arm and tripod packing

Use [the terminal regime](radial_ap_rigid.md#1-ordinary-input-and-the-two-possible-outputs) and its margin \(\eta>0\) for protecting a bounded number of T sites. All paths here are true lifts in F, without a marker edge. Let P be a simple logical path with any fixed realization of price \(m\le D/16\). The same argument works at \(D/8\) if the true terminal cap has the slack in the cited test. Off P take disjoint donor paths of total order at most D and count at most \(D^{1-\eta'}\), where \(\eta'>0\) is fixed. Donors may be single sites.

At some different logical sites of P take a path to a donor of price at most \(g/2\), or a genuine tripod with initial leg to its center of price at most \(g/2\) and two different donor tips. All individual legs cost at most \(D^{1-\nu}\) at a fixed \(0<\nu<1\). There are no other rail or donor visits. The records are disjoint except for possible repeated donor landings, including on the physical lifts. Put
\[
                 0<\epsilon<\min(\eta,\eta',\nu,1)/1000,
                      \qquad r=\lfloor D^\epsilon\rfloor.
\]
When each donor site is used at most r times, the total number of records is
\[
                              O(D^{1-\epsilon/4}).               \tag{1}
\]
The bound is uniform over all choices. It has no \(m/g\) term. The label-frequency condition is needed in this argument to discard a used donor portion. It allows distinct landings throughout with no further check.

## 2. One protected path and the unused pieces

For each record mark the P edge immediately following its starting site, omitting a possible last site. Apply the [endpoint and marker construction](radial_ap_path.md#2-lifting-a-fixed-part-of-the-path). A genuine lifted terminal route Q retains at least a fifth of these marked edges. Its price is at most \(m+O(D^{1-\eta})\). The sites of its support off P, including its contacts to P, cost \(O(D^{1-\eta})\) except for the retained original P portions themselves. In particular we may discard all records meeting any non-P support edge at a site, at cost \(O((r+1)D^{1-\eta})\), and all those involving the original terminal ends at cost \(O(r+1)\). Every retained record with its marked edge on Q now starts on Q and has no other visit there. This argument also works when another retained terminal path of price at most \(D/8\) is given from the outset and all records avoid its other sites, without the one-fifth or support losses.

Cut the donors at all hits of the added support, including marker sites. Split the retained portions further into disjoint intervals of at most r sites. These are real paths off Q. Their number is
\[
                   O(D^{1-\eta'}+D^{1-\eta}+D/r+1)
                           = O(D^{1-\epsilon}).                \tag{2}
\]
All retained arms avoid them except at their prescribed tips. A former one-donor tripod can now have its tips on two different fragments. Both are covered by the large-bin calculation.

## 3. A sparse price test on each chunk

Divide Q, with its two terminal sites excluded, into disjoint intervals of \(\lfloor D^{1-\epsilon/3}\rfloor\) sites, allowing a final shorter interval. For each such interval divide it further into bins through r sites. The total number of bins is \(O(D^{1-\epsilon})\), and the number of intervals is \(O(D^{\epsilon/3})\).

Process the intervals successively, removing donor fragments used by earlier witnesses. A singleton interval or an interval with no more than \(10^4\) times the sum of its bin count and the remaining donor count needs no witness. In all other intervals the [large-bin test](radial_ap_donors.md#1-finite-statement) gives four or fewer options, besides the rail, with
\[
                  2(S-S)\cap[1,g]\ne\varnothing .
\]
These are all true replacements within that interval off the remainder of Q. Their costs are at most
\[
              O_g\left(D^{1-\epsilon/3}
                     +r^5\ln^{12}(2n)(D^{1-\nu}+r+1)\right)
                                =O_g(D^{1-\epsilon/3}).
\]
Even if an option meets the interval internally in many places it is one simple path with the given ends. Delete every donor fragment used by this witness from further tests, affecting at most \(O_g(r^7\ln^{12}(2n))\) original records by the witness bound, since each such fragment has at most r sites and multiplicity through r per site.

All recorded failures are independent on the true terminal path. Their anchor intervals are disjoint, their arms are private and all tested donor portions are disjoint. Their use does not change the terminal incidence at either end. Thus fewer than \(kF(2,D)=n^{o(1)}\) failures occur by [signed accumulation](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route). It suffices to consider the first that many if available, whose additional cost is \(o(D)\). The recorded intervals themselves account for at most \(D^{1-\epsilon/3+o(1)}\) starts. The unrecorded ones cost \(O(D^{1-2\epsilon/3})\) by (2) and the bin count. Including all support losses proves (1).

## 4. Consequence for one cut and for direct chords everywhere

Allow the destination multiplicity \(D^\epsilon\) with \(0<\epsilon<\min(\eta,1/2)/1000\). A cut of one lifted path of total price through \(D/8\) divides the logical positions into two consecutive lists. Take a light arm from a different position on one side to a position on the other, or a light-first-leg tripod to two different positions on that other side, with all open sites outside the path. Under the disjointness condition of §1 and the same leg budget, (1) holds, with the same additional margin \(\epsilon<\nu/1000\) when needed. Indeed take the logical subpath spanning the left list and the opposite subpath as the donor. The projection in §2 is now for that **subpath**, even if the two sides originally lay on a common terminal route. It is not permissible to treat the donor inside the original reference as a set of free outside sites without this step.

We give a further application which has no geodesic assumption. On a bare logical path P of length \(m\le D/16\), at different starts choose direct chords or two-edge contacts to another P site. The open sites miss P and are private. Allow a record to be chosen from both ends, and the above multiplicity at any destination. The total number is at most
\[
                   C\,m/g+O_g(D^{1-\epsilon/16})                 \tag{3}
\]
for an absolute C, for example \(10^6\). Direct chords are distinct from the original P edges. In particular if a linear fraction of a \(D^{1-o(1)}\)-rail has such assigned contacts, up to the fixed error in (3), the survivors have to use destinations of higher multiplicity. No constraint on the rail displacement at such a repeated destination is included in (3).

To prove this use §2 to get a terminal route Q retaining at least a fifth of the starting positions, with the same added-support losses. If the assigned other site is absent from Q it lies in a discarded portion of P. There are \(O(1+D^{1-\eta})\) such portions, since each transition to a missing portion needs an endpoint or an incidence with the additional support. They are donor fragments off Q, and §3 with Q already in place bounds these contacts by (1). Adjust \(\eta'\) to any slightly smaller positive constant than \(\eta\) to allow the coefficient in the fragment count. The surviving contacts have both sites on Q. The extra-support exclusions ensure they remain true chords or proper two-edge contacts, even if the two endpoint orders on Q have changed.

Split Q into consecutive intervals of at most \(\lfloor D^{1-\epsilon/10}\rfloor\) **physical** sites. There are \(O(D^{\epsilon/10})\) intervals since \(m\le D/16\). For contacts meeting different intervals use the preceding cut bound across each division, separately for the two directions. If the division lies inside a logical link, use the cut between its two logical ends. All the still tested tips are logical sites. The aggregate cost is \(O(D^{1-3\epsilon/20})\). No exact size of an individual lift at the cut is required.

Inside each interval use the [small-bin argument](shared_clock_chords.md#1-statement) on a single rail. The following checks allow the two-difference test in place of a residue class. In one bin an old span below \(g/20\) must agree with a contact of length one or two, or that single replacement supplies a violation. Agreement is ruled out by simplicity for one and by the absence of a square for two. At two bins and one fixed price, any two of the substitutions must have equal savings, or their small difference supplies a violation. If two contacts remain of that price, their tip advances have the same positive value in the two orders, after dropping literal repeats. In the crossing reversal the saved amount is twice this advance less twice the contact price. It must be zero. Thus there are at most two per price, since among three the largest advance is a sum of two positive ones. A repeated pair at price two would give a square. In the remaining dense case the [short support with three light stars](shared_clock_chords.md#5-a-small-signed-test-with-three-branching-sites) uses only the two-difference rule, by its four-path identity. The same proof allows repeated tips, retaining at most one record on each bin pair there. All comparisons in this single-rail use cost at most four times the interval order plus \(O_g(\ln^{12}(2n))\) and use only the interval and the chosen contacts on it.

Consequently there are at most \(10^4(N/g+1)\) distinct such contacts on an interval of N sites unless one gets a signed failure (1) of [the path charge](radial_ap_path.md#1-arbitrary-simple-path) there with two differences. As in §3 take one witness per failing interval. Those are independent on Q, which is itself a true terminal route. Omit the two end intervals. There can be only \(n^{o(1)}\) failures and they charge \(O_g(D^{1-\epsilon/16})\) sites. Summing the nonfailure counts uses \(|E(Q)|\le m+O(D^{1-\eta})\). Include the factor five from projection and the possible two orientations, proving (3). The argument applies to genuine unit physical edges and to the indicated two-step contacts. An edge of a quotient with a longer expansion is not a direct physical chord.
