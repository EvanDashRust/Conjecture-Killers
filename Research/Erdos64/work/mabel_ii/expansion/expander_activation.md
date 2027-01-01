# Preserving the all-internal residue in the fast switch phase

1 January 2027 UTC. This checks the interface between [the exterior theta tests](theta_prices.md), [the growth batches](expander_signed_scale.md), [the optional residue step](optional_batches.md), and the two physical contacts of [the rank-protected construction](expander_shield.md). A genuine switch via a new exterior label can have either sign relative to its internal option. Its magnitude need not be divisible by the stable H. In particular a progression offset obtained by a signed test cannot automatically be assumed to respect the earlier residue.

## 1. Which zero to use

Reserve a closing link in the initial graph as in [the prescribed return](expander_two_fifths.md#2-choosing-the-integer-and-the-first-contacts). First obtain the odd part of H by the **separate** no-optional-phase construction in §4. For a desired dyadic, run the logarithmic optional-visit phase first. The trials here use no labels from any earlier *hypothetical* completed path. Except at a structural stop the initial optional phase gives choices whose corrections at their actual anchor ends sum to the desired residue modulo H. Reserve all such supports and their unused alternatives, and fix these choices for the final residue calculation. During provisional divisibility tests for ordinary changes disable the initial visits as well.

At each new arithmetic activation the two choices are between fixed physical contacts. At least one choice uses no exterior vertex. Call this the internal choice and its relative increment zero. At an ordinary switch use the smaller choice as internal. At a fresh exterior test the other increment may be **negative**. Both orientations of the change give the same signed-count ability. In tests for translated cardinalities one can use magnitudes since reflecting an individual binary set is just a translation. When a desired pair of actual subset sums has been chosen, restore the translations to obtain their **actual** relative offsets from the internal choice. A whole unused batch can always be set to relative zero by making all its internal choices, even if neither of the two selected realizations has offset zero.

With the initial optional choices fixed, and these later switches all internal, the completed cycle has the desired residue modulo H. Indeed the only exterior visits are the original ones with their prescribed anchor endpoints. Every intervening section is an E path between the appropriate different E anchors. No claim about turning a later exterior switch on has yet been made.

## 2. A protected small grid

Let R bound every individual absolute change, \(1\le H\le R\) the stable ordinary gcd. Suppose a fresh batch of at most M actual activations can always be selected to give two realizations differing by an integer \(d\in[1,s]\), with s an integer and \(s\le R\). A conditional structural stop is allowed. For example use [one signed scale](expander_signed_scale.md#1-an-adaptive-batch) with \(M=O(k\log(2Rk))\). The two realized offsets from the all-internal setting in this batch are \(a_i,a_i+d\) for some integer \(a_i\) of either sign.

For an initial step count J, take \(s(J+s)\) batches. Keep \(J+s\) with the same difference h by pigeonholing, \(1\le h\le s\). The other batches are set entirely internal. Group the kept batches into lists of at most h members with summed \(a_i\) divisible by h, leaving fewer than h unused. Whenever h members remain, take a repeated prefix residue among the first h terms including the empty prefix. Set the unused batches to internal. Taking the lower of the two selected realizations in every grouped batch gives a baseline **divisible by h**. Toggling any of these batches raises the total by exactly h. This yields at least J steps of size h with no uncontrolled offset.

The identical-difference pigeonhole is for convenience when s is small. An alternative at larger s is to use [the long-progression lemma](../linear_switches.md#1-a-long-progression-with-bounded-step) within independent batches, and then pigeonhole the steps and group the offsets of their lower endpoints in exactly the same way.

## 3. Coarser scales with arbitrary offsets

Take an increasing sequence of positive scale bounds \(b_1,\ldots,b_{\ell+1}\), with \(b_{\ell+1}=R\). Suppose at stage i a fresh batch of at most M actual activations gives two variants at offsets \(a_j,a_j+d_j\) from that batch's own all-internal choice, with
\[
                         1\le c_i\le d_j\le b_i .
\]
Use \(J=\lceil 100 s b_1\rceil\) in §2. At the beginning of scale i assume a baseline multiple of h and at least \(100h b_i\) steps of size h. Select \(\lceil 200 h^2 b_{i+1}/c_i\rceil\) batches of this scale. Group them by zero sums of the **pairs**
\[
                       (a_j,d_j)\pmod h
\]
in the group of order \(h^2\) by the same prefix argument, leaving fewer than \(h^2\) unused. Set the unused ones to all-internal. Each group of used batches can take either all lower variants or all upper variants. The former choice adds a multiple of h to the baseline. The latter adds a further multiple of h of positive size at most \(h^2 b_i\), so the old progression and its translate overlap. The total width increase exceeds \(100h^2 b_{i+1}\). This proves the induction with actual offsets. A single zero-sum test on the \(d_j\) alone would not have paid for \(a_j\).

The total number of new actual steps through these scales is
\[
      O\!\left(M s^2\left(1+b_1+
                              \sum_{i=1}^{\ell} b_{i+1}/c_i\right)\right).
\]
This permits polylogarithmic s and M at a vanishing power cost. Both the initial grid and every subsequent grouped extension use a single actual installation list, with no repeated activation at a consumed exterior vertex.

At the end choose at most h additional **ordinary** switches, all with no external visit, whose subset sums modulo h cover the subgroup of multiples of H. The standard growth argument uses that the current ordinary list always has gcd H, so if the subgroup is not reached some available change increases the number of residues. Take the lower choices as internal. Representatives have price at most hR. Every multiple of H in
\[
                         [A+hR,\ A+100h^2 R]
\]
is therefore attainable above the all-internal choice, where A is the final common progression baseline relative to that choice and \(A=0\bmod h\). Indeed subtract a representative in the required residue modulo h, then use the grid. The first such multiple as new baseline leaves at least \(4R\) of correction on the H grid. Negative A is harmless since only the realized physical route prices enter the final computation. When \(H\) itself has to be compared with R, use the proven bound \(H\le16t+2\) with an absolute or logarithmic margin in R.

## 4. Before learning that H has an odd factor

The geometric construction of switches from [station coordinates](theta_prices.md) does not assume an odd factor in H. It uses an actual label either in E for the stabilized price expression, or outside E at a then-fresh name. In the latter case there is still one internal variant. The preceding argument with **no** initial optional visits thus gives all corrections needed for the preliminary path interval: the cycle with the actual closing link and all later external visits disabled has residue zero by the E anchor rule. This licenses the first conclusion about oddness of H without circular use of the logarithmic optional visits. The structural stop in this preliminary phase likewise must have a proof independent of oddness. In particular the no-gap argument cannot invoke the earlier large-gcd matching before that point.

## 5. Contacts, earlier labels and the order tests

In a current activation using \(v\notin E\), the ear through v belongs to the two designated open links except for v. For the auxiliary three-exit flow the ordinary graph is P with all its unit edges. Take the source list to be all actual cycle sites in P. The selected tails use only E, so v is not a possible exit contact and no exit can traverse it. The loss test in [the theta proof §3](theta_prices.md#3-licensing-every-offer) includes the one-anchor case. With x and y the two internal station nodes on distinct links and just one other old anchor a, the two links meet at a. After deleting a their two remaining portions to the other poles are vertex-disjoint, including at x and y. One further site loss cannot block both. With two old anchors, after both are lost at least one of the full three or four pole names still survives and reaches a station. Trim the disjoint exits at their last cycle visits. Only one selected pair is used in each realization, and either alternative keeps the same two contacts.

Count a consumed label as soon as the new support is reserved, even if both eventual variants omit that specific occurrence or an entire arithmetic batch is set to internal. The old labels outside E stay unavailable in every later actual installation. For an old label inside E used merely by a prior **formal** price representation, [the sumset stability](stable_palette.md) is what avoids any demand for actual access. Geometric supports of the unused variants on an installed switch are reserved too. With N as the one-defect order, arbitrary sets Z of old exterior labels cannot be folded simultaneously into the ambient graph without a separate test. One may restore the actual incidences to Z in a union of selected private regions and use the [individual distance estimate after deletion](signed_power.md) there. Then Z counts as deleted labels once, measuring original low sites before the deletion. Any arithmetic stop using these older labels must use the **total actual activation count**, which may exceed H in this part of the construction.

At the initial optional stage there are no prior arithmetic labels yet, so its bound \(|Y|\le H\) at the two-image stopping certificate is valid. Running those stages after the long arithmetic stage would require a different certificate. Every ordinary divisibility check still disables all exterior visits, using the same two initial anchors of E. The permanent B and the rank reset of [the buffer proof](expander_shield.md) keep the common exterior simple in all these tests.

## 6. Dense windows with translated offsets

In the [dense-window variant](dense_batch.md) a constant number of final batches suffices. Obtain at least \(H_0^3+1\) independent whole progressions of width \(100R\) and respective steps \(h\le H_0\), for a fixed \(H_0\) such as \(\lceil8/c\rceil\) of that proof. Record each lower endpoint as its actual offset from the all-internal choice, including the translations by any negative exterior changes. Some fixed h and one residue modulo h occur together at least h times. Keep exactly h such progressions, setting every other whole batch to internal. Their summed baseline is now divisible by h, and the available width is at least \(100hR\). The final ordinary residue purchase in §3 uses at most h more steps and the same proof yields the desired \(4R\) corrections. This pays only a constant depending on c. One must group **actual offsets**, not the translated integers in a window that has been normalized to start at zero.
