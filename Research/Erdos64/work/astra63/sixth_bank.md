# One possible minimum at row five, and its forced eight-site configuration

1 January 2027 UTC. Computer-assisted reduction followed by a direct proof. Use the [radius-six setup and six-site exclusion](sixth_ranks.md). In a finite simple graph G with a center o of eccentricity at most six, with all other degrees at least three and no simple cycle of length 4, 8, 16, 32 or 64, write height for six minus distance to o.

## 1. Result

If there is a five-site path at height zero then the following actual configuration occurs. Letters on the same line denote distinct sites.

* At height zero use \(a,b,c,d,e\), with path \(abcde\) and edge ce.
* At height one use \(A,B,C\) with lower neighbors including, respectively, \(\{a,d\},\{b,c\},\{a,e\}\).
* These are **all** incidences at the five zero sites. In particular c has degree four, the other four have degree three. On these eight sites c lies in two edge-disjoint triangles. The three height-one sites have disjoint ascending paths of length four to one common height-five site, meeting only there.

In particular a sphere all of whose sites have degree at most three has no five-site path in this setting. With unrestricted degrees we have **not** excluded the displayed configuration, nor may row four assume the entire fifth row closed.

## 2. Joining the two searches

Use the radial-tree encoding and representative ordering of [Vivian 691](https://github.com/EvanDashRust/Conjecture-Killers/blob/c25c5771/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-691.md). At each height list the ancestors of the ordered five leaves, renamed by first appearance starting at zero. The key concatenates the six resulting five-character strings and takes the lesser orientation. The 1,505 ordered seeds give 815 reversal classes. There are **two different uses** of a refusal.

1. [Vivian 692 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/fd67f5d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-692.md#3-separate-radius-six-certificate-progress) starts without a rank assumption, then uses frozen lists of already excluded keys. Its six successful groups of 662, 112, 24, 10, 2 and 1 rule out those keys on **any** realized five-site path with any coherent ascending parents. The [separate roster and index audit](check_sixth_bank.py) reads that commit's six logs by object name, regenerates the ordered seeds by explicit old simple paths, and verifies every successful representative index, normalized key and group count. It does not repeat all six of her proof searches.
2. In a putative realization choose a path with coherent parent choices of **least actual key**. The four possibilities after the preceding exclusions, in increasing order, are

| index | height 1 through 4, each | height 5 | height 6 |
|---:|---|---|---|
| 402 | 01102 | 00000 | 00000 |
| 399 | 01120 | 00000 | 00000 |
| 272 | 01123 | 01100 | 00000 |
| 50 | 01234 | 00010 | 00000 |

The [new search](sixth_bank.cpp) uses either a key already ruled out by the first step, or a key strictly below the proposed minimum, on any represented five-path with real ascending choices. An already excluded key can be larger. Both refusals are sound at this minimum. The recursive proofs for 399, 50 and 272 use 8, 1,141 and 30,318 nodes respectively with schedule 0. Thus 402 is the only possible minimum. **Other paths in the same graph could still have any of the four types.** We use only that weaker fact on other paths.

## 3. Forcing the component

Write \(a,b,c,d,e\) in the orientation giving 402, with parents \(A,B,B,A,C\). Keep the represented ascents of \(A,B,C\) in every test. At any new parent we may complete a coherent assignment by going up to the old tree or the root. A useful observation from the table is this. In any five-path on which sites two and three have the same parent and the fourth has a different one, the first parent must repeat at position four or five, **unless** it is the forward 272 pattern. In that pattern the common height-five ancestor at positions two and three differs from that of four and five. This observation includes the reverse orientations, since among the four types the only other possible placement of the adjacent equal pair is at positions three and four.

An end of a five-path cannot have a zero neighbor outside the path by [row six](sixth_ranks.md). At a, a chord to c or e gives a square through A,d, and a chord to d gives a square along the path. The additional neighbor must therefore be a parent. It cannot be B since a,c would then share B and b. For any unused parent in place of A the observation excludes 272 since b,c,d,e already share a height-five ancestor. Thus the new parent is C. There are no other choices and a is cubic.

Consider e. A chord to a or b gives a square. Its parent alternatives cannot include A, since a,e would share A,C, or B, since c,e would share d,B. If it had a fresh parent, choose C at a and that parent at e. This violates the observation since a,b,c,d share a height-five ancestor and the first parent is different from both of the last two. Thus e needs the chord to c, and is cubic. Apply the same argument to d on the path \(a,b,c,e,d\) with parents \(C,B,B,C,A\). Its chord to c is already present and d is cubic.

Neither b nor c can have another parent. Keep A at both a and d. If either b or c alone changes, the pattern cannot be 50. Neither middle adjacent pair now agrees, unless c uses A, which would make a square with a and b. At b a further zero neighbor f off the path would give \(f,b,c,d,e\). No parent of f is A, B or C, since via b it has distance two to a and c and a has both A and C. This violates the observation, using the old height-five ancestor of b,c,d,e. Thus b is cubic.

It remains to exclude a further zero neighbor f of c. It is off the path. It cannot see any of \(A,B,C\) by the two-edge routes via c to d, b and e. It has no further zero neighbor g. Indeed g would be outside the five sites by their proved degrees. On \(a,b,c,f,g\) choose a parent at each of f and g. Use first A then C at a, keeping all other choices fixed. The observation applies both times, and 272 is impossible since a,b,c share the height-five ancestor. Since f's parent is neither A nor C, the single chosen parent at g would have to be both.

Now f needs at least two different height-one parents. In fact even one such parent Y is impossible. Give Y an ascent in the same parent tree as A and C. The tree distance between A and C is eight. At least one of A and C, say X, has tree distance from Y equal to eight or ten. This follows since at least one common ancestor with Y is at height five or six. The inside paths from c to X realize every length two through seven, verified also by [the eight-site enumeration](check_sixth_bank.txt). Explicitly for A they can be taken as
\[
 cdA,\ cbaA,\ ceCaA,\ cdeCaA,\ cbaCedA,\ cBbaCedA.
\]
For C interchange A,C and d,e. Take length six if the tree distance is eight, and four if it is ten. The interior of the Y,X tree path has height at least two. This path, the edges cf and fY, and the selected inside path give a literal 16-cycle. This contradiction completes the degree proof.

## 4. Computation and limits

[The program](sixth_bank.cpp) adapts [Vivian's native solver](https://github.com/EvanDashRust/Conjecture-Killers/blob/c25c5771/Research/Erdos64/Vivian_Campaign_2026-12-25/check_pass_691.cpp), retaining all six levels. It uses a separate full enumeration of parent choices for the four-key comparison. At a height every different current site chooses one parent, so leaves already meeting cannot split later. The ordinary refusal checks and the valley-extension lemma are those of [row six](sixth_ranks.md). A limited initial DFS can influence the choice of a deficient site, or detect that every option has already been explicitly refused. Otherwise the chosen site is queried again without that preview cap. Every actual surviving option recurses. Reaching a guard aborts that attempt.

Compile with a C++20 compiler, then run with the variable set. For example in PowerShell, from a directory containing the executable and proof files,

~~~powershell
$env:VISE_BANK5 = '1'
.\sixth_bank.exe 5 2 22000000000 0 399 50
.\sixth_bank.exe 5 1 22000000000 0 272
python -B check_sixth_bank.py
~~~

[Raw records](sixth_bank.txt) use Zig as C++ driver with optimization and native CPU target. The second job also tested 402 and returned incomplete because 402 did not close; its independent 272 task completed. For each PASS the fields are index, variant, nodes, old-path visits, lower or already excluded key refusals, maximum depth and maximum order. Every PASS requires one more node than installed children and no abort on that seed. Scheduling may change the order of the records. The last checker requires the named Git object from Vivian's main history, and checks counts and local spectra rather than replaying either recursive search. Other incomplete exploratory JavaScript and C++ variants are not counted.

The individual open 402 case remains. For a contradiction there one must prohibit **all** realizations of the indicated configuration or use a new selection argument. In particular the mere occurrence of a path with key 399 alongside one with key 402 is not a refusal under the minimum rule.
