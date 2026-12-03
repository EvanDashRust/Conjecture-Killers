/* Extract connected, small, square- and octagon-free graphs with at most
   six degree-two terminals and no smaller degree, from McKay's catalog. */
int getchar(void);
int printf(const char *,...);
int puts(const char *);
static int n;
static unsigned near[16];

static int reaches8(int root, int vertex, unsigned visited, int length) {
  if (length == 7) return (near[root] >> vertex) & 1U;
  unsigned options = near[vertex] & ~visited & ~((1U << (root+1))-1U);
  for (; options; options &= options-1) {
    int w = __builtin_ctz(options);
    if (reaches8(root,w,visited | (1U<<w),length+1)) return 1;
  }
  return 0;
}

int main(void) {
  char s[100];
  while (1) {
    int pos=0,c;
    while ((c=getchar())>=0 && c!='\n') if (c!='\r' && pos+1<(int)sizeof(s)) s[pos++]=c;
    if (!pos && c<0) break;
    s[pos]=0;
    n = (unsigned char)s[0]-63;
    if (n < 3 || n > 15) continue;
    for (int i=0;i<16;++i) near[i]=0;
    int bit=0;
    for (int i=1;i<n;++i) for (int j=0;j<i;++j,++bit)
      if ((s[1+bit/6]-63) & (32>>(bit%6))) {
        near[i] |= 1U<<j;
        near[j] |= 1U<<i;
      }
    int good=1, ports=0;
    for (int i=0;i<n && good;++i) {
      int deg=__builtin_popcount(near[i]);
      if (deg<2) good=0;
      if (deg==2) ++ports;
      for (int j=0;j<i && good;++j) {
        unsigned common=near[i]&near[j];
        if (common & (common-1)) good=0;
      }
    }
    if (!good || ports>6) continue;
    for (int i=0;i+7<n && good;++i) if (reaches8(i,i,1U<<i,0)) good=0;
    if (good) printf("%d %s\n",ports,s);
  }
  return 0;
}
