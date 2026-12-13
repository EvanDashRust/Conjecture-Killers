bool multig(const Family& x) {
    auto [a,c,b,d,z,L] = x[0];
    if(L==0) return true;
    int flip[5]={};
    for (int j=0; j<5; ++j) for (int i=1; i<4; ++i)
        if (x[i][j]!=x[0][j]) flip[j] |= 1<<(i-1);
    static const int tau[4]={7,1,2,4};
    for(int p=0;p<15;p++)for(int g=0;g<8;g++){
        if (!p&&!g) continue;
        int d=0;
        for(int i=0;i<4;i++)d+=dot(p,x[0][i])^dot(g,flip[i]);
        int w=0;
        for(int i=0;i<4;i++)w+=dot(p,z)^dot(p,L)*(i==0)^dot(g,flip[4]^tau[i]);
        if (p==0 && w==0)continue;
        d+=wt(p)%2+(w==1||w==2);
        if(d<=1) return false;
        if (d==2 && (dot(p,b)^dot(g,flip[2])) && (dot(p,x[0][3])^dot(g,flip[3])))return false;
    }
    return true;
}
