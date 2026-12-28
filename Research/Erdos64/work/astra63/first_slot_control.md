# Why a singleton check at the original lower cutoff can miss a word

This control tests the arithmetic in [the first-failure criterion](first_bad_slot.md). Take the charged menu
\[
                        X=[8,11]\cup[15,17]\cup\{40\}.
\]
It has a unit change, both parities and margin greater than \(1/4\). At \(J=41,\ \delta=1/8\) its singleton \(Y_1=1+X\) passes. The two-term word fails, since
\[
        Y_2=1+2X=[17,29]\cup[31,35]\cup[49,52]\cup[56,58]\cup\{81\}
\]
has best interval excess \(-5\). Nevertheless, at **every** \(k\ge1\) and \(0\le z\le k+1\), the menu \(Y_k-z=1+kX-z\) contains a dyadic. For \(k=1,2\) use \(16k\). For \(k\ge3\), taking h terms in the upper interval and the rest in the lower gives all prices in \([8k+7h,11k+6h]\) before shifting. These intervals abut or overlap for all \(0\le h\le k\), giving \([8k,17k]\). After shifting, the upper end minus twice the lower is \(k-1+z\), sufficient at these prices.

The spectrum can be realized in an actual simple 2-connected subcubic dyadic-free graph, **with many extra bivalents**. For terminals s,t use two disjoint alternatives.

* Use a seven-edge path with private two-edge detours in parallel at edges 2, 4 and 6.
* Use one lead to u and another from v, with two separate u,v paths. The first has 12 edges with private two-edge detours in parallel at edges 2 and 4. The other has 37 edges.

Each selected detour adds one. The s,t lengths are \(X-1\). Apart from triangles the only cycle lengths are 21 through 26, 46 through 49, and 49 through 51. There are 62 sites, with 50 bivalents including the two terminals. The construction does not meet the full-body hypothesis. It distinguishes the single test with a shifted lower threshold in [the single-body note](singleton_test.md) from an invalid arithmetic inference at the original threshold. Passing all the repeated-word ring tests alone does not resolve that distinction.

Run `python -B check_first_slot.py` and compare with `check_first_slot.txt`. The script checks this realization using all terminal paths and all simple cycles, together with connectivity after every single-site deletion. It also computes the exact small-term allowance on a sample finite menu alphabet at \(J=8\) and checks the extension to longer words, and exercises the reservation and shift estimates on synthetic integer menus. A separate charged-menu test computes the width-constrained loss through s=8 on four synthetic menus, verifies the extension on all multisets of lengths 9 through 13, and tests 3,000 route and circuit charges for the [finite window](finite_window.md). These controls do not enumerate actual eligible full bodies or run any regional round.
