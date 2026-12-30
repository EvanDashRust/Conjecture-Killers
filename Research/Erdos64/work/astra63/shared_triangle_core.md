# Shared triangle contacts after a direct matching

30 December 2026 UTC. An extension of [the subcubic-core comparison](subcubic_pentagon_core.md) to restrictions on the shared contacts of T, with no bound on the number of triangles having two or three P incidences.

## Mixed criterion

Use the full physical assembly and the [signed contact certificate](pentagon_supplies.md). Suppose square and octagon absence, so the direct graph F on P is simple. In the quotient on the pieces form a multigraph H by ignoring just the T–T seams. Digons are allowed, in particular a triangle attached at two diagonal sockets of one P. A **star** at a quotient site here still refers to distinct seams, even with a common neighbor.

Choose a matching M of **direct P–P seams**. Suppose each component of \(H-M\) is a tree or has just one circuit. Impose the following additional restriction only at components where this circuit consists of a T and two P's.

* If both P turns on that circuit are adjacent, require either both or neither of those P's to have the two circuit contacts on the same end of a dimer. As usual a dimer is used exactly when the P is incident to M. Its ends are the two pairs on the four-socket path after omitting that incidence.

Then there is a strictly smaller simple cubic comparison whose dyadic cycles all force physical dyadics. In particular the proposed assembly is impossible through \(N_3\). There is no hypothesis that the T–T graph is sparse, or that M covers all P's.

## Proof

Omit the matching. Orient each tree away from a root. For each unicyclic component orient the off-cycle trees away from the circuit. Orient remaining circuits cyclically, subject to the modifications below. At a P receiving one edge use a negative contact at its head. Both the path replacement and the dimer allow this for any prescribed socket. At a T this rule is simply an indegree bound of one. Thus a retained P–P seam has at least one negative end, and a T receives at most one positive P contact, as every edge with positive P contact must be oriented toward that T.

If a circuit has at least two T sites, make no modification. On a circuit of only P sites apply the [opening procedure](subcubic_pentagon_core.md#2-opening-the-cycles-that-use-a-single-end-of-a-dimer). That is, if the two used contacts lie at a single end of a dimer at z, omit a further direct edge not incident to z. Orient both arms of the resulting path toward z and give z the indicated negative pair. The new endpoints can lose one more contact and require no negative signs. This procedure also works with the off-cycle trees still oriented outward. On an unopened P circuit without any such dimer the logical price along that circuit is exactly twice its length. Thus a logical dyadic forces a dyadic circuit in F itself, and the two-scale direct P test supplies a physical dyadic.

For a circuit containing exactly one T, suppose first that some single-end dimer z occurs and that there is a direct cycle seam not incident to it. Use the same opening operation, preserving the conditions on the signs and T indegrees. A circuit of length at least five with such a z always has this direct seam, since it has at least three direct seams. For the remaining circuits let h be the number of sites including T and s the count of single-end dimers. Every other P contributes two logical vertices, since at an unpaired P the negative center is assigned to the incoming contact. Thus the logical length is
\[
                               2h-1-s.
\]
It is odd when \(s=0\). At \(h=2\) the two contacts at P must be diagonal by square exclusion, so s is zero. At \(h=4\), a single-end dimer that cannot use the opening procedure must be at the **middle** of the three-P path. Hence at most one such dimer occurs, and the possible logical lengths are six and seven. At \(h=3\), the only possible dyadic has \(s=1\). One P turn is therefore adjacent. The hypothesis gives a diagonal at the other. The genuine prices contain \(2+2+4=8\), including the T and counting one seam per turn. Thus that case also gives a physical dyadic.

Any circuit of the smaller graph visiting at least two T vertices already lifts by the signed contact proof. A circuit with one T cannot use a T–T seam. A circuit using at most one T and using any external seam projects to a nonempty closed trail of distinct edges of the residual H. Such a trail must traverse the unique circuit of its component exactly once, so all possibilities are covered. Internal replacement cycles alone are triangles. The strict decrease, degrees and simplicity are as in the signed proof.

## Some sufficient forms

* No matching is needed if H itself is a pseudoforest. The additional triangular restriction then holds automatically.
* Suppose the 2-core of H is subcubic, all T on that core have degree two in it, and the degree-three P's there are covered by a matching of direct edges. This is enough for the component condition. Indeed after removing this matching the remaining part of the core has maximum degree two, and the exterior is a forest with at most one core attachment per tree. For the triangular restriction it suffices that no two directly joined P's have adjacent contacts to a common T at both P's.
* If a component of H contains only P–T seams it may still contain many shared triangle sites, including degree-three sites in trees. The pseudoforest criterion requires no pair assignment on such triangles.

The component condition is sufficient. A denser component that survives every matching need not be an actual exception. The use of an actual P–P seam for each omission is essential, as deleting a single contact at T would harm the degree comparison.
