# A bounded change from a fixed root, or a small bivalent obstruction

Let B be a finite simple 2-connected square-free graph. Prescribe any site u, with no degree requirement beyond 2-connectivity. Call another site x available if there are two simple u,x paths with positive length difference at most **six**. No upper bound on the two lengths themselves is imposed.

**Lemma.** If any site other than u is unavailable, then B contains at least one of the following configurations:

1. three consecutive distinct available bivalents, all off u,
2. two length-three paths with a common end, with four distinct available bivalent interior sites off u. Their other ends can agree.

In particular these witnesses are small even if the paths giving availability are very long. The proof uses the peripheral-cycle method of [the fixed-pair result](fixed_two_spare_step.md). It needs no one-defect or degree comparison.

## A cycle with an approach

Let C be a cycle of n physical edges, with a path from u meeting it only at a. This includes the trivial path at u. At position i along C from a the two arcs give difference \(|n-2i|\). When n is odd and at least seven, the positions
\[
                     (n-5)/2,\ (n-3)/2,\ (n-1)/2
\]
are consecutive available sites. When n is even and at least eight, use \(n/2-3,n/2-2,n/2-1\). In a six-cycle all four positions other than a and its antipode are available. For n equal to three or five every other position is available. This proves the lemma when B is itself a cycle, since the four-cycle was excluded.

## Suppression and parallel strands

Take an unavailable t different from u and suppose B is not a cycle. Suppress every bivalent except u and t into its maximal strand, recording the physical lengths. There are no loops, by 2-connectivity. The resulting multigraph remains connected after a vertex deletion by projection. If only two sites remain they are u,t with parallel strands and the two required links below are trivial. Two disjoint links from u,t to the ends of any two parallel strands exist, possibly trivial, and can stop at their first visits. Their interiors avoid the strands since neither root is suppressed. Thus two such lengths cannot have positive difference at most six, or the two passages with these links would make t available.

Orient the cycle made of the two strands from the end approached from u, taking the longer strand first. If the strands differ by more than six, the three consecutive positions of the cycle observation lie strictly inside the longer one, giving case 1. In the equal case the common length is at least three by simplicity and square exclusion. At length three we have case 2. At larger length we again have case 1.

## A simple innermost skeleton

Otherwise take the simple suppression and add the edge ut as virtual, designating it virtual if already present. An actual strand thereby ignored is not needed. As in [the reduction to a peripheral cycle](fixed_two_spare_step.md#reduction-to-a-peripheral-cycle), repeatedly keep a component behind a separating pair missing both current roots, the edges from it to its two contacts and a new virtual edge between the contacts, omitting any old edge directly between them. Surviving roots were together by their virtual edge. At each step the completed graph is 2-connected by the one-deletion test. The retained nonpoles keep degree at least three, so the simple graph has at least four vertices. Two disjoint links from the previous roots to the new ones exist by Menger, with the usual first-hit trimming. They cannot use the previous virtual edge. Composing gives a simple 3-connected R with virtual edge ab and disjoint physical approaches from u to a and t to b, missing R and its strand interiors before arrival. Every nonvirtual R edge represents an actual strand with all interior sites bivalent in B.

Use an induced cycle of R through a avoiding b whose complement is connected. For completeness, \(R-b\) is 2-connected, so there is a cycle through a there. Decompose it into peripheral cycles avoiding b by [the cycle decomposition](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided). An edge at a of the original cycle occurs in one of them.

Expand this peripheral cycle to a physical cycle C without using ab. Every original position other than a has an incident edge going off the cycle, by inducedness and minimum degree. Such a position can be approached from b through the connected complement, avoiding ab. Thus if it is available by the two arcs **from a**, these same two arcs between the approaches from u and t make t available. This is impossible. For n of three, five or six, at least one other original position would work, since there are at least three original sites and at most one antipode. Otherwise each of the three consecutive positions in the cycle observation must be internal to a strand. They are the required available bivalents. This completes the proof.

The difference bound concerns individual physical paths from u. It is not a change between arbitrarily prescribed ends without the two alternatives. [Checks](check_failure_tree.py) include a direct comparison with simple paths in small blocks.
