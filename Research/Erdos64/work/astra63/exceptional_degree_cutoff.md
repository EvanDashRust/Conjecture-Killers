# A first-failure cutoff allowing arbitrarily large degrees on finitely many sites

**Written finite reduction at fixed data.** Use the [least-order failure](bounded_gap_singleton.md) of the two-lead singleton condition (W) among admissible ordinary bodies below the one-defect minimum N. Fix integers \(R\ge1,\ \Delta\ge3,\ h\ge0\). Assume the following on one genuine derivation.

1. Every raw through menu in it, including the first failure, has consecutive differences at most R times the earlier price.
2. Some atom of **largest logical order** b admits deletion of at most h sites leaving maximum degree at most \(\Delta\) in the logical graph with the marker omitted.

There is a terminating algorithm producing a physical order bound for this first failure. The exceptional sites can be anywhere, and there is **no connectivity restriction after their deletion**. Neither their original degrees nor the degrees in any other atom are bounded. The condition on the largest order here differs from [the previous maximum-circumference result](gap_region_search.md#first-failure-and-dependency-order). In the special case of one exception there is a separate stronger circumference version below.

This is a computability result under the cited mathematical and computational inputs. We have not executed the enormous full rounds. The existence of some finite h for a given finite graph does not bound h uniformly on the comparison class.

## Dependency order

* Run [the one-apex search](apex_region_search.md) at \(\Delta,R\) using [the extraction with bivalents](apex_region_cutoff.md). The algorithm requires no input b, price cap for the actual graph or numerical detour margin.
* Obtain the effective constants A,k of [finite folds](finite_apex_folds.md). Each application to a fold uses the proper comparison on **all** smaller bodies. A private-child-only minimum would not automatically suffice.
* Apply that theorem to the indicated atom at order b. The original damage consists of at most the two incoming ends outside H. Slots inherit R and the weak intervals by proper-body minimality and addition of menus. Let P be the common true-price bound from [effective logarithmic pricing](effective_log_price.md). Then
  \[
          b\le A(3+h+2h\lceil\log_2(2kP)\rceil).               \tag{1}
  \]
  The number of labels in (1) is the deletion budget, which can safely overcount the actual set. The price bound uses the genuine hierarchy and does not convert a proposed singleton violation at one cutoff into a pass at a different cutoff.

## Closing the scalar inequality

Write \(r=\lceil\log_2(1+1000R)\rceil,\ v=1+\lceil\log_2(2k)\rceil\).
In [the logarithmic estimate](effective_log_price.md#result) use
\[
            u=72A(h+1)r,\qquad
            E=2A(3+h+2h(v+\Lambda)).
\]
Here \(\Lambda\) is computed with this u and R. The term \(18Ahr\, b/u\) after substitution into (1) is at most \(b/4\). Absorbing it leaves
\[
               b\le E(1+\log_2 b),\qquad b\le 16E^2=:B ,
\]
where \(1+\log_2 b\le4\sqrt b\) for \(b\ge1\). In particular this step uses a **fixed choice of u**, independent of the unknown first failure.

One may now take both the logical order bound and the circumference bound to be B in [the explicit physical calculation](bounded_gap_cutoff.md#input-and-output). In full, with
\[
       j=\lfloor(B-3)/2\rfloor,\quad
       W_0=(1000RB)^{2B+1},\quad H_0=128(B^2W_0)^2,
\]
the physical order is at most \(B(1+2Bj)^{H_0}\). The count includes all genuine joins, with identifications only decreasing order. No expansion is counted by its contracted density.

A finite decision for this disjunct enumerates orders up to that bound. Test all one-defect witnesses through each tested order, and otherwise the ordinary bodies with their actual spectra and derivations. Exclude smaller failures **regardless of whether they meet either restriction**. The result may identify a singleton failure rather than a counterexample. A genuine one-defect graph would give the latter by [the exact equivalence](terminal_comparison.md#exact-reduction). There is no claim here of an exhaustive computation.

## One exception at maximum circumference

If one atom attaining the largest logical circumference has at most one exceptional site v of unrestricted logical degree, remove v for the test. If none is needed, choose any vertex. Use the neighbors with real slots to v as terminals, with their original weak prices as arms. Mark the surviving incoming ends as **damage** whether or not they are terminals. The restored logical skeleton minus v is 2-connected. Thus every undamaged set leaving at least three other sites in the residual graph has at least two outside neighbors. Away from terminals it has at least three by the original 3-connectivity. All endpoint tests at the common apex are real cycles. Apply [the one-apex round](apex_region_search.md#forward-use) at the same fixed degree and gap data. The residual order is at most \(3L\). Hence \(M\le1+3L\) at the maximum **circumference**, even if another atom has much greater order. Here use the general order bound from circumference in the physical calculation.

## What remains

A bounded-gap escape requires unboundedly many exceptional vertices at maximum order as well as the previous scale and degree exclusions. The [sparse-label estimate](sparse_apex_loss.md) additionally gives a noneffective lower rate of order \(b/\log(2+b)\) at fixed residual degree. Neither argument forces a prescribed large gap in a finite minimum. The [common-apex proof](apex_region_loss.md) does not supply arbitrary label identifications free of new cycles. The one-defect branch with no bivalent still has its own finite comparison in the bounded-degree search. The unrestricted conjecture and the required actual low-order coverage remain open.

## Review and reproducible checks

The [apex audit](apex_cutoff_review.md) verifies the weaker terminal tests and removes the need to specify the boundary constant numerically. The [fold audit](finite_fold_review.md) checks what happens at every removed joint. The [pricing audit](effective_price_review.md) also gives a direct rate for an arbitrary target reciprocal q. These are written checks of the stated steps under earlier inputs. They do not provide a new formal proof.

With Python 3.10 or later and assertions enabled run the following from this directory.

~~~sh
python -B check_apex_cutoff.py
python -B check_effective_log.py
~~~

The [apex control](check_apex_cutoff.py) imports the [shared-variable binary test](check_gap_regions.py). It checks the upper bound on the sum of the two arm lows by direct interval enumeration, solves mixed upper-bound and power constraints, enumerates small two-contact graphs for the one-vertex extension bound and tests the final scalar absorption. Compare [its receipt](check_apex_cutoff.txt). The [pricing control](check_effective_log.py) checks the band, coefficient and clock calculations against [its receipt](check_effective_log.txt). All of these are finite subtests. No run claims an empty round at the required parameters.
