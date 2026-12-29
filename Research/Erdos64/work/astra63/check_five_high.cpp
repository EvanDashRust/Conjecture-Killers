// Local finite controls for five_high_two_free.md. Compile as C++20.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <set>
#include <vector>
using namespace std;
using word = uint64_t;

constexpr int n = 5;
int kind[n], im[n][64];
int tri[4] = {0, 3, 5, 6},
    cyc[3][4] = {{0, 1, 2, 3}, {0, 2, 3, 1}, {0, 3, 1, 2}};
int ls[3][4] = {{0, 3, 5, 6}, {0, 3, 9, 10}, {0, 3, 17, 18}};

word inps[n][128];

struct option {
  word miss, equal, smaller;
};
vector<option> opts[n];
int proj[n][64];
word planes[64];
static inline int dot(int x, int y) { return popcount((unsigned)(x & y)) & 1; }
int coordinates(int i, int j) { return (i >> (2 * j)) & 3; }
static inline word bit(int i) { return 1ULL << i; }
bool edge(int x) { return popcount((unsigned)x) == 2; }
// Stop at five since the tested sets must fit into a four-dimensional flat.
int rankOf(word x) {
  if (x == 0)
    return -1;
  int base = countr_zero(x);
  x &= x - 1;
  int row[6] = {};
  int rank = 0;
  while (x) {
    int p = countr_zero(x) ^ base;
    x &= x - 1;
    while (p) {
      int l = countr_zero((unsigned)p);
      if (row[l])
        p ^= row[l];
      else {
        row[l] = p;
        ++rank;
        break;
      }
    }
    if (rank == 5)
      break;
  }
  return rank;
}
// Local nonedge masks, with two possible extra symbols.
void compute_table(int i) {
  opts[i].clear();
  int in = kind[i];
  int alph = in + 2;
  for (int x = 0; x < 128; x++) {
    word m = 0;
    for (int c = 0; c < 64; c++)
      if (!edge(x ^ im[i][c]))
        m |= bit(c);
    inps[i][x] = m;
  }
  set<word> used;
  for (int x = 0; x < (1 << alph); x++)
    if (popcount((unsigned)x) % 2 == 0) {
      word miss = inps[i][x], equal = 0, smaller = 0;
      if (!used.insert(miss).second)
        continue;
      for (int c = 0; c < 64; c++) {
        word y = inps[i][x ^ im[i][c]];
        if (y < miss)
          smaller |= bit(c);
        if (y == miss)
          equal |= bit(c);
      }
      opts[i].push_back({miss, equal, smaller});
    }
  if (!used.contains(~word(0)))
    opts[i].push_back({~word(0), ~word(0), 0});
}
void setup(int i) {
  static map<array<int, 65>, vector<option>> tables;
  array<int, 65> key;
  copy(im[i], im[i] + 64, key.begin());
  key[64] = kind[i];
  auto found = tables.find(key);
  if (found != tables.end()) {
    opts[i] = found->second;
    return;
  }
  compute_table(i);
  tables[key] = opts[i];
}
int counts[8], ct;
long long totals[8][8] = {}, calls = 0;
int occurrences[65] = {};
vector<word> seen;
[[noreturn]] void fail(const char *s) {
  fprintf(stderr, "Unexpected survivor: %s\n", s);
  abort();
}
word tmp[5];
// Prefix stabilizer and masks hit by at least one, two, three and all blocks.
void find(int d, word group, word one, word two, word three, word all) {
  ++calls;
  if (d == 5) {
    if (!all) {
      int r = rankOf(three);
      if (r > 4)
        return;
      if (r < 4)
        fail("affine rank below four");
      ++counts[5];
      if (ct == 5)
        fail("five short projections");
      int v = countr_zero(three);
      word span = ~word(0);
      for (int f = 1; f < 64; f++)
        if (!(three & (dot(f, v) ? planes[f] : ~planes[f])))
          span &= planes[f];
      if (popcount(span) != 16)
        fail("invalid span");
      if (count(seen.begin(), seen.end(), span))
        fail("two orbits for same span");
      seen.push_back(span);
      for (int i = 0; i < 5; i++) {
        int m = popcount(tmp[i]);
        ++occurrences[m];
        if (kind[i] == 5 && m != 24)
          fail("five-symbol shift");
        if (kind[i] == 4 && m != 16 && m != 32)
          fail("four-symbol shift");
        if (kind[i] == 3 && m != 16)
          fail("triangle shift");
      }
      if (ct == 3) {
        bool gap = false;
        for (int c = 0; c < 64; c++)
          if (span >> c & 1) {
            int score = 0;
            for (int i = 0; i < 5; i++)
              score += kind[i] == 5 ? edge(im[i][c]) : im[i][c] == 0;
            if (score < 3)
              gap = true;
          }
        if (!gap)
          fail("whole shifted plane has three edges");
      }
    }
    return;
  }
  for (auto o : opts[d]) {
    if (o.smaller & group)
      continue;
    word m = three | (two & o.miss);
    if (popcount(m) > 16)
      continue;
    if (d < 4 && popcount(m) >= 6 && rankOf(m) > 4)
      continue;
    tmp[d] = o.miss;
    find(d + 1, group & o.equal, one | o.miss, two | (one & o.miss), m,
         all & o.miss);
  }
}
void test() {
  seen.clear();
  memset(counts, 0, sizeof(counts));
  find(0, ~word(0), 0, 0, 0, ~word(0));
  for (int j = 0; j <= 5; j++)
    if (counts[j]) {
      totals[ct][j]++;
      totals[ct][6] += counts[j];
    }
  totals[ct][7]++;
}

