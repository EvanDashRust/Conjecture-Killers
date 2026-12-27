# Finite reassembly and coverage notes

These are independent finite comparisons. They do not need a growing sequence of actual minima or a numerical upper estimate for a qualifying core.

## Recommended logic at one minimum

Start with order, edge count and, at N, the preference for a defect. Next minimize the descending robust-count vector of [batch retargeting](batch_retargeting.md#a-stronger-priority-allowing-exterior-refinements), then the degree-square sum. This retains the [ordinary serial movement](four_site_potential.md#where-the-square-sum-tie-break-still-applies) and gives the following comparisons.

* [Four-site count](four_site_potential.md) proves additivity after capping and explains why genuine physical paths, including the actual exterior marker, suffice. The argument applies at every coordinate of the vector.
* [Batch retargeting](batch_retargeting.md) treats any simultaneous collection of successful three-contact folds with private open sides in a single rigid skeleton. It permits fewer extra exterior logical sites than the total number of removed logical sites. It forces a simple circuit at the new contacts. In particular, a single qualifying record has incomparable menus at the two real labels, both inside and outside. The price hit and the complementary price at the opposite label are both exclusive.
* [Folded pairing](folded_pairing.md) redistributes the donors, endpoints and integer lead charges under additional exposure hypotheses. [Common targets and rectangles](folded_rectangles.md) uses the resulting permutation test. With q as the common center the rectangle argument needs only the original order and edge priorities.
* [The fresh-center comparison](fresh_fold_center.md) and [the high separator gap](high_separator_gap.md) need no extra topology priority. The first uses a spare site paid for by saving one lead. The latter gives \(m-N\ge M-k\) at any separator of k at most three sites, all of degrees at least five, in the edge-minimized unrestricted witness. It also specifies which two orientations of 2-poles occur at H.
* [Individual reattachment](fold_reattachment.md) through its lead and incidence tests uses only the order and edge priorities. Its degree-square section is a standalone argument when degree squares come first. With the robust-vector priority, check the vector before transferring any such same-order, same-size move. Incomparability and the single-target hits already follow directly under the physical skeleton conditions.
* [The two-deletion alternative](separator_potential.md) is an independent proof of the two private prices. It maximizes the component sum and need not be combined with the robust-count representative.

The [relaxed physical example](fold_reattachment_control.md) supplies all the individual angle and shift hits yet has no global dyadic. It contains extra bivalents. It does not satisfy the complete minimum-order hypotheses.

## Realizing a large batch

The [independent review and selection proof](finite_retarget_audit.md#from-a-real-folded-density-family-to-one-large-admissible-batch) makes these permissions simultaneous for linearly many of the [disjoint blocks](folded_density.md) when the skeleton is actually present in a chosen minimum with the stated physical returns. Reserving three records per pair class protects the degrees of the old labels. Distinct extra bivalents then permit one batch of assignments. The [topology control](check_vector_threshold.py) with [receipt](check_vector_threshold.txt) shows why the strict upper bound on extra exposed sites is essential.

## Replays

Run with Python 3 and assertions enabled from this directory.

| Script | Recorded checks |
|---|---|
| check_separator_potential.py | 120 systems, 18,852 two-site deletions, 390 injectively compensated losses and four actual dyadic-free relaxed moves |
| check_batch_retargeting.py | 148 robust-vector systems, 49 physical assignments with 1,615 circuits, 28 serial layouts |
| check_folded_pairing.py | 407 lead and placement choices, including 222 at equal order. This imports check_batch_retargeting.py |
| check_high_separator_gap.py | 135,303 arithmetic splits, all 512 three-by-three masks, 1,728 physical seam layouts including duplicate incidences |
| check_fold_reattachment.py | Degree-relaxed negative control, 324 exterior placements and 48 simultaneous incidence tests |

Each has a same-stem text receipt. These tests use explicit small systems or price intervals. They are not an enumeration of minimum counterexamples.
