// Exhaust independent six-port crossing graphs by the two three-edge footprints.
extern "C" int printf(const char*, ...);
extern "C" int atoi(const char*);
using Bits = unsigned long long;
Bits bit(int i) { return 1ULL<<i; }
int r, deg[64], xneed[32], yneed[32];
Bits adj[64]{};
long long visits, completed;
int forbidden=15, symmetry=1;
bool avoids(int start,int u,Bits seen,int d) {
    if(u==start) return !((d==3 && (forbidden&1)) || (d==7 && (forbidden&2)) ||
                          (d==15 && (forbidden&4)) || (d==31 && (forbidden&8)));
    if(d>=31) return true;
    Bits avail=adj[u]&~seen;
    while(avail) {
        int v=__builtin_ctzll(avail);avail&=avail-1;
        if(!avoids(start,v,seen|bit(v),d+1)) return false;
    }
    return true;
}
void add(int a,int b) { adj[a]|=bit(b);adj[b]|=bit(a);deg[a]++;deg[b]++; }
void del(int a,int b) { adj[a]^=bit(b);adj[b]^=bit(a);deg[a]--;deg[b]--; }
int feet[4][6]={{0,1,1,2,0,2},{0,1,1,2,2,3},{0,1,1,2,3,4},{0,1,2,3,4,5}};
int span[4]={3,4,5,6};
int start_y,start_x, ax[48][6], ay[48][64], nx,ny;
Bits rowmask[32];
int autom(int shape,int maps[48][6]) {
    int s=span[shape],p[6]={0,1,2,3,4,5}, count=0;
    do {
        bool ok=true;
        for(int i=0;i<6;i+=2) {
            int t=(1<<p[feet[shape][i]])|(1<<p[feet[shape][i+1]]);
            bool found=false;
            for(int j=0;j<6;j+=2) found |= t==((1<<feet[shape][j])|(1<<feet[shape][j+1]));
            ok &= found;
        }
        if(ok) {for(int j=0;j<s;j++)maps[count][j]=p[j];count++;}
        int i=s-2;while(i>=0 && p[i]>p[i+1])i--;
        if(i<0)break;
        int j=s-1;while(p[j]<p[i])j--;
        int t=p[i];p[i]=p[j];p[j]=t;
        for(int l=i+1,h=s-1;l<h;l++,h--) {t=p[l];p[l]=p[h];p[h]=t;}
    }while(true);
    return count;
}
bool canonical(int row){
    if(row>start_x && rowmask[row]>rowmask[row-1])return false;
    if(row<start_x) for(int k=0;k<nx;k++){
        bool valid=true;
        for(int i=0;i<=row;i++)valid &= ax[k][i]<=row;
        if(!valid)continue;
        for(int i=0;i<=row;i++) {
            Bits a=rowmask[i],b=rowmask[ax[k][i]];
            if(a!=b){if(b>a)return false;break;}
        }
    }
    int off=r-start_y;
    for(int k=0;k<ny;k++) for(int i=0;i<=row;i++){
        int part=rowmask[i]>>off, tr=ay[k][part];
        if(part!=tr){if(tr>part)return false;break;}
    }
    return true;
}
void extend(int row,int next,int pending){
    visits++;
    if(!pending) {
        if(symmetry && !canonical(row))return;
        for(int j=0;j<r;j++)if(yneed[j]>r-row-1)return;
        if (++row==r) {completed++;return;}
        pending=xneed[row];
        next=0;
    }
    int avail=0;for(int j=next;j<r;j++)if(yneed[j])avail++;
    if(avail<pending) return;
    for(int j=next;j<r;j++) {
        int b=r+j;
        if(!yneed[j])continue;
        // Unused vertices with no footprint are indistinguishable until their first cross edge.
        if(symmetry && j>start_y && yneed[j]==3 && yneed[j-1]==3) continue;
        if(!avoids(b,row,bit(row),0))continue;
        add(row,b); yneed[j]--;rowmask[row]|=bit(r-1-j);
        extend(row,j+1,pending-1);
        yneed[j]++; del(row,b);rowmask[row]^=bit(r-1-j);
    }
}
int main(int argc,char**argv){
    r=argc>1? atoi(argv[1]):4;
    if(argc>2) forbidden=atoi(argv[2]);
    if(argc>3) symmetry=atoi(argv[3]);
    if(r<3 || r>24)return 1;
    long long all=0;
    for(int f=0;f<4;f++) for(int g=f;g<4;g++) {
        if(span[f]>r ||span[g]>r)continue;
        for(int i=0;i<3;i++) {
            add(feet[f][2*i],2*r+i);add(feet[f][2*i+1],2*r+i);
            add(r+feet[g][2*i],2*r+3+i);add(r+feet[g][2*i+1],2*r+3+i);
        }
        for(int i=0;i<r;i++){
            xneed[i]=3-deg[i];
            yneed[i]=3-deg[r+i];
        }
        visits=0;completed=0;start_y=span[g];start_x=span[f];
        nx=autom(f,ax);
        int py[48][6];ny=autom(g,py);
        for(int p=0;p<ny;p++) for(int s=0;s<(1<<start_y);s++){
            int out=0;
            for(int i=0;i<start_y;i++) if(s&(1<<(start_y-1-i))) out|=1<<(start_y-1-py[p][i]);
            ay[p][s]=out;
        }
        extend(0,0,xneed[0]);
        printf("m %d feet %d,%d visits %lld completed %lld\n",r+3,f,g,visits,completed);
        all+=completed;
        for(int i=0;i<3;i++) {
            del(feet[f][2*i],2*r+i);del(feet[f][2*i+1],2*r+i);
            del(r+feet[g][2*i],2*r+3+i);del(r+feet[g][2*i+1],2*r+3+i);
        }
    }
    printf("total admissions %lld\n",all);
}
