#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
using namespace std; using i64=long long;
static const int Q=169;
static inline i64 egcd(i64 a,i64 b,i64&x,i64&y){i64 orr=a,r=b,os=1,s=0,ot=0,t=1;while(r){i64 q=orr/r;orr-=q*r;swap(orr,r);os-=q*s;swap(os,s);ot-=q*t;swap(ot,t);}if(orr<0){orr=-orr;os=-os;ot=-ot;}x=os;y=ot;return orr;}
bool row_hnf_eq(array<array<int,3>,3>&H){
  vector<array<i64,3>> M;
  for(int i=0;i<3;i++){array<i64,3>r;for(int j=0;j<3;j++)r[j]=H[i][j];M.push_back(r);}
  for(int i=0;i<3;i++){array<i64,3>r{};r[i]=Q;M.push_back(r);}
  int r=0;int m=M.size();
  for(int j=0;j<3;j++){
    if(r>=m)break; int i=r; while(i<m&&M[i][j]==0)i++; if(i==m)continue;
    swap(M[r],M[i]);
    for(int ii=r+1;ii<m;ii++){ if(M[ii][j]==0)continue; i64 a=M[r][j],b=M[ii][j]; if(a==0){swap(M[r],M[ii]);continue;} i64 s,t; i64 g=egcd(a,b,s,t); auto o1=M[r],o2=M[ii]; for(int k=0;k<3;k++){M[r][k]=s*o1[k]+t*o2[k]; M[ii][k]=(-b/g)*o1[k]+(a/g)*o2[k];} }
    if(M[r][j]<0)for(int k=0;k<3;k++)M[r][k]=-M[r][k];
    i64 pv=M[r][j]; for(int ii=0;ii<r;ii++){ if(M[ii][j]!=0){ i64 q=M[ii][j]/pv; for(int k=0;k<3;k++)M[ii][k]-=q*M[r][k]; } }
    r++;
  }
  vector<array<long long,3>> out; for(int i=0;i<m&&(int)out.size()<3;i++) if(M[i][0]||M[i][1]||M[i][2]) out.push_back(M[i]);
  if(out.size()!=3) return false;
  for(int i=0;i<3;i++)for(int j=0;j<3;j++) if(out[i][j]!=H[i][j]) return false;
  return true;
}
int main(){
  vector<int> divs={1,13,169};
  for(int d0:divs)for(int d1:divs)for(int d2:divs)
  for(int a01=0;a01<d1;a01++)
  for(int a02=0;a02<d2;a02++)for(int a12=0;a12<d2;a12++){
    array<array<int,3>,3> H{}; H[0][0]=d0;H[1][1]=d1;H[2][2]=d2;H[0][1]=a01;H[0][2]=a02;H[1][2]=a12;
    if(row_hnf_eq(H)) cout<<H[0][0]<<" "<<H[0][1]<<" "<<H[0][2]<<" "<<H[1][0]<<" "<<H[1][1]<<" "<<H[1][2]<<" "<<H[2][0]<<" "<<H[2][1]<<" "<<H[2][2]<<"\n";
  }
}
