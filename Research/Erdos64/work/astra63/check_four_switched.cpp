// Finite local linear algebra for a switched cut with four high branches.
// Optimized C++20, no external dependencies. Assertions use explicit failures.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <utility>
#include <vector>

using namespace std;
using big = long long;
[[noreturn]] void fail(const char *code) {
  printf("Unexpected survivor: %s\n", code);
  exit(1);
}

constexpr int Q = 16, U = 1 << Q;
constexpr int triangle[4] = {0, 3, 5, 6};
constexpr int automorphism[4] = {0, 2, 3, 1};
int type[4], K[16], local[4][16], miss[4][64];
int rank2[U], origin[U], ann[U], plane[16];
vector<int> small[4];
big count_types, count_G, count_sum, count_triples, count_alpha;
big count_planes, count_vertices, count_edges, count_checks;

int bit(int x, int i) { return x >> (6 * i) & 63; }
bool edge(int x) { return popcount((unsigned)x) == 2; }
int dot(int x, int y) { return popcount((unsigned)(x & y)) & 1; }
int project(int i, int x) {
  int a = x & 3, b = x >> 2;
  switch (i) {
  case 0:
    return a;
  case 1:
    return b;
  case 2:
    return a ^ b;
  default:
    return a ^ automorphism[b];
  }
}
int minimum(int x, int mask = 65535) {
  int result = x;
  for (int j = 1; j < 16; j++)
    if (mask >> j & 1)
      result = min(result, x ^ K[j]);
  return result;
}
void geometry() {
  for (int i = 1; i < 16; i++)
    for (int x = 0; x < 16; x++)
      if (!dot(i, x))
        plane[i] |= 1 << x;
  for (int subset = 0; subset < U; subset++) {
    // Count the annihilators of the translated differences: the
    // linear rank is 4-log2 of this number, including the zero form.
    int s = subset ? countr_zero((unsigned)subset) : 0;
    origin[subset] = s;
    int n = 1;
    for (int f = 1; f < 16; f++) {
      int inside = dot(f, s) ? (65535 ^ plane[f]) : plane[f];
      if ((inside & subset) == subset) {
        n++;
        ann[subset] = f;
      }
    }
    if (!has_single_bit((unsigned)n))
      fail("affine dimension");
    rank2[subset] = 4 - countr_zero((unsigned)n);
  }
}
struct Missing {
  int two, three, four;
};
Missing losses(int z) {
  int a = miss[0][bit(z, 0)], b = miss[1][bit(z, 1)];
  int c = miss[2][bit(z, 2)], d = miss[3][bit(z, 3)];
  return {(a & b) | (c & d) | ((a | b) & (c | d)),
          ((a & b) & (c | d)) | ((c & d) & (a | b)), a & b & c & d};
}
bool good(int z) { return !losses(z).three; }
void setup() {
  ++count_types;
  fill(K, K + 16, 0);
  for (int i = 0; i < 4; i++) {
    int l = 0;
    if (type[i]) {
      int a = 0, b = 0;
      for (int c = 1; c < 16; c++)
        if (!project(i, c)) {
          if (!a)
            a = c;
          else if (!b)
            b = c;
        }
      while (l < 16 && (dot(a, l) + 2 * dot(b, l) != type[i]))
        ++l;
      if (l == 16)
        fail("functional");
    }
    for (int c = 0; c < 16; c++) {
      local[i][c] = triangle[project(i, c)] ^ (dot(l, c) ? 15 : 0);
      K[c] |= local[i][c] << (6 * i);
    }
    small[i].clear();
    for (int x = 0; x < 64; x++) {
      int m = 0;
      for (int c = 0; c < 16; c++)
        if (!edge(x ^ local[i][c]))
          m |= 1 << c;
      miss[i][x] = m;
      if ((x & 32) || (!type[i] && (x & 8)) || (popcount((unsigned)x) % 2))
        continue;
      small[i].push_back(x << (6 * i));
    }
  }
}

