# Evidence and reconciliation, 12 December 2026

The starting revision of EvanDashRust/Conjecture-Killers was
[becce34](https://github.com/EvanDashRust/Conjecture-Killers/commit/becce34c9485c3251fa008afb5a635cc0b16041d)
on main. The workspace had no existing checkout to rewind. The three
research branches (phase II, crystal components, Operation Selfridge)
predate the relevant main history. No applicable AGENTS.md was found.

## Mail record

The private evidence index records the dates and provenance of the
handoffs. The originals and message links remain outside Git. The
December 12 recovery found 40 reports and one delivery notification.
The earlier ZIP and text-only resend of the one-extra result were
both accessible. No claim relies on a delivery notification.

All 46 attachments were retained and hashed. The script
`recover.py` in that folder verifies the saved lengths and SHA-256s,
unpacks nested ZIPs and decodes embedded sources. Checksums supplied
inside the payloads are checked where available. The 216 individually
extracted files have a separate manifest. Earlier archival replays
are under `archive/`, the later runnable sources under `replay/` per
message. The following SHA-256s identify the private inventories.

```text
41b420f306e4153f3ccacc99d0d259e1ff033e75a6c5609eec0dccc1fe90b46c  provenance.json
83d7bac24152f338328ac35d925ff93ca368adc577ab579af5aaf2072ee0bbb7  embedded.json
```

## December 12 recovery

The named P15 checkpoint archive, including its original CHECKPOINT.txt
and package.py, was unavailable. Three newer full handoffs were
recovered from the private source, including their seven replay files
each. All dates and times below are UTC.

| Branch | Report | Masks | Degree trees | Reported residuals |
|---|---|---:|---:|---:|
| P14 | Dec 12 12:03:08 | 7,334 | 5,439 | 7,872 |
| P15 | Dec 12 08:00:24 | 12,018 | 8,536 | 10,561 |
| P16 | Dec 11 23:55:48 | 17,733 | 12,014 | 10,263 |

All three probe logs matched their reported SHA-256 values. A separate
projection checker enumerated every binary mask without the four-site
clause and checked the projected incidences, conflicts and base cycles.
At P15, 31 conflicts involve forced label equality at sites 0 and 14
with both adjacent to the marked neighbor, giving a physical avoiding
square. These are separate from 157 distance conflicts. The 460
one-label and 2,834 two-label base octagons leave 8,536 masks.
All four P15 hashes matched. The December 12 replay used 4/4/3/4
workers for probe, degree search, primary exterior and independent audit
respectively, with CPython 3.12.14 and assertions enabled. The original
coverage check and [extra trace walk](check_residuals.py) passed,
including the positive P16 exterior-chain control, negative isolated-port
control and every multiplicity. All 10,561 residuals are distinct.
Maximum primary calls per residual were 269 against the cap of 12,000.
No exhausted or open leaf was counted as closed. The replacement private
handoff was extracted and its manifest, coverage and traces rechecked. P14 and P16 exterior closures have
not been independently reproduced here. Each branch presupposes the
previous longer-path result and the earlier baseline below equality.
The separate [marked proof](marked.md) bypasses this entire ladder.

## What had reached the repository

* [Vivian's checkpoint](../../Vivian_Research_Checkpoint.md) at
  `787627fe45f19370be512a476657f789aa96cec1` cuts off at December 6,
  14:40 UTC. Its annexes include the full width-seven two-terminal
  closure (the short-route email was intermediate), the ten-site and
  twelve-site width-eight results, exact interface, counterexample to
  pair-only transfer, sharp short-cycle thresholds and light-child repair.
  A zero-length path occupies its host. The 8,715 length bits at eight
  sockets refer to simultaneous disjoint path matchings with total
  length through \(16-2k\) for \(k\) pairs. Incidences at a common host
  cannot be split into fictitious vertices.
* The December 6 mail only licenses a heavy-parent generation shortcut
  through order 15. Later [ordinary](../shore_push/vivian_replay/OrdinaryFifteenSiteAncestors.md)
  and [one-defect](../shore_push/vivian_replay/TerminalFifteenSiteAncestors.md)
  closures at `4a8d000f281e755176a47d60589d413b2fcc664f` use the complete
  light banks and root checks (8,778 and 444,141 models). The rooted
  carving has width at most eight and **every** eight-edge cut has
  at most fifteen vertices on the inward side. For triangle-free
  minimum-degree-three inputs rooted at an endpoint the ordinary result
  gives a square, octagon or 16-cycle avoiding a prescribed edge. For
  two bivalent terminals \(s,t\) with all other degrees at least three,
  rooted at \(s\) and with \(H-s\) triangle-free, the latter gives such a
  cycle in \(H-s\). Higher-order generation checks do not remove the
  inward-side condition.
* [Inactive matching](../shore_push/MarkedRootInactiveMatching.md)
  at `1c817f4c222c1ed04b064c6730d6739a6d8c43cd` gives
  \(2(n-1)\ge9(d-1)\) in the triangle-free marked avoidance problem.
  The later mail uses additive bounds with different small-degree
  coverage. Its chain through \(3d+7\) and the ten-unit case files were
  absent from the starting Git revision.
* [SpanningShoreRestart](../shore_push/SpanningShoreRestart.md)
  at `92fc10ea0a4355906a32e47a1725ad6cb0afba40` rules out extracting
  a positive density of the proposed bounded-cost strips just from
  the third incidences. One 348,840-site cubic example has its first
  dyadic at 32. None of these results supplies a bounded carving or
  a bounded local cycle length for the unrestricted problem.

## The private induction and audit

Here \(G\) is triangle-free with minimum degree at least three. At
equality \(n-1=3d+b\), the graph \(F=G-N[r]\) has \(2d+b\) sites. A site
has at most one neighbor among the \(d-1\) unmarked labels. Each label
occurs at least twice. Hence holes plus multiplicities above two total
\(b+2\). On a four-edge path the two labeled ends must agree, and if
both flanks were also labeled, they would have to agree despite being
two steps apart. The four-position hole clause follows. Agreement
propagates across neighbors of equal labels. Locally forced excess
is a lower bound, since merging classes can only increase the sum of
positive excesses above two. A leaf or degree-two hole needs the edge
to \(w\), so two forced sites cannot share a label or have an
\(F\)-path of length 1, 2 or 6.

* **December 9, 07:56 UTC (02:56 Eastern).** The universal \(3d+7\)
  report relies on the December 6–8 smaller budgets through \(3d+6\),
  and on the nine-unit exclusions of multiple exceptional components,
  trees, single rings and disjoint rings. The remaining component
  contains a theta or figure-eight. Growing ears from either seed
  suffices because a component outside a maximal such core with two
  attachments would supply an ear, and a cycle outside would be
  disjoint from a seed cycle. An open ear is forbidden when some old
  endpoint path leaves a cycle off that path, and a closed ear when
  deletion of its base leaves a cycle. The reported numbers of colored
  classes by added ears are 15,574 / 15,695 / 1,248 / 2 / 0. The last
  zero stops the induction, with 285 compatible final partitions.
* **December 9, 11:48 UTC.** At ten units a component other than a
  fully labeled four-vertex path costs at least four by the reported
  through-six census. Hence there are at most two, and if two each
  has strong cost at most six. The weak-cost cases are 4+4, 4+5,
  4+6 and 5+5, with 13 positive profiles, 227 scenarios and 1,542
  reported partitions. Each fully labeled four-vertex path needs two
  distinct inactive mates for its interiors. An all-path collection
  cannot provide them.
* **December 9, 15:52 UTC.** One exceptional tree or unicycle with
  any number of those paths is treated by the planted-tree and ring
  banks. The reported compatible partition counts are 762 and 1,366.
  The reconstruction uses the actual label stars and forced edges
  to \(w\), omitting optional edges and the mark. Adding edges preserves
  a witnessed simple cycle. These reports leave one multicyclic
  exceptional component. We inspected the reductions and corresponding
  sources, without reproducing every historical atlas or certifying the
  entire private induction.
* **December 9–11.** The P29 exclusion starts the downward induction.
  The two path-mask programs in the two-component handoff were replayed.
  At ten units the P27/P28/P29 counts were 73/17/0, with all P28
  masks using ten holes. The separate P28 program closed the 17 masks
  (13 forced-mark conflicts and four octagons). The P27 through P17
  files handle a simple path of the specified order with no longer
  path. The paths need not be induced. A longer path rules out a
  branch only conditional on the previous rung. The December 11
  P18 attachment (15:56) reports 28,300 masks and 4,655 residuals.
  P17 (19:57:35), then the newest report, left equality without a P17
  in the inherited scheme and retains \(3d+7\) universally.
* For a path projection, deleting not-yet-introduced sites cannot
  increase the forced local cost. New sites can attach to multiple
  old vertices. The late replays branch also at deficient exterior
  sites, including reuse, fresh labeled and fresh hole options. A
  split choosing a deficit-sized subset is complete because every
  valid extension contains some such subset. Literal cycles using
  several classes require proved pairwise distinctness. The P17
  longer-path test visits simple paths anywhere in the current graph,
  including the supplied exterior-chain control. A depth or work
  limit is an open state.
* **Fresh trace checks.** P22 needed an extra check because counting
  printed states alone does not certify the absence of open leaves.
  P17 was checked as the then newest and largest residual set. We ran
  both implementations for both rungs. P17 used two mask workers for
  the probe and branch trees. The independent traversal overlapped
  the tree generation, with a read-only cache of the path model.
  Remaining even port masks above or equal to 30,000 were distributed
  across three workers. The duplicate serial tail was stopped only
  after the combined results passed the hash and coverage checks.
  The private `pipelined/` folder retains these scheduling scripts.
  All four P17 transcripts reproduce the hashes supplied with attachment
  `f934f727684acf472d98c6673ed42048baf4e46985628e42dc69b204b27b524f`.
  The original `coverage.py` passed. The [additional checker](check_residuals.py)
  matches every state including its multiplicity and checks for
  unresolved independent leaves. See [receipts](replay_receipt.txt).
  Neither this replay nor an individual rung certifies its predecessors.

[The new marked theorem](marked.md) bypasses the full chain with an
independent proof of the stronger universal conclusion. No conflict
in the scopes of the verified results was found.

## Public sources checked

The [rooted theorem of Chiba, Ota and Yamashita](https://arxiv.org/html/2008.09783v1#S2.SS1)
is used for a difference of one or two in the auxiliary comparison
with one further possible defect. The newer
[fixed-edge proof](general_steps.md) gets a difference exactly two
in the square-free case without that extra defect, independently of
this external theorem.

The [live brief](https://lefttosolve.com/p/Erdos64.erdos_64/agent.txt)
was open on December 11. We did not rely on its order-49 census entry or
special cubic results. Direct access to the [problem page](https://www.erdosproblems.com/64)
returned HTTP 403. The one-defect comparison appears in
[Ducoffe and Dumitru, Theorem 4.2](https://arxiv.org/html/2609.28594v1#S4.SS1).
The [December 1 journal entry](https://isitsolved.com/journal/2612.00582/a-lean-formalization-of-iis-2611-00573-and-a-path-length)
has an [actual Lean receipt](https://isitsolved.com/lean/receipts/ef4ddc55622c).
The checked archive digest was
`f420d0b1179ea5431b379d1bef93e8cf2627f0d48571b4d2db7283d7c7025d27`.
The [pinned adapter](../shore_push/detour_replay/README.md) and
[transcript](../shore_push/detour_replay/verification.log) give
`TerminalCycles.erdos64_iff_two_defect_detour` and the target equality
with only `propext`, `Classical.choice`, `Quot.sound`. The equivalent
assertion is that in any finite dyadic-free simple graph with distinct
reachable degree-two vertices and all others of degree at least three,
some simple path between those two has length strictly greater than
twice their distance. This is a proved equivalence to an open statement.
The archived build ran in Lean 4.27.0. This session inspected the receipt
and existing replay instead of performing a new Lean build. All new work
here is mathematical writing or executable finite verification.
