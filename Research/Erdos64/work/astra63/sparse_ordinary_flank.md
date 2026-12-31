# A sparse parity below a macroscopic cutoff forces a long path with an independent cheap unit change

31 December 2026 UTC. Here we pass from a count of **one parity** to a bound on **all ordinary prices** on part of an actual traversal. Use [the sealed rigid witness](sparse_rigid_sealing.md) and [the one-sided ear theorem](interior_green_access.md). Two features matter. The path segment retained after inserting the switch must still have linear order. And its subsequent choices must miss the entire fixed exterior, including the two options of the switch.

## 1. Setting and result

Let X be an ordinary raw strictly below the one-defect comparison N. For \(H\to\infty\), suppose that its true terminal price set A satisfies
\[
          cH\le\max A\le CH,\qquad
          |[1,H]\cap A\cap(\sigma+2\mathbb Z)|=o(H)                \tag{1}
\]
for fixed \(0<c\le C\) and one prescribed parity. There is a rigid occurrence Y in X with an actual terminal path P in its marker-free skeleton and a minimizing realization of cost \(m=\Theta(H)\), \(m\le H/128\). All but \(o(H)\) of those steps are bare logical edges. Every terminal choice there lifts with a fixed exterior of cost at most \(H/8\).

* This **particular opening** has marker-free logical circumference \(\Theta(H)\).
* On P there is a subpath I of \(\Theta(H)\) bare steps up to \(o(H)\) losses, with a genuine path from the X terminals going along I. The rest consists of two exterior parts with the original endpoints of I as their contacts. They have two realizations with combined costs \(d,d+1\le H/4\). Fix both options and delete the union of their vertices except the contacts. In the remaining physical graph the number of simple paths' **distinct lengths** between the contacts up to \(H/2\) is \(o(H)\), counting both parities.
* On this same I take any private family of returns whose open supports miss the two exterior options. For fixed D the number of different designated starts of proper I-ears having an actual price at most D **different from their span on I** is \(o(H)\), even with repeated targets. In particular only \(o(H)\) sites of I can have chords within I.

The assertions persist in the sense of the proof if a fixed run of any prescribed length is required instead of just two consecutive exterior costs. The subpath is long in the original H scale for each fixed request.

## 2. Any division into many short independent pieces incurs linear damage

