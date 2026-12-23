# Source update, 22 December 2026

Restarted from the clean research/erdos64-astra63 branch at
[c777f06](https://github.com/EvanDashRust/Conjecture-Killers/commit/c777f0696de3a74cf68abf2c30322f4db5f01f59),
including the December 14–15 additions after the earlier suspension.
The pathwidth-five paper branch is separate. Neither the unrestricted
question nor a counterexample was verified in the sources below.

## Literature checked before the new attack

The [live brief](https://lefttosolve.com/p/Erdos64.erdos_64/agent.txt)
generated at 22:30 UTC still listed the unrestricted statement as
open. Also checked the [problem tracker](https://isitsolved.com/erdos/64),
arXiv, DataCite, OpenAlex and Hexagon. Direct access to
[the problem](https://www.erdosproblems.com/64) and its forum was
blocked by HTTP 403. This search is not a completeness guarantee.

* [Ducoffe and Dumitru, arXiv:2609.28594v1](https://arxiv.org/abs/2609.28594v1)
  includes the one-defect comparison. The project uses the explicit
  [local proof and tie-break](terminal_comparison.md).
* [Klaise, Hexagon 2612.03434v1](https://hexagonmath.org/pdf/2612.03434)
  states the cubic planar case. Section 3.3 explains the limitation of
  excluding just bounded powers using a ring of copies. [Hexagon
  2612.04340v1](https://hexagonmath.org/pdf/2612.04340v1) treats
  treewidth at most four and special constructions. These are
  restricted results. No new Lean kernel check was run here.
* The following are **abstract-level reports only**. Zenodo full
  records were inaccessible. [Iglesias García, Dec 22](https://doi.org/10.5281/zenodo.25520900)
  excludes a specified 29-site three-port contract. The separate
  201-root census leaves ten open. [Italiano, Dec 21](https://doi.org/10.5281/zenodo.25472830)
  reports graphs of orders 8599 and 8708 avoiding powers through 64
  with explicit 128-cycles. [Devine on width five](https://doi.org/10.5281/zenodo.25435344)
  reports 4,8,16,32 sufficing at treewidth at most five. [Devine on
  order 65](https://doi.org/10.5281/zenodo.25376671) reports a separate
  finite calculation. None is an input to the new packing proof.

SHA256s for the brief and the three inspected PDFs, in order

    ea78bbe3721432203c276c6969d76c2e89b4d07b0030329c82dc10e3acb9c74b
    d66263328ea923cc5b012d1f8895a6a0f3b4c6f4783fa62009e936b2cff22b02
    c1a1d0e485fa6f6111eafb1452745d3ecb35a0d765fe5467ce26fb3dce3cd1f4
    b35da4bafd80cd1725f045a92be9958c2ea81589527706bc6f5481688731579f

## New private reports

The [earlier record](sources.md) is supplemented by 23 messages
through 18 December 03:46 UTC and all 42 attachments, recovered with
byte counts, dates, message links and hashes outside the public tree.
These include proof text, replay code and two archives. Retrieval is
not replay. The later marked-root report overlaps the project's
[3d+8 work](marked.md). The new P23 report extends the **claim** to
|G|−1 ≤ 3d+9 for a triangle-free graph of minimum degree three with
a prescribed incident edge rw at a degree-d root r and a simple path
on 23 vertices in G−N[r]. Its target is a 4- or 8-cycle avoiding rw.
The 3d+9 calculation has not been independently validated here.

The subsequent attachment-tree notes take c777f06 as baseline. In
the Dec 16 contact correction, restoring selected exterior blocks
must charge **all** retained neighbors of the omitted interiors.
A noncut contact on the exterior side can be deficient as well as
a cut vertex. In the 3-connected cubic case the bridge tree with
one leaf per boundary edge permits simultaneous passages through
nonbridge blocks between distinct ports. One can also charge each
block by half its circumference times its port count in a tour of
the tree spanned by the feet, using separate physical ears. The
tours of different components can overlap. Charging their lengths
as if disjoint is unjustified.

The Dec 17–18 work localizes triples of feet in nearby bins, then
studies exchanges on pendant rails with an original mark in the
retained core and strictly ordered private chambers. For an early
switch from active rail a at depth x to a vacant rail b at depth y,
the gain is h+x−y on dropping a. Continuing a instead gains h−y.
The initial cost is the length pruned from the core. With one
vacancy per candidate, applying both directions in the two affected
candidates contributes 2h in total. If every possible final vacancy
has a later filling ear, the sum of twice the early lengths and the
late price-minus-depth terms cannot exceed the sum of initial core
losses in a maximum tree. Shared chambers across different candidates
are allowed. The strict example displays +237 for one candidate and
reports +546 as the actual restricted optimum. The reported 320,975
trees are a bounded check. Arbitrary attachment trees need not provide
the core mark, ordering or final fillings. None of these conditional
mail claims is required for the all-ratio packing estimate.

## December 23 follow-up

The problem tracker still showed open and the brief returned identical
bytes at 09:29 UTC. The problem page and forum again returned 403.
The math.CO preprint check did not surface a resolution.
[The December 23 data record for Iglesias García v0.7](https://doi.org/10.5281/zenodo.25546578)
reports a reduction of a particular triangular-bridge subtype at
order 69 to the excluded 29-vertex residual. Its separate order-68
transfer is explicitly left as a contract and the order-34 census
remains 191 of 201. This is an abstract-level update from DataCite.
Zenodo direct access returned 403. It is not a premise of the
geodesic or stationary-line arguments.
