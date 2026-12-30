# Pass 588 addendum — Marker-port receivers cannot be count-poor either

30 December 2026 UTC. The proof of [Pass 588](Pass-588.md) was stated for interior skeleton receivers. Its own incident-slot lemma removes the marker-port restriction **at every proper ordinary rigid occurrence with a real exterior**, without making the invalid claim that a fan in the exterior remains in the common block after deleting a port.

Indeed the extraction inequality (3) of Pass 588 applies equally when \(y\) is one of the two actual marker ports, by [Mabel's two-deletion scope](https://github.com/EvanDashRust/Conjecture-Killers/blob/a62eac7c35109fc506eb0f9bc4b114df3e752dc3/Research/Erdos64/work/astra63/two_deletion_count.md#1-precise-scope): the entire actual exterior network is a single expanded skeleton edge. After deleting \(y\), the rail between surviving skeleton sites cannot enter any open network incident to \(y\), including this exterior network. The proof in Pass 588 §3 that **at most one selected spoke uses each incident network** applies before any localization, including to the exterior. Specifically, if its other anchor \(v\) is off the rail, the spoke must use \(v\) internally and privacy applies. If \(v\) is on the rail, the spoke must terminate at \(v\); for a component-bank spoke within that network, the component has just one possible assigned rail representative \(v\), and distinct representatives prohibit a second. Direct and replacement banks have distinct feet. This applies to a whole exterior which is not an ordinary slot, regardless of its physical degree or size.

The port has exactly two real physical edges in its ordinary raw body, by the bivalent-port definition. Thus it has at most two different real incident skeleton slots there, plus only one exterior network in the expanded skeleton description. It follows that \(f_P\le3\) for every one of the three banks, and therefore
\[
 p_P\le C_0(k_P+d+4)\le4C_0(k_P+d+1).
\]
After reducing \(\epsilon<1/(4C_0)\), condition (1) in Pass 588 is impossible at a marker port. This is an absolute linear cardinality bound, not a range or circumference bound.

Consequently the main count-poor chain theorem applies to **every receiver** at proper ordinary rigid occurrences with a real exterior: the port cases are not additional exceptional branches, since they are excluded locally before ever using nested transfer. There are still potential nonport exceptional occurrences on the one nested chain, the whole root without an actual marker realization is not covered by this argument, and no universal finite ceiling has followed.

Independent supplementary controls allow all four receivers of each synthetic expanded rigid body, including its ports, count the exterior as the single incident network, and test the at-most-one spoke claim at every incident network. The construction is not a counterexample search and is not assumed dyadic-free.

[Control source](CheckPortFans588.js), [receipt](Pass588PortControls.json).
