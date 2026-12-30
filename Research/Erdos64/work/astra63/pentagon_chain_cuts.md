# Deleting a direct seam between two adjacent turns

30 December 2026 UTC. A finite criterion permitting the direct core to have degree four or five and arbitrary branching. The proof pays for several deletions on one projected cycle, including a blocked long arc at a twice-visited pentagon. It uses the actual positions of the four remaining sockets.

## Statement

Take the assembly of [the signed comparison](pentagon_supplies.md). Suppose each T has at most one P contact. Let F denote the simple graph of direct P–P seams, assuming no square or octagon. Suppose some matching M of F covers all its sites of degree at least two. Write \(K=F-M\). A site of degree two in K has a **pair** of direct contacts. Call the pair adjacent when the two physical contacts are consecutive on the pentagon.

The assembly is excluded through \(N_3\) under the following condition on K.

* In each component of K other than a cycle, **every simple cycle contains at least five consecutive degree-two sites**.

More generally, in a component other than a cycle consider each maximal chain of consecutive degree-two sites, in their path order. Eligible chains are those having two adjacent pairs at sites whose indices differ by at least three. It suffices that every closed trail of distinct edges of K, except the cycle components, on which at most one visited degree-two site has a nonadjacent pair, passes through an eligible chain. No lower bound on the lengths of the cycle components is needed.

The statement does not assume that the matching exists or has this property in a general factor. Presence of direct seams between high sites is unrestricted. Both the amount of branching and the number of chains may be unbounded.

## 1. Preparing the deletions

First omit M and use the path and dimer replacements of [the certificate](pentagon_supplies.md#1-a-local-certificate). At an unmatched P put the center on its unique direct contact if present. Every site of K with degree at least two is a dimer.

In each eligible chain select two adjacent pairs as in the statement. Omit a single further direct seam **strictly between** the selected sites, so it touches neither. Such a seam is available because the indices differ by at least three. No two of these omissions have a common end. At both ends of a new omission use the three-vertex triangle replacement with the three remaining contacts. Each such triangle has only one direct seam left.

Treat components of K that are cycles independently. If some site z uses both direct contacts on one end of its dimer, omit one direct seam of this cycle not touching z. Again both ends of the omission become triangle replacements. Otherwise keep the cycle intact.

## 2. Paying for the changes even on repeated visits

Assign charge \(+1\) to each P contact going to T. We give the following charges to direct P contacts. Any unspecified direct contact has charge zero.

Each triangle replacement gets charge \(+1\) on its sole remaining direct contact. Starting along that seam, trace the chain away from the omission until the first chosen adjacent pair on its side. In the separate cycle treatment trace the path until z from each end. Each intervening dimer has two direct contacts. Give charge \(-1\) to the contact pointing back and \(+1\) to the other one. At the final dimer give \(-1\) toward the omission and zero at the opposite contact. At z in the cycle case assign \(-1\) to **both** direct contacts. The paths assigning these charges do not interfere, since they stay inside a single chosen chain, or meet only at z in the separate cycle. Each retained direct seam now has charge sum zero.

For each P, let w sum the charges on the contacts actually used by a simple logical cycle, counting all its visits. Count one outgoing seam per passage as before and let q be the combined logical price. The physical deviations \(p-2q\) have minimum at most zero, maximum at least \(-w\), and gaps at most three.

* At an unmatched path site the center is the only possible direct contact. A single visit using it costs two logical units and has a nonnegative maximum deviation. With two T contacts the maximum possible deficit is two. Two visits use at least three T contacts, with deficit at most two by the signed comparison.
* At a triangle replacement every used contact has charge one, and the deficit is at most two in the sole visit.
* A lone visit to a dimer always permits a nonnegative maximum deviation. Two separate visits together give zero deviation using the two disjoint edges. Their combined charge is nonnegative since the four sockets at a dimer with any negative contact include two T contacts. For a lone visit, negative total charge requires a passage directly across both direct contacts of a terminal dimer on a tracing path. These contacts are physically adjacent. For a terminal charge of \(-1\) that turn supplies \(+1\) or \(+3\) according as it crosses the logical dimer or stays at a single end. At z the total is \(-2\), and staying at one end supplies \(+3\).

Thus the signed proof applies to every cycle visiting at least two T vertices. Every T can be charged at most once, and the T gains fill the gaps, producing exactly twice the logical length. The two-visit calculation above uses only the disjoint short edges when the long arc is blocked. A cycle with exactly one T is impossible by the contact assumption.

## 3. Pure P cycles

Apart from an internal triangle any remaining simple dyadic circuit projects to a nonempty closed trail of distinct retained direct seams. Every site it visits has retained direct degree at least two, so it is a dimer. An intact cycle component is traversed at exactly two logical units per visit and cannot be dyadic by [the direct lift](pentagon_supplies.md#2-an-explicit-family-without-a-preassigned-certificate). A cut cycle component allows no closed trail.

For other components a visited degree-two site of K is traversed exactly once, between its direct contacts. If two such sites have diagonal pairs, their two independent unit changes give a full interval of width two. Adding all remaining deviation menus therefore fills an interval. At every dimer the direct physical minimum and maximum straddle twice its logical charge, including for two simultaneous visits. This yields a physical dyadic.

In the remaining case the projected trail has at most one such diagonal. By the condition in the statement it traverses a chain that was cut, impossible. To check the simpler sufficient hypothesis, a nonempty closed trail contains a simple cycle. Its five consecutive degree-two sites must be traversed on the trail with the same two contacts, even if other sites are revisited. At most one of the five is nonadjacent. The first and last of at least four adjacent pairs have indices differing by at least three, as required.

The comparison is simple, cubic and smaller by the same local degree and square checks as for the signed certificate. This completes the proof.
