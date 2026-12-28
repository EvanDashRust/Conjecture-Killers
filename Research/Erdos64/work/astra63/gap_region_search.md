# Terminating regional test for the bounded-gap branch

**Written algorithm and termination proof.** Fix integers \(\Delta\ge3\) and \(R\ge1\). A finite search returns a logical order cap \(B(\Delta,R)\) on every opened rigid atom of maximum logical degree at most \(\Delta\) with the following data.

* It is a genuine [ordinary opening](general_pole_geometry.md#physical-bodies-and-decomposition) below the one-defect minimum N.
* On each nonbare slot the entire actual through menu has successive differences \(x'-x\le Rx\) and contains some interval \([l,2l+1]\).

There is **no price cutoff, proportional interval excess, or numerical detour constant** in the input. Degree is tested only at that opening. There is a more general bound linear in the number of marks on partial graphs with the same real data and neighbor hypothesis. The algorithm has not been run through a successful round. Its scope does not include arbitrary degrees or an arbitrary unbounded gap ratio.

The two main inputs have separate functions. [Extraction](weak_region_cutoff.md) has a specified integer bound independent of all unknown prices. [Marked loss](gap_marked_loss.md) rules out an infinite sequence of nonempty tests. The latter input and [interval tightness](weak_activation.md) are written proofs with earlier dependencies, including computer-assisted ones. A checked empty round would need only the forward implications, even without the limiting arguments.

## One finite round

For \(s=128,129,\ldots\) set
\[
         S=2s,\quad K=2^{\max(2^{100},(1000S\Delta)^{100})}.
\]
Consider nonempty simple logical graphs on \(m\le K\) sites of maximum degree at most \(\Delta\), with **at least one** and at most \(2m/s\) marks. Unmarked degrees are at least three, and unmarked nonempty sets leaving at least three sites outside have at least three distinct outside neighbors. The graph need not be connected.

Consider the following types for every edge.

1. A bare unit edge.
2. A complete private slot given by its ordinary blocks and real joins, with actual maximum \(p\le s\), the stated relative gap test and a chosen interval \([l,2l+1]\) with \(l\le\lfloor s/4\rfloor\).
3. A numerical menu of distinct positive integers, all but its last at most s and its last in \([s+1,(1+R)s]\). It passes the same gap test and contains a chosen interval as in type 2.
4. An interval \([l,2l+1]\) with an unknown integer \(l>\lfloor s/4\rfloor\). There is no upper restriction.

Restore only types 1 and 2 on **all** the m original sites. Check genuine private geometry, at least one incidence at each endpoint for every restored slot, full nonanchor stars, simplicity, absence of dyadic cycles, and absence of any one-defect graph through the order of this restoration. The last check enumerates arbitrary finite simple graphs of those orders. It means precisely order strictly below N. No full-degree test is made on anchors incident to missing types 3 and 4. Use all actual through prices of type 2, and require that the independent sums around **all** simple logical cycles using the recorded data, including 3 and 4, miss every dyadic at least four.

Type 2 has a finite enumeration. Each ordinary block in a slot has positive through length with maximum at most s. There are at most s such blocks by addition of maxima, since joins cost zero or one. Each block has order at most \(U(s)=2\cdot3^{4s^2+1}\) by [the physical depth-first bound](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). Thus \(m+|E|sU(s)\) bounds the restored order. One can enumerate the actual blocks and joins, or designate slots on bounded graphs and test the conditions. This uses no order bound for an omitted edge.

## Finite elimination of all unknown widths together

Here is a direct synchronous binary test. On a cycle with h type-4 edges and a choice of prices on every other edge of total b, write I for the set of those h edges and \(X=\sum_{i\in I} l_i\). When \(h=0\) check the total directly. Otherwise the exact sum interval is \([b+X,b+2X+h]\). It misses every dyadic if and only if there exists an integer c with
\[
                 \lfloor(b+h)/2\rfloor+1\ \le c\le b-1,
             \qquad X+c\text{ a power of two}.                 \tag{1}
\]
Indeed the preceding power D must satisfy \(D<b+X,\ 2D>b+2X+h\). Put \(c=D-X\). Conversely those strict inequalities place the full interval strictly between consecutive powers. Here X exceeds 32. An empty c range fails immediately.

Make finitely many c choices independently across all cycle and b tests but keep the **same** variable for each type-4 edge everywhere. Put \(l_i=\lfloor s/4\rfloor+1+y_i,\ y_i\ge0\). Each remaining constraint asks that a positive constant plus a subset sum of the y's be a power. Start a carry at that constant for each row and one unseen bit flag. At each step choose one low-to-high binary column for all y's, add the row's column sum to its carry, output the low bit and replace the carry by the integer half rounded down. Reject on a second one bit. Accept when all carries vanish and every row has seen one bit. Each carry stays at most the larger of its initial value and its number of summands. Thus reachability is finite. Finite paths specify nonnegative integers and witnesses can be padded by zero columns to drain every carry. Empty systems impose no constraint. This neither treats the l's independently from one cycle to the next nor postulates a bounded replacement preserving an exterior.

## Why an empty round works

For any nonempty real marked graph as in [marked loss](gap_marked_loss.md) with all slots genuine of the stated kind, suppose \(z\le |J|/S^3\). Use [weak region extraction](weak_region_cutoff.md) to obtain a graph as in this round. There is at least one mark. Otherwise every logical site has degree at least three and expanding **all** its slots in full gives minimum degree at least three strictly below N. This is impossible.

On each nonbare edge choose a qualifying interval. If \(l>\lfloor s/4\rfloor\) use type 4. Otherwise take type 2 if possible, and for actual maximum above s use all prices through the first price strictly above s. This prefix still contains the chosen interval, and its last value is at most \((1+R)s\) by the actual gap test. Thus it passes type 3. The records are all subsets of actual menus, so the independent cycle tests hold. The restored graph is a real subgraph of order below N.

Consequently, if this round is empty, every such graph satisfies
\[
                              |J|< S^3 z .
\]
An opened atom has the two marker ends as marks. Their missing edge does not affect any unmarked star and the original 3-connectivity gives the neighbor test. One may take \(B=3S^3\) to allow a third padding mark. The same round applies to a least one-defect example in the [no-bivalent branch](serial_reassembly.md#the-branch-without-a-bivalent-vertex) under its written comparison and tie-break. That graph is simple 3-connected cubic. Delete one vertex and mark the three neighbors, obtaining an all-bare graph of order strictly below N, so \(N-1<3S^3\) in this branch.

## Why a round terminates the search

Otherwise take one passing graph per s, including a realizing integer assignment to every type-4 variable. Then \(m\ge s/2\to\infty\) by the positive mark requirement and the damage fraction tends to zero. By [weak interval tightness](weak_activation.md), the number of type-4 edges is \(o(m)\). Indeed their widths tend uniformly to infinity, all nonbare records supply the required independent weak intervals and logical sparsity follows from the fixed degree bound. This use is on the original candidates **before** erasing any edge.

Erase every type-4 edge and mark both ends. This keeps the same sites and only \(o(m)\) damage. Every unmarked star remains intact, so the neighbor condition persists. Types 1 and 2 have already passed the common physical comparison. On type 2 the [charged price inequality](first_body_pressure.md#a-simultaneous-small-term-allowance) holds at a single absolute \(\gamma>0\). On a type-3 edge the recorded minimum d is at most \(s/4\) and the recorded maximum p exceeds s. In particular
\[
                             p-2d\ge p/2 .
\]
Decreasing the common \(\gamma\) to at most \(1/2\) handles every edge. The only numerical edges now have maxima tending uniformly to infinity. The numerical extension of [marked loss](gap_marked_loss.md#statement-and-comparison-licenses) excludes this sequence. This proves termination. The algorithm never asks for that \(\gamma\), a tail rate, or a slot-volume oracle.

## First failure and dependency order

Take a **least-order** body below N failing the [two-lead singleton condition](bounded_gap_singleton.md). In the branch where all its raw body menus throughout the derivation have the R bound, every slot has it by independent addition, and every nonbare slot supplies the interval by proper-body minimality. In particular the following is a terminating procedure for fixed \(\Delta,R\).

1. Find an empty round as above. This depends on neither the failed body nor its largest scale.
2. If **some atom attaining maximum logical circumference in this derivation** has degree at most \(\Delta\), that maximum M is at most B. No degree test on *other* atoms is needed. Apply [the explicit height and order calculation](bounded_gap_cutoff.md#input-and-output) with parameter B in place of M and its general logical order bound \(b=2\cdot3^{B^2+1}\). If all atoms have degree at most \(\Delta\) one can instead take \(b=B\).
3. Enumerate through that physical order as in [the bounded-gap decision test](bounded_gap_cutoff.md#what-this-decides-if-m-is-given). Test for one-defect witnesses, recognize genuine bodies, and exclude **every** earlier singleton failure at a smaller order, even one outside the branch. The degree condition here concerns a valid full derivation. One may test all valid derivations at the finite orders.

This gives a computable bound for this part of the first-failure disjunction. An actual one-defect witness would solve the original problem by [doubling](terminal_comparison.md#exact-reduction). A negative result about this branch would still leave the large-gap case and the case where every maximum-scale atom has too large a degree. Even a first failure of the singleton condition is not in itself a counterexample to the original conjecture. No implication forcing the gap ratio to be large is assumed.

For reproducible finite checks see [the control](check_gap_regions.py) and [receipt](check_gap_regions.txt). These check the arithmetic and sample finite predicates, not termination, the large structural inputs or a successful empty round.
