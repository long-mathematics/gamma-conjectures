// Validated Taylor transport for a cyclically graded spectral system.
// Input and output consist of dyadic Arb dumps. No floating point decisions
// select an eigenline, enclose a ball or certify a truncation.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <flint/acb.h>
#include <flint/flint.h>
#include <flint/mag.h>
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <string>
#include <sstream>
#include <vector>
#include <omp.h>

using namespace std;

struct Balls {
    slong n;
    acb_ptr p;
    explicit Balls(slong n): n(n),p(_acb_vec_init(n)) {}
    Balls(const Balls&)=delete;
    Balls& operator=(const Balls&)=delete;
    ~Balls(){_acb_vec_clear(p,n);}
    acb_ptr operator[](slong i) const {assert(0<=i && i<n);return p+i;}
};

struct Bounds {
    slong n;
    mag_ptr p;
    explicit Bounds(slong n): n(n),p(_mag_vec_init(n)) {}
    Bounds(const Bounds&)=delete;
    Bounds& operator=(const Bounds&)=delete;
    ~Bounds(){_mag_vec_clear(p,n);}
    mag_ptr operator[](slong i) const {assert(0<=i && i<n);return p+i;}
};

void read_real(istream& in,arb_ptr x){
    string s;
    getline(in >> ws,s);
    assert(in);
    int e=arb_load_str(x,s.c_str());
    assert(!e && arb_is_finite(x));
}

void read_vec(istream& in, Balls& vec) {
    for(int i=0;i<vec.n;++i) {
        read_real(in,acb_realref(vec[i]));
        read_real(in,acb_imagref(vec[i]));
    }
}

void dump(ostream& out,arb_srcptr x) {
    assert(arb_is_finite(x));
    char *s=arb_dump_str(x);
    out<<s<<'\n';
    flint_free(s);
}

void safe(mag_srcptr z) {
    // The fast magnitude operations below require finite, small exponents.
    assert(mag_is_finite(z) && MAG_EXP(z)<1000000 && MAG_EXP(z)>-1000000);
}

struct Model {
    const int N,r,s,b,prec,order;
    int source=-1, target=-1;
    vector<int> sizes, offset, square;
    Balls U, omega, plus, minus, blocks, direct;
    Bounds weight;
    Model(istream& in, int N,int r,int s,int b,int bits,int order, vector<int> sizes):
        N(N),r(r),s(s),b(b),prec(bits),order(order),sizes(sizes),
        offset(r+1,0),square(r+1,0),U(N),omega(r),plus(r*r),minus(r*r),
        blocks(squares(sizes)),direct((s+N-r*s)*N),weight(N*N) {
        assert(order>=b+2 && b>=0 && N>=r*s && r>2 && N<5000 && prec>=128);
        for(int j=0;j<r;j++){
            assert(sizes[j]>=s);
            offset[j+1]=offset[j]+sizes[j]-s;
            square[j+1]=square[j]+sizes[j]*sizes[j];
        }
        assert(offset.back()==N-r*s);
        read_vec(in,U);
        read_vec(in,omega);
        read_vec(in,blocks);
        for(int j=0;j<r;++j)for(int a=0;a<r;++a){
            acb_set(minus[j*r+a],omega[(r-j)*a%r]);
            acb_div_ui(plus[a*r+j],omega[j*a%r],r,prec);
        }
        // Only the seed rows and the extra rows need to be formed explicitly.
        for(int i=0;i<s;i++){
            for(int a=0;a<r;a++)for(int l=0;l<s;l++){
                acb_ptr v=direct[i*N+a*s+l];
                for(int j=0;j<r;j++)
                    acb_addmul(v,blocks[square[j]+sizes[j]*i+l],minus[a*r+j],prec);
                acb_div_ui(v,v,r,prec);
            }
            for(int j=0;j<r;j++)for(int l=s;l<sizes[j];l++)
                acb_div_ui(direct[i*N+r*s+offset[j]+l-s],
                    blocks[square[j]+sizes[j]*i+l],r,prec);
            assert(acb_contains_zero(direct[i*N+i]));
            acb_zero(direct[i*N+i]); // skew grading at a simple value
        }
        for(int j=0;j<r;j++)for(int t=s;t<sizes[j];t++){
            acb_ptr v=direct[(offset[j]+t)*N];
            acb_ptr q=blocks[square[j]+t*sizes[j]];
            for(int a=0;a<r;a++)for(int l=0;l<s;l++)
                acb_mul(v+a*s+l,q+l,minus[j*r+a],prec);
            for(int l=s;l<sizes[j];l++)
                acb_set(v+r*s+offset[j]+l-s,q+l);
        }
        // For a common rectangular radius e on real and imaginary parts,
        // (|Re c|+|Im c|) e bounds either component of c times the error.
        Bounds aux(4);
        mag_set_ui(aux[3],order);
        for(int i=0;i<N;i++){
            mag_zero(aux[2]);
            for(int l=0;l<N;l++){
                int a=i<r*s?i/s:0;
                int row=i<r*s?i%s:s+i-r*s;
                int col=l<r*s?(l+(r-a)*s)%(r*s):l;
                acb_srcptr z=direct[row*N+col];
                // For a rotated row and a kernel column the extra unit
                // phase changes the component norm. Use 2 |z| there.
                mag_ptr q=weight[i*N+l];
                acb_get_mag(aux[0],z);
                mag_add(aux[2],aux[2],aux[0]);
                if(a && l>=r*s) mag_mul_2exp_si(q,aux[0],1);
                else {
                    arb_get_mag(aux[0],acb_realref(z));
                    arb_get_mag(aux[1],acb_imagref(z));
                    mag_add(q,aux[0],aux[1]);
                }
                safe(q);
            }
            assert(mag_cmp(aux[2],aux[3])<=0);
        }
    }