Use Y and P from [sealing §1](sparse_rigid_sealing.md#1-setup-and-conclusion). Their existence, true minimum properties and exterior are given there before any growth comparison for this particular opening. Every path in Y between its own terminals costs at most CH.

Here is a more general test on the chosen P. Take disjoint sections of this realization of P with positive lengths \(s_i\), possibly sharing consecutive ends. Require that connected physical graphs covering the sections are private off their respective ends and allow all their simple end-to-end paths independently in place of these sections. Write \(z_i\) for their numbers of low sites, including any damage at their ends. If
\[
                 \max_i s_i=o(H),\qquad \sum_i s_i=\Omega(H),
\]
then
\[
                              \sum_i (1+z_i)=\Omega(H).             \tag{2}
\]
Indeed let \(p_i\ge s_i\) be the largest end-to-end price there. They sum to at most CH. Suppose the charge in (2) were \(o(H)\). Discard the pieces with \(s_i\le C_0(1+z_i)\), with \(C_0\) a sufficiently large constant. Each retained piece has at least \(c_0p_i\) distinct prices beyond its first by [ordinary counting](linear_terminal_unbounded.md) and a unit change by [the physical core test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short). These are actual subgraphs below N. No price alteration of the prescribed ends is used.

Remove also all pieces with \(p_i>H/16\). This loses only \(O_C(1)\) pieces, hence \(o(H)\) original length. Reserve one retained piece for its unit change, and take others up to first reaching summed maximum \(\lambda H\) for a sufficiently small fixed \(\lambda\le1/16\). Enough are available by the kept original lengths. Add their distinct ordinary prices, keeping all other sections as originally realized except the reserved choice. This gives at least \(c_0\lambda H\) different sums. Each can be translated to the prescribed parity with multiplicity at most two by the reserve. All prices fit under H even with the fixed exterior, since the added prices use at most \(3H/16\). This contradicts (1).

Write b for the marker-free logical circumference in this opening. Its upper bound \(2CH\) follows by lifting each circuit and taking disjoint approaches from the two Y terminals to distinct sites of the lift, using the longer arc. Suppose \(b=o(H)\). Partition the logical P at a length \(l\) with \(1+b\ll l\ll H\), using \(\ll\) here for little-oh, dropping an incomplete end section. Each chord and each off-P component with its incident edges has contact span at most b, by closing through it on P. Keep those whose contacts lie entirely within a section, resolving a tie at a shared endpoint just once. Use the whole expansions with true slots. These sections are independent. All missing stars in each piece are confined to the two end strips of at most \(b+1\) logical sites each or the original marker ends. Each original physical section costs at most \(l+o(H)\) since the total contribution of nonbare steps is \(o(H)\). The sections contain \(\Omega(H)\) original P steps. Their damage is \(O((H/l)(1+b))=o(H)\), violating (2).

Consequently the largest opened circumference M in the derivation rooted at Y is \(\Theta(H)\). The upper bound again uses actual lifts and two approaches. Since the through maximum of Y is \(O(H)\), its interval excess is \(O(M)\) so its own root is [qualified](clipped_routes.md#1-scope). This avoids assuming qualification from a circumference that might initially have occurred only far below Y.

## 3. Inserting the exterior choice

For a desired fixed run of r consecutive costs with \(r\ge2\), choose J sufficiently large that every slot of maximum above J supplies such a run, by [fixed runs](cheap_consecutive_prices.md#2-input-at-any-location). Color just these slots green. Every such slot has true maximum \(O(H)\) here because it can be visited on a terminal route. Its run can be taken at its own minimum plus \(o(H)\) in cost, by [cheap consecutive prices](cheap_consecutive_prices.md#1-statements) when the maximum diverges and trivially otherwise.

In the logical P there are \(o(H)\) nonbare edges and \(\Theta(H)\) steps. Take B as the ends of all its nonbare slots and two end strips as in [interior green access §2](interior_green_access.md#2-ear-theorem). Use a green proper ear as provided there. It has minimum cost \(o(H)\). On one of its green slots use the run and elsewhere on the ear use fixed minima. Every option thus costs \(o(H)\). In the first alternative many ears are available, in the second use one P return or two arms to the same exterior label. Only one such choice of support is needed.

Replace the ear's P interval, retaining both outer flanks at their original prices. Take I to be the longer flank in logical steps. It contains \(\Omega(H)\) original bare edges and at most \(o(H)\) further physical steps. Even including the translation from Y to X and the shorter flank, each exterior price costs at most
\[
                          H/8+H/128+o(H)<H/4.
\]
The incident edges of Y and the contacts of I are used in the actual simple path. The retained flank misses the union of all exterior options off its contacts. A possibly trivial exterior part at an original terminal is harmless. Any contact-to-contact path after the deletion in §1 can be used in either direction required with **each** exterior option. Thus every distinct length below or equal to \(H/2\) gives a true price of parity \(\sigma\) in X, choosing one of two successive exterior costs, with preimage size at most two. Equation (1) proves the ordinary count.

For the last assertion thin the indicated family to one record per designated site. Separate the left and right designations. If a linear number remains for fixed D in one orientation, keep up to \(\lfloor H/(4D)\rfloor\) of them, still a linear number. Choose one of the indicated prices for each. Every path in their union with I costs at most \(H/128+H/4<H/2\). Apply [short changes §1](short_path_changes.md#1-bounded-changes-at-distinct-positions) with at most D different prices. This contradicts the ordinary count. For chords each edge has two possible designations, so a linear number of chord ends would give such a family after orienting.

## 4. What the exterior deletion costs

Let G be the remaining connected component containing I, \(n=|G|\), z its number of low sites and k its ordinary prefix count through \(H/2\). The [volume comparison](short_prefix_volume.md) gives
\[
                            n^2(1+z+k)\gtrsim H^3.
\]
Here \(k=o(H)\), so either the volume per unit length is unbounded or a linear number of sites has lost degree. At bounded volume per unit length, at least \(\Omega(H)\) distinct remaining sites must have had edges into the deleted exterior, since X had only two low terminals. This calculation does not by itself control their multiplicity at any exterior vertex. A long but mostly bare passage can also miss the fixed-D tests. Finally (1) was a macroscopic comparison. Applying it when the individual raw maximum divided by its tested prefix is unbounded needs a different argument.
