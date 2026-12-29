#define TRANSPORT_MODEL_ONLY
#include "transport.cpp"
#include <cmath>
#include <chrono>
#include <flint/fmpz.h>
#include <flint/arf.h>
#include <gmp.h>
extern "C" void fixed_start(int,int,const double*);
extern "C" void fixed_layer(int,int,const int*,const int*);
extern "C" void fixed_step(int,int,int,int,int,const int*,const double*,int*,double*,int*,double*);

#if defined(NDEBUG) || defined(__FAST_MATH__)
#error Use checked arithmetic, ordinary binary64 rounding and assertions.
#endif

// See fixed.md for the error budget. fmpz is used only for conversion.
// Low digits come first, with the real and imaginary parts interleaved.
constexpr int SHIFT=22,BASE=1<<SHIFT,HEAD=11;
static_assert(sizeof(int)==4);
struct Calc {
    Model& A;
    int n,r,s,F,L,P;
    bool adaptive;
    fmpz_t z;
    mpz_t g;
    vector<unsigned> w;
    double upper(mag_srcptr x) {
        if(mag_is_zero(x))return 0;
        mag_t m;
        mag_init(m);
        double y=max(ldexp(1.,-900),mag_get_d(x)*(1+1.e-7));
        assert(isfinite(y));
        mag_set_d_lower(m,y);
        assert(mag_cmp(m,x)>=0);
        mag_clear(m);
        return y;
    }
    void pack(int* a, int h, acb_srcptr x) {
        for(int j=0;j<2;j++){
            arb_srcptr u=j?acb_imagref(x):acb_realref(x);
            if(h==F+1) assert(mag_cmp_2exp_si(arb_radref(u),-P)<=0);
            arf_get_fmpz_fixed_si(z,arb_midref(u),-P);
            assert(fmpz_bits(z)<ulong(h*SHIFT-1));
            fmpz_get_mpz(g,z);
            size_t count=0;
            mpz_export(w.data(),&count,-1,4,0,32-SHIFT,g);
            int sign=mpz_sgn(g);
            int c=0;
            for(int i=0;i<h;i++){
                int v=(size_t(i)<count?int(w[i]):0)+c;
                c=int(v>=BASE/2);
                a[2*i+j]=sign*(v-c*BASE);
            }
            assert(!c);
            if(h==L)assert(a[2*(L-1)+j]==0);
        }
    }
    void unpack(acb_ptr x,const int* a) {
        for(int j=0;j<2;j++) {
            arb_ptr u=j?acb_imagref(x):acb_realref(x);
            fmpz_zero(z);
            for(int i=L-1;i>=0;i--){
                fmpz_mul_2exp(z,z,SHIFT);
                fmpz_add_si(z,z,a[2*i+j]);
            }
            arb_set_fmpz(u,z);
            arb_mul_2exp_si(u,u,-P);
        }
    }
    Calc(Model& A,bool adaptive):A(A),n(A.N),r(A.r),s(A.s),
       F((A.prec-100+SHIFT-1)/SHIFT),L(F+HEAD),P(F*SHIFT),adaptive(adaptive),w(L+1) {
        assert(n<=1792 && L<=144 && A.prec>0);
        fmpz_init(z); mpz_init(g);
        vector<double> W(n*n);
        Bounds mag(1);
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            int a=i<r*s?i/s:0;
            int row=i<r*s?i%s:s+i-r*s;
            int col=j<r*s?(j+(r-a)*s)%(r*s):j;
            acb_get_mag(mag[0],A.direct[row*n+col]);
            W[i*n+j]=upper(mag[0]);
        }
        fixed_start(n,L,W.data());
        auto M=*max_element(A.sizes.begin(),A.sizes.end());
        auto K=max(r,M);
        vector<int> idx(n*K,-1), data(n*K*(F+1)*2);
        Balls one(1);acb_one(one[0]);
        for(int level=0;level<=2;level++){
            fill(idx.begin(),idx.end(),-1);
            K=level==1?M:r;
            auto set=[&](int row,int l,int col,acb_srcptr v) {
                assert(0<=row && row<n && l<K && 0<=col && col<n);
                idx[row*K+l]=col;
                pack(&data[2*(row*K+l)*(F+1)],F+1,v);
            };
            for(int j=0;j<r;j++){
                int base=j*s+A.offset[j],sz=A.sizes[j];
                for(int i=0;i<sz;i++){
                    if(level==1){
                        for(int l=0;l<sz;l++)set(base+i,l,base+l,A.blocks[A.square[j]+i*sz+l]);
                    }else if(i<s && level==0) {
                        for(int l=0;l<r;l++)set(base+i,l,i+s*l,A.minus[j*r+l]);
                    }else if(i<s) {
                        for(int l=0;l<r;l++)set(j*s+i,l,l*s+A.offset[l]+i,A.plus[j*r+l]);
                    }else{
                        int h=r*s+A.offset[j]+i-s;
                        if(level==0)set(base+i,0,h,one[0]);
                        else set(h,0,base+i,one[0]);
                    }
                }
            }
            fixed_layer(level,K,idx.data(),data.data());
        }
        cerr<<"size "<<n<<" order "<<A.order<<" precision "<<P<<" digits "<<L<<endl;
    }
    ~Calc(){fmpz_clear(z);mpz_clear(g);}

    void run(int i,const string& input_file,const string& target){
        ifstream input(input_file);
        int steps;input>>steps;
        assert(input && steps>=2 && i>=0 && i<s);
        Balls path(steps),v(n),last(n),q(n),aux(8);
        Bounds m(12);
        read_vec(input,path);acb_one(v[i]);
        mag_set_ui(m[3],3);mag_mul_2exp_si(m[3],m[3],-3);
        vector<int> V(n*L*2),T(V.size()),Q((n+1)*(F+1)*2),idx(n);
        vector<double> Qabs(n+1),E(n),Et(n);
        for(int l=0;l<n;l++){
            idx[l]=l;
            pack(&Q[2*l*(F+1)],F+1,A.direct[i*n+l]);
        }
        fixed_layer(3,n,idx.data(),Q.data());
        auto start=chrono::steady_clock::now();
        for(int k=0;k<steps;k++){
            acb_srcptr origin=k?path[k-1]:A.U[i];
            acb_ptr h=aux[0];
            acb_sub(h,path[k],origin,P+80);
            assert(!acb_contains_zero(h));
            // One error unit covers all local rounding at each operation.
            const int allowance=adaptive?306:304;
            int unit=allowance-P;
            for(int l=0;l<n;l++){
                if(k||l!=i){
                    acb_sub(aux[1],origin,A.U[l],P+80);
                    acb_div(q[l],h,aux[1],P+80);
                }else acb_zero(q[l]);
                acb_get_mag(m[0],q[l]);
                assert(mag_cmp(m[0],m[3])<0);
                pack(&Q[2*l*(F+1)],F+1,q[l]);
                Qabs[l]=upper(m[0]);
                pack(&V[2*l*L],L,v[l]);
                mag_max(m[0],arb_radref(acb_realref(v[l])),arb_radref(acb_imagref(v[l])));
                safe(m[0]);
                if(!mag_is_zero(m[0]))unit=max<int>(unit,MAG_EXP(m[0])-60);
            }
            for(int l=0;l<n;l++){
                mag_add(m[0],arb_radref(acb_realref(v[l])),arb_radref(acb_imagref(v[l])));
                mag_mul_2exp_si(m[0],m[0],-unit);
                E[l]=nextafter(upper(m[0])+1,INFINITY);
            }
            if(A.source>=0){
                acb_inv(aux[2],origin,P+80);
                acb_get_mag(m[4],aux[2]);
                Qabs[n]=upper(m[4]);
                pack(&Q[2*n*(F+1)],F+1,aux[2]);
                acb_mul(aux[3],q[A.source],aux[2],P+80);
                acb_get_mag(m[4],aux[3]);
                acb_get_mag(m[5],q[A.target]);
                mag_add(m[4],m[4],m[5]);
                assert(mag_cmp(m[4],m[3])<0);
            }
            int cut=adaptive?min(F,(unit+P-allowance)/SHIFT):0;
            assert(0<=cut && allowance+cut*SHIFT-P<=unit);
            fixed_step(cut,k?-1:i,A.b,A.order,A.source,Q.data(),Qabs.data(),V.data(),E.data(),T.data(),Et.data());
            mag_zero(m[6]);
            for(int l=0;l<n;l++){
                unpack(v[l],&V[2*l*L]);
                // No low digits are written by the shortened kernels.
                fill(T.begin()+2*l*L,T.begin()+2*l*L+2*cut,0);
                unpack(last[l],&T[2*l*L]);
                assert(E[l]>0 && Et[l]>0 && isfinite(E[l]) && isfinite(Et[l]));
                mag_set_d(m[1],E[l]);mag_mul_2exp_si(m[1],m[1],unit);
                acb_add_error_mag(v[l],m[1]);
                mag_set_d(m[1],Et[l]);mag_mul_2exp_si(m[1],m[1],unit);
                acb_get_mag(m[2],last[l]);
                mag_add(m[1],m[1],m[2]);
                mag_max(m[6],m[6],m[1]);
            }
            mag_mul_ui(m[6],m[6],3);
            for(int l=0;l<n;l++)acb_add_error_mag(v[l],m[6]);
            if(!k) {
                acb_one(aux[1]);
                for(int j=1;j<=A.b;j++){
                    acb_mul(aux[1],aux[1],h,A.prec);
                    acb_div_ui(aux[1],aux[1],j,A.prec);
                }
                _acb_vec_scalar_mul(v.p,v.p,n,aux[1],A.prec);
            }
            assert(_acb_vec_is_finite(v.p,n));
            if(!(k%10) || k+1==steps){
                double elapsed=chrono::duration<double>(chrono::steady_clock::now()-start).count();
                slong acc=A.prec;
                for(int l=0;l<n;l++)acc=min(acc,acb_rel_one_accuracy_bits(v[l]));
                cerr<<i<<" "<<k+1<<"/"<<steps<<" accuracy "<<acc<<" time "<<elapsed<<endl;
            }
        }
        ofstream output(target+".tmp");write(output,v);
        output.close();assert(output);assert(!rename((target+".tmp").c_str(),target.c_str()));
    }
    void write(ostream& f,const Balls& x){
        for(int j=0;j<n;j++){
            dump(f,acb_realref(x[j]));
            dump(f,acb_imagref(x[j]));
        }
    }
};