    static int squares(const vector<int>& sizes) {
        int total=0;
        for(int i:sizes)total+=i*i;
        return total;
    }

    void product(Balls &out, const Balls& in, Balls& mid, Balls& z, Balls& t,
                 Bounds& rad, slong bits) const {
        for(int j=0;j<N;j++){
            acb_get_mid(mid[j],in[j]);
            mag_max(rad[j],arb_radref(acb_realref(in[j])),arb_radref(acb_imagref(in[j])));
            safe(rad[j]);
        }
        for(int j=0;j<r;j++){
            int begin=j*s+offset[j], m=sizes[j];
            for(int i=0;i<s;i++)
                acb_dot(z[begin+i],nullptr,0,minus[j*r],1,mid[i],s,r,bits);
            for(int i=s;i<m;i++)acb_set(z[begin+i],mid[r*s+offset[j]+i-s]);
            for(int i=0;i<m;i++)
                acb_dot(t[begin+i],nullptr,0,blocks[square[j]+i*m],1,z[begin],1,m,bits);
            for(int i=s;i<m;i++)acb_set(out[r*s+offset[j]+i-s],t[begin+i]);
        }
        for(int j=0;j<r;j++){
            int begin=j*s+offset[j];
            for(int i=0;i<s;i++)acb_set(mid[j*s+i],t[begin+i]);
        }
        for(int a=0;a<r;a++)for(int i=0;i<s;i++)
            acb_dot(out[a*s+i],nullptr,0,plus[a*r],1,mid[i],s,r,bits);
        // Add only the original coefficient uncertainty through the full
        // operator. The ball products above already include rounding and
        // uncertainty of the eigenframe and roots of unity.
        for(int i=0;i<N;i++){
            mag_t d;
            mag_init(d);
            mag_srcptr w=weight[i*N];
            for(int l=0;l<N;l++)mag_fast_addmul(d,w+l,rad[l]);
            acb_add_error_mag(out[i],d);
            mag_clear(d);
        }
    }

