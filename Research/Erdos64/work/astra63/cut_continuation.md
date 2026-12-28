# A prescribed continuation across each cut

Use the hypotheses and notation of [any two cuts](any_double_cuts.md), including possible contact repetitions. For a middle call its gain table G, with left choice indexing the row. The following conclusions apply on the physical middle whether its omitted crossing slots are bare or active.

1. Every row and every column has a nonnegative entry.
2. The sum of the gains in each row and in each column is at least minus one.
3. Suppose \(G_{00}=-1,\ G_{01}=G_{10}=0,\ G_{11}\le1\). Then the actual turn distances satisfy
   \[
               -2\le d_{01}-d_{00},\ d_{10}-d_{00}\le1.          \tag{1}
   \]

With distinct contacts and a 2-connected middle, use [the prescribed turn](prescribed_turn.md), [the row inequality](row_gain.md) and [positive crossing](positive_cross.md). In case 3 the last theorem forces \(G_{11}=1\), so the tight-table clause of the row inequality applies.

## Remaining middles

All cases below use [the three-contact facts and separation argument](any_double_cuts.md#three-contacts-on-a-piece). We detail the signs even when a positive gain is present elsewhere in the table.

* When both contacts are shared, the trivial matching gives zero and the other values are a bare minus one or positive. In case 3 the negative turn has length one and both neighbors are trivial.
* When just v is shared, use x,y for the two other contacts. The matching with the trivial v,v turn has nonnegative gains. If v is not a leaf this follows on all pairs by the three-contact estimate. Otherwise remove its initial unit edge vw. With w distinct from x,y, all gains on w,x,y are nonnegative, and a turn at v loses one. With w one of x,y the remaining two-site turn has gain at least two since at most one end can now be a leaf. Either way claims 1 and 2 follow. In case 3 suppose the losing turn is v,y. The x,y turn has gain zero, so w differs from x,y. Then w,y in the trimmed graph also has gain zero. In a connected three-contact graph with two zero gains the remaining gain is at least three unless the graph is the triangle. Indeed the non-2-connected argument for three contacts gives two strictly positive turns. With exactly two bivalents use ordinary detour, and with three bivalents in a block use the total gain. As the third gain here is at most two before restoring the leaf, the trimmed graph is a triangle. Thus \(d_{00}=2\) and its neighboring lengths are zero and one.
* With distinct contacts and a logical bridge or cut vertex, split into two sides, each with one left and one right contact. Use the same-side matching. Both these gains are nonnegative. Every different-side turn has gain at least minus one since it uses two nonnegative side gains (zero allowed at a coincidence) and a bridge slot or common joint. If a joining contact on one side coincides with a boundary contact then the within-side gain there is at least two by the two-site test. Thus in case 3 the two sides have three distinct contacts each, the bridge is bare, and each side has two zero gains. One is on the within-side turn and one on the leg of the losing cross-side turn. Were either side not a triangle the remaining gain there would be at least three. This gives \(G_{11}\ge2\), impossible. Thus the two triangles joined by a bare bridge give \(d_{00}=3\) with both neighboring distances one.

These arguments concern a split of a **logical** middle with all real internal slots restored. When the logical graph is 2-connected its expansion is 2-connected by the bypass test. A logical bridge may be a whole series of two-port bodies, whose actual minimum and maximum are used. Omitting the bridge removes one logical direction at each end even if there were two physical contacts.

## Consequence for all double crossings

There is now a stronger version of [the double-cut test](any_double_cuts.md). For **any** \(k\ge2\) selected marker cuts with both real crossings nonbare, put U equal to the sum over the cuts of the smaller chosen widths. Then either a genuine turn has a consecutive gap of at least \(U+2\) starting at a price at most twice its distance, or the raw terminal spectrum contains an interval of excess at least \(\max(3,k)\).

Indeed if the early gaps are absent, use the interval absorption in that test. For \(k\ge3\) choose any crossing at a prescribed cut and extend left and right using nonnegative turns. All k crossings pay at least one. If a middle has a positive entry, we can prescribe that entry and extend outward in the same way, obtaining at least \(k+1\). This includes the case \(k=2\) with a positive turn. The remaining two-cut case is the explicit table argument in [the two-cut proof](any_double_cuts.md#putting-the-turns-on-one-terminal-route).

There is no restriction on intervening cuts or high contact patterns. This still uses two nonbare slots per chosen cut. See [the one-active version](single_cut_coverage.md) for choices where one alternative can be bare.
