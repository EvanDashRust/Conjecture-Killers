# The tagged variable event at gcd one or two

This is a conditional exclusion with the same uniform base, growing comparisons, reference cuts and tagged hypotheses as [projected turns](projected_turns.md). It actually needs fewer preparations. Use [tagged infinite block](tagged_infinite_block.md), so the infinite tagged connected component has only finite blocks. Assume it has a variable live turn and the full difference gcd g is one or two.

## All live turns are bare

Each live corner of any finite continuing block has an infinite side, hence has access to a tag there by nearest-owner transport as in [finite side entry](finite_side_entry.md#fixed-sites-of-a-finite-block). Paths in different sides are disjoint and avoid the block except at their starts. The tag paths may be taken at any fixed bounded footprint size before transferring. Equivalently take the countable union over possible fixed sizes. In particular the two marks in each use below are at different reference joints.

Every nonbridge continuing block B has an exact pair of sites. Otherwise its every pair varies, contrary to [variable patch cut](variable_patch_cut.md) using the two tag paths from distinct live corners. A nonbare true slot would force a unit change between every pair by the 2-connected edge-on-path property. Thus these blocks are bare.

Include also this preliminary sparse test, with the same quantifiers as the [reference schedule](tagged_infinite_block.md#the-schedule). For a single nonbare edge uv off T with disjoint marked paths from its ends, require that such an intact bounded pattern cannot survive in the reached union. Indeed any family of disjoint footprints jointly linked from T at one start in each is negligible. Trim the approaches at their first footprint hits, retaining one per hit footprint if necessary, at bounded loss. In the selected pattern follow the half of the indicated two-mark path containing the entry back to its endpoint u or v. Cross the nonbare edge and continue to the **other** marked joint. This gives disjoint approaches to marked joints using a nonbare step. The [preliminary access check](variable_patch_cut.md#a-preliminary-access-check) contradicts a positive linked family. The [bounded-footprint separator](two_contractions.md#one-cut-for-all-bounded-obstructions) now gives the required deletion. This proof uses neither a maximum-price cap on the edge nor 2-connectivity of the two-site pattern. It excludes a nonbare bridge between two infinite sides in the limiting law.

Consequently the entire continuing core is bare also in the case g equal to one. No integrability of nonbare physical durations is required.

## No finite arm

The [base-rooted recurrence and contact estimates](live_cap_transfer.md) apply on this bare core. For **any** finite price p reaching an actual exterior label off a core turn, two occurrences at the same position would close at residue \(2p\bmod g\). For g equal to one or two this residue admits arbitrarily large dyadics. Thus every such finite arm is impossible. This includes every direct slot and every route to one through a finite visible group, irrespective of payment. The argument uses actual finite arms only and does not assert any bound on an old successful body.

There is no visible finite side and the limiting visible graph is the base by [the one-site check](live_cap_transfer.md#where-extra-sites-can-attach). At every bivalent the original full star therefore supplies an old hanging side. By the paid-fold conclusion of Vivian [Pass 311, §§1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/ee581415836925312d2aafe43ccf949eebf77b24/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-311.md), the old failures are impossible by restriction. Each chosen direction is an old successful W with at most one lead. No two bivalents can be adjacent by the paid [four-offset test](folded_spacers.md#four-exact-offsets).

Apply [bare hyperfiniteness](bare_hyperfinite.md). There are at most two ends, so each continuing nonbridge B has exactly two live corners. All bivalents of B apart from those two are genuine bivalents of the limiting base. There is no additional finite side and any infinite side outside B would make another corner live.

## The two available corners cannot protect a whole block

Every such B has an exact pair by the first argument. Use the exact decomposition at that pair. In a deepest parallel part all alternatives are pure of the same length, at least three by simplicity and square exclusion. Thus each has at least two adjacent internal bivalents of B. Every alternative must contain a live corner in its open interior to avoid adjacent bivalents of the base. This uses both available corners on different alternatives.

This deepest part cannot be proper. In an enclosing parallel part take another alternative, whose interior is disjoint from it. If pure, this alternative again has at least two adjacent bivalents, neither live. If not pure, descend within it to a deepest parallel part, again giving adjacent bivalents with neither live. If instead the original deepest part is the whole block, the preceding two-corner condition forces exactly two alternatives, hence a cycle of length at least six. Removing only two possible live positions leaves two adjacent nonlive vertices. This is equally impossible.

No continuing nonbridge remains. Bare bridges have no price change, contradicting the variable-event hypothesis. This is the exclusion at g one or two, without any numerical conclusion on an unrestricted finite minimum.