    void run(int i,int steps,istream& input,ostream& output) const {
        assert(0<=i && i<s && steps>=2);
        Balls path(steps),v(N),term(N),q(N),cx(N),mid(N),z(N),t(N),aux(5);
        Bounds rad(N), mag(5);
        read_vec(input,path);
        acb_one(v[i]);
        mag_set_ui(mag[3],3);
        mag_mul_2exp_si(mag[3],mag[3],-3);
        for(int step=0;step<steps;step++){
            acb_srcptr origin=step?path[step-1]:U[i];
            acb_ptr h=aux[0];
            acb_sub(h,path[step],origin,prec);
            assert(!acb_contains_zero(h));
            for(int l=0;l<N;l++){
                if(!step && l==i)continue;
                acb_sub(aux[1],origin,U[l],prec);
                acb_div(q[l],h,aux[1],prec);
                acb_get_mag(mag[0],q[l]);
                assert(mag_cmp(mag[0],mag[3])<0); // ratios below 3/8
            }
            if(source>=0){
                // h*(z-A)^(-1) has one extra entry h/z^2 at (target,source).
                acb_div(aux[4],q[source],origin,prec);
                acb_get_mag(mag[0],aux[4]);
                acb_get_mag(mag[1],q[target]);
                mag_add(mag[0],mag[0],mag[1]);
                assert(mag_cmp(mag[0],mag[3])<0);
            }
            _acb_vec_set(term.p,v.p,N);
            for(int j=1;j<=order;j++){
                // Absolute accuracy is sufficient for the small Taylor terms.
                // All operations still enclose their inputs at the chosen precision.
                slong bits=N<=280 ? prec : max(128,prec-4*(j-1)/3);
                product(cx,term,mid,z,t,rad,bits);
                int e=step?j:j+b;
                for(int l=0;l<N;l++){
                    if(!step && l==i)continue;
                    acb_mul_si(aux[1],term[l],b+1-e,bits);
                    acb_sub(aux[1],aux[1],cx[l],bits);
                    acb_mul(term[l],aux[1],q[l],bits);
                    acb_div_ui(term[l],term[l],e,bits);
                }
                if(source>=0){
                    acb_div(aux[1],term[source],origin,bits);
                    acb_add(term[target],term[target],aux[1],bits);
                }
                if(!step) {
                    acb_zero(term[i]);
                    acb_dot(aux[2],nullptr,0,direct[i*N],1,term.p,1,N,bits);
                    acb_div_ui(term[i],aux[2],j,bits);
                    acb_neg(term[i],term[i]);
                }
                _acb_vec_add(v.p,v.p,term.p,N,prec);
            }
            // Beyond order >= max(b+2, ||C||_infinity), the successive
            // terms contract by at most (3/8)*2 = 3/4, including the pole row.
            mag_zero(mag[0]);
            for(int l=0;l<N;l++){
                acb_get_mag(mag[1],term[l]);
                mag_max(mag[0],mag[0],mag[1]);
            }
            mag_mul_ui(mag[0],mag[0],3);
            for(int l=0;l<N;l++)acb_add_error_mag(v[l],mag[0]);
            if(!step) {
                acb_one(aux[1]);
                for(int j=1;j<=b;j++) {
                    acb_mul(aux[1],aux[1],h,prec);
                    acb_div_ui(aux[1],aux[1],j,prec);
                }
                _acb_vec_scalar_mul(v.p,v.p,N,aux[1],prec);
            }
            assert(_acb_vec_is_finite(v.p,N));
        }
        slong acc=prec;
        for(int l=0;l<N;l++){
            dump(output,acb_realref(v[l]));
            dump(output,acb_imagref(v[l]));
            acc=min(acc,acb_rel_one_accuracy_bits(v[l]));
        }
        output.flush();
        assert(output);
        #pragma omp critical
        cout<<"seed "<<i<<" steps "<<steps<<" accuracy "<<acc<<" bits"<<endl;
    }
};

#ifndef TRANSPORT_MODEL_ONLY
int main(int argc,char **argv){
    assert(argc==4);
    ifstream file(argv[1]);
    int N,r,s,b,bits,order;
    file>>N>>r>>s>>b>>bits>>order;
    assert(file && r>0);
    string rest;
    getline(file,rest);
    vector<int> sizes(r);
    for(int& z:sizes)file>>z;
    assert(file);
    Model model(file,N,r,s,b,bits,order,sizes);
    istringstream header(rest);
    header>>ws;
    if(!header.eof()){
        header>>model.source>>model.target;
        assert(header && model.source==r*s && model.target==r*s+1 && model.target<N);
        assert(sizes[0]==s+1 && sizes[1]==s+1);
        assert(acb_is_zero(model.U[model.source]) && acb_is_zero(model.U[model.target]));
        header>>ws;
        assert(header.eof());
    }
    int jobs;
    file>>jobs;
    assert(file && jobs>0 && jobs<=s);
    vector<int> indices(jobs);
    for(int& i:indices)file>>i;
    assert(file);
    double start=omp_get_wtime();
    #pragma omp parallel for schedule(dynamic)
    for(int i:indices){
        ifstream path(string(argv[2])+to_string(i));
        ofstream result(string(argv[3])+to_string(i));
        int count;
        path>>count;
        assert(path && result);
        model.run(i,count,path,result);
        #pragma omp critical
        cout<<"elapsed "<<omp_get_wtime()-start<<endl;
    }
}
#endif
