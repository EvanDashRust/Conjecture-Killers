# Erdős #64 · Arbitrary-access bridge trees · 26 December

Fetch **research/erdos64-astra63** and verify local changes before work. The old untracked Python cache is unrelated. This extends [the side-arm checkpoint](SideHandoff.md), [the earlier folds](FoldHandoff.md) and [the original gap audit](return_gap_audit.md). The finite searches are tracked separately in [the finite handoff](FiniteHandoff.md).

**No complete proof or certified counterexample.** The tree statements use the embedded hypotheses, optimal packing of m sites by \(h=o(m)\) paths, full stars away from the sparse cut C in a 3-connected host, and growing order at most the one-defect minimum. In particular all finite one-defect tests are available in this contrary sequence. These are written implications using the previous inputs. The finite block lemma itself does not need this order hypothesis.

## What changed

* [0a08733](https://github.com/EvanDashRust/Conjecture-Killers/commit/0a08733fe73dee9c4b0556129bb4120fc127fc03) · [An extra run on a neutral ladder](neutral_extra.md) and [a deepest failed bridge](deepest_bridge.md). When a direct label occurs again at a lower cost, use the other record's run to correct the grid. For the rest, group triples at the same actual direct label. A three-spoke comparison forces a power between the scarce labels of the neighboring children. This is why labels must be counted across a range of scales.
* [42e260a](https://github.com/EvanDashRust/Conjecture-Killers/commit/42e260a46c3a413ddbdda0cf300e2b47fff484ce) · [Two modular corrections](neutral_residues.md), [the residue block lemma](residue_block.md) and [the small-change gate](small_gate.md). An initial positive difference through four, at **any** price, suffices for successful folding apart from \(o(m)\). For f three or four, two separated extra arms with nonzero changes modulo f give the needed residues. For four the baseline parity still matters. The 2-connected block argument uses the direction of the approach to a strand, including a separate reverse access at the first seam.
* [8b01835](https://github.com/EvanDashRust/Conjecture-Killers/commit/8b018359c145fd44eeac815364ac03d4ec9ca3a5) · [Arbitrary rigid access](free_failure_tree.md). Even with **no change on the approach**, all failed blocks are bridges to depth at most ten in all but \(o(m)\) records. To get this conclusion for a nonbridge with possible failed children, use a deepest failed nonbridge and include the bridge trees of bounded depth below it. A new opening at a different direct site need not have a change. Its endpoint multiplicity comes instead from orientation and the label count at the original main scale. Check physical use of the displaced start at that site.
* [Consequence for contacts deep in the core](deep_marks.md). Any further sparse deletion loses at most ten final edges of all but \(o(m)\) private approaches to hanging sites. For a positive family of sufficiently long approaches we get disjoint actual returns meeting the approaches within eleven edges of those joints. The remaining link to a successful spare costs at most twelve. No assumption on how the original access compares with the body price is used.

* [One bounded difference](full_difference_gate.md). Combine the two theorems **after** proving the arbitrary tree statement. A deepest failed bridge is impossible with a fixed difference of any positive size, so the original fold succeeds except for a negligible family. No restriction on gcd or on approach length remains.
* [5434d46](https://github.com/EvanDashRust/Conjecture-Killers/commit/5434d46e3db712ca8c9059117ff40779d9c83687) closes all three circumference cases at 39. The unrestricted lower bound on circumference is now 40. The marked subcubic replay matched all 32 rows of the earlier order receipt.

## Verification

From the ASTRA directory, with assertions on, run

~~~sh
python -B check_neutral_extra.py
python -B check_residue_block.py
python -B check_small_gate.py
python -B check_free_failure_tree.py
lean NeutralResidues.lean
lean FailureTree.lean
~~~

All four Python receipts matched a fresh replay on the fetched 8b01835 files. The block generator tests all 6,387 generated 2-connected graphs through order 14 without 4- or 8-cycles, allowing arbitrary markings subject to the lemma. The separate availability check forbids only squares and tests 4,621 roots through order ten. [Correction arithmetic](NeutralResidues.lean) and the earlier [state closure](FailureTree.lean) import only Std. [Arithmetic report](neutral_residues_lean.txt) · [tree report](failure_tree_lean.txt). They passed with the pinned Lean 4.34.1 and also 4.33.1 and 4.36.0. The physical constructions, decomposition proof and asymptotic transfers remain outside those formal checks.

## Next problems

After a sparse cut, hanging sites can still be successful and carry very large bodies. A failed bridge tree can still have a leaf with one direct label and one successful child. An extra price on a new T ear through a deep mark is not automatic. Look for a way to control the **bare** return core with the successful components left as decorations. In particular, a failed child with any fixed bounded price difference on the approach to its base is negligible, two W decorations cannot produce a power via a bounded intervening path on a positive linked family, and direct contacts still obey the fixed-distance tests. Try to turn these local restrictions into the required simultaneous entrances. Keep the arbitrary finite minimum and the host hypothesis separate from the geometric problem.
