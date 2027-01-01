# Simultaneous extensions at the remaining five-site pattern

1 January 2027 UTC. Computer-assisted reduction under [the four-key proof](sixth_bank.md). We state an obstruction in the putative graph even though these computations have not excluded the entire row. The search rules use no new comparison minimum. The selected finite tests are reproducible in [one native program](sixth_fan.cpp).

## 1. The first two levels of choices

Use the exact component of the cited result, with the same height convention. The old zero sites \(a,b,c,d,e\) are 0 through 4, the three ports \(A,B,C\) are 5 through 7. The three ascending branches from those ports have intermediate vertices 8–10, 11–13 and 14–16 respectively in increasing height. Their common height-five end is \(z=17\), with edge to the root \(o=18\). The five zero sites have all their neighbors already present.

Use the [valley rule](sixth_ranks.md#proof-rule) at a deficient nonroot site. With heights \(a',b'\) at the ends, test lengths l from \(\max(1,|a'-b'|)\) to \(a'+b'+1\). The internal heights are \(\max(a'-j,b'-l+j)\). Every extension uses fresh interior and different old endpoints. The five closed zero sites can be ignored as possible old endpoints because their original full degrees were proved exactly. Prepared supports need not be induced.

1. Query the sites of height two, in order 8,14,11, skipping a site if its degree has reached three. Keep every allowed extension not yet refused by a cycle or longer zero path. The resulting list has 27 entries, numbered from zero in program order. The first test eliminates every entry except 0,1,2,3,9.
2. For each remaining entry in that order query 9, or 15 for entry 9. This gives 47 possibilities in total. All except 0,1,2,3 of this new list were excluded. These four all come from the **first** entry of the earlier list.

It follows that all three branches have **two** internally disjoint length-three ascents from their height-two site to z, with the three pairs disjoint except at z. Indeed the unique surviving first entry uses three new ascents, one from each queried site to 17. Call this support S. The new h=3,4 pairs on the three branches in query order are (19,20), (21,22), (23,24).

In S the only possible additional valley extensions at 9 have the following target and length, by the second test. The two ascents of the A branch can be interchanged. A and C can also be interchanged, swapping d with e in the five-site piece. This preserves the entire presented support and all its heights. Consequently **every** such extension at any of
\[
                                  9,19,15,21
\]
has one of the following types, where the parent means the current height-four neighbor up that particular ascent.

| type | target | length | largest final ascending length |
|---:|---|---:|---:|
| 0 | own parent | 8 | 4 |
| 1 | z | 9 | 5 |
| 2 | o | 8 | 5 |
| 3 | o | 9 | 6 |

The restriction holds on each actual presentation of S. A relabeling presents an allowed starting 402 pattern again, and in the search here that key is the smallest of the four. The other keys are not refused by mere occurrence.

## 2. Which extensions can coincide

A simultaneous choice is necessary. At every site outside S in the hypothetical graph fix an ascending parent, stopping on the first hit of S. Give that site its actual first-hit destination. Include the sites of S as their own destinations. At each of the four deficient sources choose a missing incidence and the crossing in the [extension proof](sixth_ranks.md#proof-rule) with these parent choices. If there is no crossing from its destination class the corresponding outside part has one contact and radius at most three on restoring it, impossible. A crossing with a trivial first arm is also allowed.

The four source classes are distinct, and none is an allowed target class. Each selected extension consists of a descending arm in its source class, one crossing edge, then an ascent in the target class. Thus two extensions can share open vertices **only** on their final ascents to the same target. Once two such ascents meet their remaining suffix is common. The fourth column of the table follows from the displayed height sequence. For example on the length-eight passage from height three to six the lowest height is one, attained twice. At length nine to the same target one can start the final ascent at the single height-zero site.

Order the two types on each of the A and C branches increasingly, then order the two pairs lexicographically. This uses just the support symmetries above, including when some entries agree. Enumerate in the indicated order of the four sources. In each case allow a fresh path to the target, or choose any site on a previously inserted tail to that target as first meeting point. If the meeting site has height d below the target, require d at most both tail bounds. Use a fresh path shorter by d to that site. Its height prescription is unchanged on the retained prefix, since subtracting d from the final height and the length cancels. A proposed prefix can be refused only by the same literal tests as in §1. Extra combinations allowed by this procedure need not occur in a real graph. All real simultaneous choices are included.

## 3. Surviving data and reproduction

The third list has 73 entries after the explicit early refusals. The attached replay eliminates 62. The remaining indices and their successive type words are

~~~
1   0001          4   0011          7   0012          8   0013
15  0101         18   0111         21   0112         22   0113
35  1111         38   1112         39   1113
~~~

In these entries all four open parts are mutually disjoint, even when ends coincide. There must be at least one new nine-edge extension to z and at most one to o. The computation does not establish realizability of a surviving entry. It is insufficient to use the entire fifth row as a longer-path refusal in the next row.

[The program](sixth_fan.cpp) uses the solver of [the preceding proof](sixth_bank.cpp), with the root now at 18 and with the five saturated sites off limits for further extensions. It uses exact enumeration of the coherent parent choices in the rank check. All stages were replayed with the indicated query schedules. A dash is an entry **not certified by that stage**; its successors require their own proof. The guard aborts a search, never validates a seed. The schedule picks one heuristic per requested seed. Other attempts play no part in the certificate.

[The ledger](sixth_fan.txt) gives these schedules and the final PASS lines in increasing case order. Build the source with a C++20 compiler at optimization level three. Run the following in the directory of the executable in PowerShell.

~~~powershell
Get-Content sixth_fan.txt | ForEach-Object {
  if ($_ -match '^STAGE (\d+) ([-0-9]+)$') {
    .\sixth_fan.exe $Matches[1] 2 3000000000 $Matches[2]
    if ($LASTEXITCODE -ne 0) { throw 'incomplete stage' }
  }
}
python -B check_sixth_fan.py
~~~

For inspection use the literal word `list` in place of a schedule to obtain the enumeration without the recursive checks. The [secondary checker](check_sixth_fan.py) reconciles the indices, variants and sums in [the receipt](check_sixth_fan.txt). It does not independently replay the native extension proofs. The first two stages together leave only the case treated by the simultaneous choice.
