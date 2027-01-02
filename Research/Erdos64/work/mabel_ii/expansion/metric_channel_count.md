# Few separated links between distinct pairs of intervals

2 January 2027 UTC. This lemma is for the actual edge-loss test of [the price argument](metric_price_power.md#2-the-initial-domain). It improves a quadratic count of possible pairs of bins. It uses a finite ordered matching test, and counts repeated symbols in a word by bisection. The idea of combining two disjoint ordered patterns was motivated by [Wang, Yang, Yu and Zheng, §3](https://arxiv.org/pdf/2607.01738#page=6). Their Hamiltonian cycle conclusion is not an input. Here both ends of the path must stay fixed, the links can have open vertices and every change must save strictly.

## 1. Statement

Let P be a simple path. Suppose no shorter simple path with the same ends can be made by dropping fewer than g old undirected edges. One may use a restricted graph containing the path and all the links considered. In a two-contact test all new interiors stay inside the test. Partition an interval of P into b disjoint consecutive bins of diameter at most \(g/50\). Suppose \(\mathcal E\) is a set of actual links, each a path otherwise off P of length at most s, such that

* distinct links have disjoint interiors and **all** tips are mutually separated in P coordinates by more than \(10s\),
* each joins two different bins and at most one is taken per unordered bin pair.

For every fixed \(\epsilon>0\),
\[
                            |\mathcal E|=O_\epsilon(b^{3/2+\epsilon}).       \tag{1}
\]
One may take a fixed power of \(1+\ln b\) in place of \(b^\epsilon\). A family admitting only separate realizations of the links is not assumed to satisfy this.

## 2. Two ordered tests

On a cut of the bin list, call the bins to its left rows and the ones to its right columns. Use only crossing links. Select two different rows and some columns adjacent to both, using the simple bipartite graph of these links. Give each such column one record for this row pair.

For a selection of links with **two** tips in each of the used bins, number their tips in P order from zero. Keep both outer tails and the P intervals joining positions \(1,2\), \(3,4\), and so on, omitting precisely the within-bin gaps. Follow the new links beginning at position 0, alternating with the retained pairs. A list visiting each position once and ending at the last is a single path. With at most eight bins its loss of old edges is at most \(8g/50<g\). Its strict saving follows from the gap between any two tips and the number of links equaling the number of used bins. Every such successful pattern is therefore forbidden.

Suppose for one row pair and at least two columns, the orders of the column contacts along the two rows are each monotone in column index. Encode increasing by 1 and decreasing by 0. Suppose additionally the order at each column of its two links to these rows is constant, using 1 if the first row occurs first. Write the three bits in that order. For any two columns the four-link tracing just described succeeds except for
\[
                                111,\quad000,\quad010,\quad100.     \tag{2}
\]
This is checked by listing the four row tips in the specified orders, then the four column tips with their specified row orders. Start at 0, move along a link to its equal row-column entry in the other half, then along an old pair. The same operation checks the following larger table.

Consider **two disjoint row pairs** of the same type in (2) with their four rows and four chosen columns in P order numbered 0 to 3 separately. The pair containing row 0 uses the two rows in the heading below, the other pair the remaining two. Each entry gives the two column indices to use for the first pair, assigning the other two columns to the second. In parentheses we give the full visit list using single hexadecimal digits 0 through f for positions 0 through 15.

| Type | 01 | 02 | 03 |
|---|---|---|---|
| 111 | 13 (0a965cb21ed7843f) | 03 (087de12a943cb65f) | 02 (087de34bc12a965f) |
| 000 | 02 (0de65bc219a7834f) | 01 (0bc7856ed34a912f) | 12 (0de439a7856cb12f) |
| 010 | 01 (0bc65de78219a34f) | 02 (0de7843bc56a912f) | 01 (0bc43de5687a912f) |
| 100 | 01 (09a21bc7834de65f) | 02 (09a7856ed12bc43f) | 12 (0bc6587a921de43f) |

All twelve selections are successful. Thus ordering across two disjoint pairs is useful even when each individual rectangle gives an extra component.

## 3. Counting the records

Fix a matching of the rows into pairs, allowing some rows to stay unmatched. Each column gives a set of symbols consisting of the matched pairs both of whose rows are its neighbors. There cannot be
\[
                             H=32\,(3^{1024}+1)
\]
successive disjoint blocks of columns each containing the same five distinct symbols. A block contains a symbol if at least one column in that block has it. Indeed select one such column for each symbol in each block, allowing different choices. Pass to at least \(3^{1024}+1\) blocks with a common vector of five third bits. For each of the ten rows the corresponding selected columns have distinct tips. Thin in turn to keep their order monotone across blocks. If a list of distinct entries has length above \(h^2\), increasing and decreasing subsequence lengths ending at each entry cannot both stay at most h, since their ordered pairs are distinct. After ten thinnings at least four blocks remain. Pass to four. Each of the five symbols has one of the four types (2) or already gives a forbidden four-link trace. Two now have the same type, and the table chooses one column per block from the indicated symbol, again impossible. No claim of simultaneous use of five symbols in the same column is needed.

For h positive, a sequence of c sets on l letters with no such h disjoint blocks for the same five letters has summed cardinality
\[
                        O_h((l+c)(1+\log_2(2c))^{h-1}).
\]
For \(h=1\) even each individual set has size at most four. For \(h>1\) bisect into two consecutive halves and charge letters appearing on both sides. On either half the restriction to these letters avoids the test at \(h-1\), since the whole other half would add a block. Apply induction in h for these charges. Continue bisecting the remaining letters on each side separately, so that the surviving alphabets are disjoint. At each depth all the alphabet sizes and sequence lengths together are at most \(l+c\), paying for both copies of the common letters with a factor two. The logarithmic depth and the trivial singleton bound give the estimate. This elementary counting argument also covers empty columns.

Partition the unordered row pairs into at most twice the number of rows many matchings, by greedy coloring, since a pair conflicts with fewer than twice that many others. In a split of b bins let \(d_j\) be the number of rows linked to column j. Applying the estimate at h=H gives
\[
                 \sum_j\binom{d_j}{2}=O(b^2\log^{H-1}(2b)).
\]
By Cauchy-Schwarz the number of links across this cut is \(O(b^{3/2}\log^{H}(2b))\). Bisect the b bins recursively and count every link at the first separating split. At depth i with nontrivial parts the sum of the \(3/2\) powers of their sizes is \(O(2^{-i/2}b^{3/2})\). Summing proves (1).

The constants are intentionally not optimized. The [deterministic checks](metric_channel_check.py) and [receipt](metric_channel_check.txt) verify both physical tables, the failure of relying on a single rectangle, and the record recursion on smaller alphabets.
