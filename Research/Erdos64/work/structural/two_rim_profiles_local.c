
static int mag(int x) { return x<0?-x:x; }
static int power(int x) { return x>0 && !(x&(x-1)); }
__declspec(dllexport) int first(const int *d,int span,int far) {
 int p[160]; for(int i=0;i<6+span;++i)p[i]=6*(i/6)+d[i%6];
 for(int h=1;h<=span;++h)for(int i=0;i<6;++i){
  int l=i+h;
  if((!far || !((i-l)&1)) && power(2+h+mag(p[l]-p[i])))return h;
  for(int j=i+1;j<l-1;++j)for(int k=j+1;k<l;++k){
   if(far && (((i&1)+(j&1)+(k&1)+(l&1))!=2 || ((i-j)&1)==0))continue;
   int u=mag(p[i]-p[j])+mag(p[k]-p[l]);
   int v=mag(p[i]-p[k])+mag(p[j]-p[l]);
   int w=mag(p[i]-p[l])+mag(p[j]-p[k]);
   int z=(v<w?v:w);
   if(z<u && power(4+j-i+l-k+z)) return h;
  }
 }
 return 0;
}
