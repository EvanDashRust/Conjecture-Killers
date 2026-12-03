/* Exact finite rotation-period-six search. Input circumference is at most 156. */
typedef unsigned long long U;
static int mod(int x,int n){x%=n;return x<0?x+n:x;}
static int dy(int x){return x>=4&&!(x&(x-1));}
static int g=6,n,m,slope,ports[6],p[160],bad[6][6][160];
static U counts[7],miss;

static int compatible2(int a,int b){
    return dy(2+a+b)||dy(2+n-a+b)||dy(2+a+n-b)||dy(2+2*n-a-b);
}
/* Corners i,j,k,l in outer order have pairings encoded by 0→ij,kl or 2→il,jk.
   For each inner consecutive pairing check that its first pair is different. */
static int four(int i,int j,int k,int l){
    int c[4]={i,j,k,l},u[4]={p[i],p[j],p[k],p[l]};
    for(int z=1;z<4;++z){
        int y=z;
        while(y&&u[y]<u[y-1]){
            int t=u[y];u[y]=u[y-1];u[y-1]=t;
            t=c[y];c[y]=c[y-1];c[y-1]=t;--y;
        }
    }
    int a=j-i+l-k,b=u[1]-u[0]+u[3]-u[2];
    for(int x=0;x<=1;++x){
        int x0=c[x],x1=c[x+1], w=(x?n-b:b);
        int jpair=(x0==i||x0==j)==(x1==i||x1==j);
        int lpair=(x0==i||x0==l)==(x1==i||x1==l);
        if((!jpair&&dy(4+a+w))||(!lpair&&dy(4+n-a+w)))return 1;
    }
    return 0;
}

static void assign(int r,int occupied){
    ++counts[r];
    if(r==g){
        for(int i=0;i<n;++i)p[i]=mod(ports[i%g]+g*slope*(i/g),n);
        for(int i=0;i<g;++i)for(int l=i+3;l<n;++l)
          for(int j=i+1;j<l-1;++j)for(int k=j+1;k<l;++k)
            if(four(i,j,k,l))return;
        ++miss;return;
    }
    for(int y=0;y<n;++y){
        if(occupied>>(y%g)&1)continue;
        int ok=1;
        for(int i=0;i<r;++i)if(bad[i][r][mod(y-ports[i],n)]){ok=0;break;}
        if(ok){ports[r]=y;assign(r+1,occupied|(1<<(y%g)));}
    }
}

__declspec(dllexport) void audit(int period_order,int k,U *out){
    m=period_order;n=g*m;slope=k;miss=0;
    for(int i=0;i<=6;++i)counts[i]=0;
    for(int i=0;i<g;++i)for(int j=i;j<g;++j)for(int d=0;d<n;++d){
        bad[i][j][d]=0;
        for(int z=(i==j);z<m;++z){
            int a=j-i+g*z,b=mod(d+g*k*z,n);
            if(compatible2(a,b)){bad[i][j][d]=1;break;}
        }
    }
    if(!dy(n)&&!bad[0][0][0]){ports[0]=0;assign(1,1);}
    for(int i=0;i<=6;++i)out[i]=counts[i];out[7]=miss;
}

__declspec(dllexport) void audit_period(int period,int order,int k,U *out){
    g=period;audit(order,k,out);g=6;
}