int main(int argc,char** argv){
    assert(argc>=4 && argc<=6);
    const bool adaptive=argc==6;
    if(adaptive)assert(string(argv[5])=="adaptive");
    ifstream f(argv[1]);
    int N,r,s,b,p,order;
    f>>N>>r>>s>>b>>p>>order;
    assert(f && r>0 && r<=N && N<=(adaptive?1792:704) && p>=128 && p<3000);
    string rest;getline(f,rest);
    vector<int> sizes(r);
    for(int& z:sizes)f>>z;
    assert(f);
    int padding=argc>=5?stoi(argv[4]):185;
    assert(padding>=0 && padding<=500);
    Model A(f,N,r,s,b,p+padding+100,order,sizes);
    istringstream header(rest);
    header>>ws;
    if(!header.eof()){
        header>>A.source>>A.target;
        assert(header && A.source==r*s && A.target==r*s+1 && A.target<N);
        assert(sizes[0]==s+1 && sizes[1]==s+1);
        assert(acb_is_zero(A.U[A.source]) && acb_is_zero(A.U[A.target]));
        header>>ws;
        assert(header.eof());
    }
    Calc c(A,adaptive);
    int n;f>>n;
    assert(f && n>0 && n<=s);
    vector<int> seeds(n);
    for(int& i:seeds)f>>i;
    assert(f);
    for(int i:seeds)c.run(i,string(argv[2])+to_string(i),string(argv[3])+to_string(i));
}