// Complete T/Q quotient maps with one linear extension per distinct
// restriction.
void runs(int upto = 0) {
  int start = 0;
  while (start < n && kind[start] == 5)
    ++start;
  if (upto < start)
    upto = start;
  if (upto == n) {
    test();
    return;
  }
  int i = upto;
  vector<int> forms;
  for (int l = 0; l < 64; l++) {
    bool fresh = true;
    for (int f : forms) {
      bool same = true;
      for (int c = 1; c < 64; c++)
        if (!proj[i][c] && dot(c, l ^ f)) {
          same = false;
          break;
        }
      if (same) {
        fresh = false;
        break;
      }
    }
    if (fresh)
      forms.push_back(l);
  }
  if (forms.size() != 16)
    abort();
  for (int l : forms) {
    kind[i] = l ? 4 : 3;
    for (int c = 0; c < 64; c++)
      im[i][c] = tri[proj[i][c]] ^ (dot(c, l) ? 15 : 0);
    setup(i);
    runs(i + 1);
  }
}
// Three choices of the number of T/Q projections.
void do5() {
  ct = 5;
  for (int i = 0; i < n; i++)
    kind[i] = 3;
  for (int c = 0; c < 64; c++) {
    int x = c & 3, y = c >> 2 & 3, z = c >> 4 & 3;
    proj[0][c] = x;
    proj[1][c] = y;
    proj[2][c] = z;
    proj[3][c] = x ^ y ^ z;
    proj[4][c] = x ^ cyc[1][y] ^ cyc[2][z];
  }
  runs();
}
void do3() {
  ct = 3;
  kind[0] = kind[1] = 5;
  kind[2] = 3;
  for (int c = 0; c < 64; c++)
    for (int i = 0; i < 3; i++)
      proj[i + 2][c] = coordinates(c, i);
  for (int l = 0; l < 8; l++) {
    for (int c = 0; c < 64; c++) {
      int x = 0, y = 0;
      for (int i = 0; i < 3; i++) {
        int u = coordinates(c, i);
        x ^= ls[i][u];
        y ^= ls[i][cyc[(l / 4) ? 2 : 1][u]];
        if (i == l % 4)
          y ^= ls[i][u] ^ ls[i][cyc[(l / 4) ? 2 : 1][u]];
      }
      im[0][c] = x;
      im[1][c] = y;
    }
    for (int i = 0; i < 2; i++)
      setup(i);
    runs();
  }
}
void do2() {
  ct = 2;
  kind[0] = kind[1] = kind[2] = 5;
  kind[3] = 3;
  for (int c = 0; c < 64; c++)
    for (int i = 0; i < 2; i++)
      proj[i + 3][c] = coordinates(c, i);
  for (int flip : {1, 2})
    for (int l = 0; l < 729; l++) {
      int u[3], v[3], m = l;
      for (int i = 0; i < 3; i++) {
        u[i] = 1 + m % 3;
        m /= 3;
        v[i] = 1 + m % 3;
        m /= 3;
      }
      bool ok = true;
      for (int c = 0; c < 64; c++) {
        int x = c & 3, y = c >> 2 & 3, z = c >> 4 & 3;
        int n = (x != 0) + (y != 0);
        for (int i = 0; i < 3; i++) {
          int a = tri[cyc[i][x] ^ cyc[flip * i % 3][y] ^ z] ^
                  ((x && x != u[i]) ? 15 : 0) ^ ((y && y != v[i]) ? 23 : 0);
          im[i][c] = a;
          n += edge(a);
        }
        if (c && n < 3)
          ok = false;
      }
      if (ok) {
        for (int i = 0; i < 3; i++)
          setup(i);
        runs();
      }
    }
}
int main() {
  for (int x = 0; x < 64; x++)
    for (int y = 0; y < 64; y++)
      if (!dot(x, y))
        planes[x] |= bit(y);
  do5();
  do2();
  do3();
  for (int i : {2, 3, 5})
    printf("T/Q %d: %lld kernels, %lld masks at rank four in %lld kernels\n", i,
           totals[i][7], totals[i][6], totals[i][5]);
  for (int i = 0; i < 65; i++)
    if (occurrences[i])
      printf("%d misses in %d blocks\n", i, occurrences[i]);
  printf("%lld search nodes, no survivor\n", calls);
}
