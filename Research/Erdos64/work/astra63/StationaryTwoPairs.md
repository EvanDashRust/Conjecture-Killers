# Stationary projection with two bounded pairs

29 December 2026 UTC. Written extension of [StationaryTripodProjection.md](StationaryTripodProjection.md). It allows an arbitrary incidence multiplicity on one of the three pairs. There is no maximum-degree bound.

## Statement

In the stationary projection theorem, suppose each record has two pairs whose respective codegrees are at most h. These pairs can depend on the record. Keep the same finite list of price triples, whose three entries have gcd a power of two, and the same actual private supports off labels. The bound O(h times the number of labels) still holds. The unbounded pair may not be used twice consecutively in the construction below.

## 1. Ordering and the two alternatives

Run the contradiction and first peeling of StationaryTripodProjection.md. Original degrees d(v) exceed or equal Dh with D tending to infinity. Order each retained record by the three original ranks and fix one price triple and the two bounded pairs by a constant thinning. Make the class roles consistent by the random three-coloring as there. For the one unrestricted pair call the higher role H and the lower role J. The third role is I. In this section a label in a class is said to be higher only according to the fixed ranks d of the original peeled family, even if its retained degree changes. Ties are allowed.

For a record with endpoints x in H and y in J write m(x,y) for that pair's multiplicity at this step. Consider m(x,y)/d(y) at a uniform record. Passing to a subsequence, there are two alternatives.

1. This ratio tends to zero in probability. Do not thin further yet.
2. Some fixed positive fraction have ratio at least a fixed positive epsilon. At each J site at most 1/epsilon of its H neighbors can qualify. Keep for each such J site only its records at one qualifying H, maximizing the retained number. This keeps a positive fraction of the original records and now every J site determines an H site, denoted f(J).

In either case peel again so the surviving degree e(v) is at least eta d(v), where eta is sufficiently small but fixed, with a positive fraction remaining. Use the stationary measure e(v)/M on each role as in the original proof, with M the number of retained records.

## 2. Diffuse alternative

At a stationary transition from H to J or vice versa let q_v be the next-name distribution from the current vertex v. The probability assigned to the actually chosen next name is at most m(x,y)/(eta d(y)), using d(x)>=d(y). This tends to zero in probability since a positive fraction of records survived. Its expectation also tends to zero, as it is bounded by one as a probability. Hence

    E max_w q_v(w) <= sqrt(E sum_w q_v(w)^2) = o(1).

This proves the same negligible-collision property used in the stationary proof, for any bounded fixed role word. The expectation is under the unconditioned stationary walk. The repeat-record test still has the uniform denominator eta Dh.

At the endpoints impose, before classifying into degree scales, that each interior neighbor's transition to the endpoint role have maximum probability at most tau, for tau tending to zero sufficiently slowly. The extra lost mass is o(1) by the estimate just proved, and the original quantile condition leaves at least delta/tau distinct candidates. Use the original proof unchanged from there.

## 3. Deterministic alternative when I is highest

Here I dominates H, which dominates J. Write the three prices as a=IH, b=IJ and c=HJ. Use I as the endpoint role. The symmetric families I,H,I and I,J,I have prices 2a and 2b and good mass at least s^2 on every subset S of I of mass s. For the third price take I,H,J,I and its reversal, of price a+b+c.

At H let r_x be the conditional fraction of its records whose I label belongs to S. The records with I in S and r_x>=s/2 have mass at least s/2. At J compare the two independent records on the H,J,I portion, requiring both in this latter set. With probability at least s^2/8 they meet this requirement and the final I is at least the I rank on the middle HJ record. This follows by the conditional square bound and symmetry. Thus that final I dominates both inner labels. At H the first I can be chosen independently in S with conditional probability at least s/2, and necessarily dominates H and J. This gives good mass at least s^3/16 and survives symmetrization.

## 4. Deterministic alternative when H is highest

Write a=HI, b=IJ and c=HJ. H dominates both I and J, and J still determines H. Use H as the endpoint role.

* The basic word H,I,H has price 2a and good mass at least s^2 on any H subset S of mass s.
* The word H,I,J,I,H has price 2a+2b. In each flank H,I,J at the I site require the two independently chosen records to have H labels in S, and the first H rank at least the second H rank. This has mass at least s^2/2. At the common J the two successful flanks have the **same second H**, namely f(J). Thus both outer ranks dominate f(J), which in turn dominates both I sites and J. The good mass is at least s^4/4 by the conditional square bound at J.
* Use H,I,H',J,I,H and its reversal, with H' denoting a label of the H role. This word costs 3a+b+c. The transition H',J,I,H has exactly the same endpoint kernel as H',I,H. Indeed first choose a uniform record at H' to J, and then an independent uniform record at J. The latter record is uniform among all records of H', since each J has no H neighbor other than f(J). In particular both its I site and J are no higher than H'. The first and last flanks departing the midpoint H' thus have the same endpoint probabilities. On S restrict to both outer endpoints in S with rank at least H'. The stationary mass of such one-sided transitions from H' in S is at least s^2/2 by symmetry of the basic kernel and its s^2 bound. Conditional independence therefore gives mass at least s^4/4 on the required full walks. The initial basic flank acts as a guard, so both outer steps are bounded-pair transitions.

In either deterministic case the gcd of the three new prices divides 2 gcd(a,b,c). Use the composition rule of Section 2 of StationaryTripodProjection.md on these symmetric families to get a fixed power. Every word used has only bounded pairs at its two outer steps. No word has two consecutive unrestricted steps.

## 5. Collisions in the deterministic alternative

When the last step of a possible repetition uses a bounded pair the original estimate O(1/D) applies per previous site. At an unrestricted step H to J preceded by I to H, a previously visited candidate J requires hitting its one specific H=f(J) at the preceding step, which costs O(1/D). At an unrestricted step J to H preceded by I to J, use that the record at the I,J transition must itself contain the prospective H, again costing O(1/D) by the bounded I,H pair. In both arguments the candidate repeated name is already known before the two-step portion since the roles are different. These calculations are on the unconditioned stationary words. Bounded length gives o(1) exceptional mass. Reusing records and rerouting the two ends use the original bounds, as both end transitions have bounded pairs.

The stationary proof now gives the contradiction. The result does not permit two unrestricted pairs: the common-middle example at the end of StationaryTripodProjection.md has exactly that defect.