void exterior_test() {
  // An outside pair yields its actual mask. Three or more outside
  // symbols yield the all-missing mask independently of inner bits.
  vector<int> opts[4], bigs[4];
  for (int i = 0; i < 4; i++) {
    set<int> vals = {65535}, large = {65535};
    for (int x = 0; x < 64; x++) {
      if ((!type[i] && (x & 8)) || popcount((unsigned)x) % 2)
        continue;
      vals.insert(miss[i][x]);
      if ((x & 48) == 48)
        large.insert(miss[i][x]);
    }
    opts[i].assign(vals.begin(), vals.end());
    bigs[i].assign(large.begin(), large.end());
  }
  for (int i = 0; i < 4; i++) {
    for (int a : bigs[i])
      for (int b : opts[(i + 1) % 4])
        for (int c : opts[(i + 2) % 4]) {
          if (a & b & c)
            continue;
          int val = (a & b) | (a & c) | (b & c);
          for (int d : opts[(i + 3) % 4])
            if (!(val & d))
              fail("two exterior symbols");
        }
  }
}
vector<int> good_labels() {
  vector<int> G;
  for (int a : small[0])
    for (int b : small[1])
      for (int c : small[2])
        for (int d : small[3]) {
          int x = a | b | c | d;
          if (good(x) && x == minimum(x))
            G.push_back(x);
        }
  count_G += G.size();
  return G;
}
void triangle_test(const vector<int> &G) {
  for (int x : G)
    for (int y : G)
      if (x < y) {
        int z = minimum(x ^ y);
        if (z <= y || !good(z))
          continue;
        count_triples++;
        for (int w : G) {
          ++count_checks;
          int a = x ^ w;
          if (!losses(a).four && good(y ^ a) && good(z ^ a))
            fail("translated line");
        }
      }
}
set<pair<int, int>> extensions(const vector<int> &G) {
  set<pair<int, int>> ans;
  for (int x : G)
    for (int y : G)
      if (x <= y) {
        int extra = 0;
        for (int i = 0; i < 4; i++)
          if (bit(x & y, i) & 16)
            extra |= 1 << (6 * i);
        for (int sub = extra;; sub = (sub - 1) & extra) {
          count_sum++;
          int a = x ^ y ^ (48 * sub);
          auto z = losses(a);
          if (!z.four) {
            ++count_alpha;
            if (rank2[z.two] <= 2)
              fail("affine plane");
            if (rank2[z.two] == 3) {
              int f = ann[z.two];
              a ^= K[origin[z.two]];
              a = minimum(a, plane[f]);
              if (losses(a).two & ~plane[f])
                fail("sheet normalization");
              ans.emplace(a, f);
            }
          }
          if (!sub)
            break;
        }
      }
  return ans;
}
struct Partition {
  vector<int> p;
  explicit Partition(int n) : p(n) {
    for (int i = 0; i < n; i++)
      p[i] = i;
  }
  int root(int i) { return i == p[i] ? i : (p[i] = root(p[i])); }
  void add(int i, int j) { p[root(i)] = root(j); }
};
void sheet_test(const vector<int> &G, int a, int f) {
  ++count_planes;
  int C = plane[f];
  int t = countr_zero((unsigned)(65535 ^ C));
  set<int> labels;
  for (int x : G) {
    int flex = 0;
    for (int i = 0; i < 4; i++)
      if ((bit(a, i) & 48) == 48 && (bit(x, i) & 16))
        flex |= 1 << (6 * i);
    for (int sub = flex;; sub = (sub - 1) & flex) {
      int y = x ^ (48 * sub);
      if (good(y ^ a)) {
        labels.insert(minimum(y, C));
        labels.insert(minimum(y ^ K[t], C));
      }
      if (!sub)
        break;
    }
  }
  vector<int> R(labels.begin(), labels.end());
  int n = R.size();
  count_vertices += n;
  Partition L(n);
  auto pure = [&](int x) {
    for (int b = 0; b < 16; b++)
      if (C >> b & 1) {
        int y = x ^ K[b];
        // Every word is even in each block. Two total ones form
        // a single edge on just one block.
        if (edge(y))
          return true;
      }
    return false;
  };
  for (int i = 0; i < n; i++)
    for (int j = 0; j < i; j++) {
      int y = R[i] ^ R[j];
      if ((good(y) && !(losses(y ^ a).three & ~C)) || pure(y)) {
        L.add(i, j);
        ++count_edges;
      }
    }
  for (int i = 0; i < n; i++) {
    int dest = minimum(R[i] ^ a ^ K[t], C);
    int j = lower_bound(R.begin(), R.end(), dest) - R.begin();
    if (j >= n || R[j] != dest)
      fail("missing endpoint");
    if (L.root(i) == L.root(j))
      fail("sheet path");
  }
}
int main() {
  geometry();
  for (int code = 0; code < 256; code++) {
    for (int i = 0; i < 4; i++)
      type[i] = (code >> (2 * i)) & 3;
    setup();
    exterior_test();
    auto G = good_labels();
    triangle_test(G);
    for (auto [a, f] : extensions(G))
      sheet_test(G, a, f);
  }
  printf("Projection patterns %lld, good labels %lld\n", count_types, count_G);
  printf("Good lines %lld, extension tests %lld\n", count_triples,
         count_checks);
  printf("Sums %lld, weak %lld\n", count_sum, count_alpha);
  printf("Hyperplanes %lld, vertices %lld, edges %lld\n", count_planes,
         count_vertices, count_edges);
  printf("No local survivor\n");
}
