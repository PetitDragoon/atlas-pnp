// Calcul sur les colonnes communes du profil J*.
// Réemploie le catalogue, les partitions et les relations du cycle 56.
#define main main_colonnes_56
#include "../CYC-0056/colonnes.cpp"
#undef main

constexpr unsigned difference = 0x0401;
struct ProfileStack {
    std::array<Partition,4> p;
    unsigned lower[4];
    int offset;
    int id(const Tuple& u) const {
        int n = 0;
        for (int k=0; k<4; ++k) n = n*int(p[k].sizes.size())+u[k];
        return offset+n;
    }
    template<class F> void each(F f) const {
        for (int i=0; i<int(p[0].sizes.size()); ++i)
        for (int j=0; j<int(p[1].sizes.size()); ++j)
        for (int k=0; k<int(p[2].sizes.size()); ++k)
        for (int l=0; l<int(p[3].sizes.size()); ++l) f(Tuple{i,j,k,l});
    }
};

void solve(const Graph& g, unsigned pos) {
    // Le bit de colonne 0 ou 10 spécifié par pos est positif aux interfaces 0 et 1.
    std::vector<ProfileStack> stacks(patterns);
    Components dsu;
    dsu.parent.push_back(0);
    for (unsigned shared=0; shared<patterns; ++shared) {
        if (shared & difference) continue;
        ProfileStack& s=stacks[shared];
        s.lower[0]=s.lower[1]=shared|pos;
        s.lower[2]=s.lower[3]=shared|(pos^difference);
        for(int k=0;k<4;++k) s.p[k]=partition(g.layer[k],s.lower[k],s.lower[(k+1)%4]);
        s.offset=int(dsu.parent.size());
        s.each([&](const Tuple& u){
            int id=s.id(u);
            check(id==int(dsu.parent.size()),"ordre des classes");
            dsu.parent.push_back(id);
            if (shared==0 || shared==(65535^difference)) dsu.join(id,0);
        });
    }
    for (unsigned shared=0; shared<patterns; ++shared) {
        if (shared & difference) continue;
        const ProfileStack& s=stacks[shared];
        for (int a=1;a<16;++a) {
            if ((shared|difference) & bit(a)) continue;
            const ProfileStack& t=stacks[shared | bit(a)];
            std::array<Relation,4> r;
            for(int k=0;k<4;++k) r[k]=transfers(s.p[k],t.p[k],bit(4*a));
            s.each([&](const Tuple& u){
                for(int i:r[0][u[0]]) for(int j:r[1][u[1]])
                for(int k:r[2][u[2]]) for(int l:r[3][u[3]])
                    dsu.join(s.id(u),t.id({i,j,k,l}));
            });
        }
    }
    Word all_states=0, missing_states=0;
    int all_classes=0, missing_classes=0;
    std::map<int,int> misses;
    for (unsigned shared=0; shared<patterns; ++shared) {
        if ((shared & difference) || std::bitset<16>(shared).count()!=7) continue;
        const ProfileStack& s=stacks[shared];
        s.each([&](const Tuple& u){
            Word n=1;
            for(int k=0;k<4;++k) n*=s.p[k].sizes[u[k]];
            all_states+=n;
            ++all_classes;
            if (dsu.find(s.id(u))==dsu.find(0)) return;
            ++missing_classes;
            missing_states+=n;
            ++misses[dsu.find(s.id(u))];
        });
    }
    std::cout << "Premier bit " << pos << ", classes tous poids " << dsu.parent.size()-1
              << ", classes poids huit " << all_classes << ", états " << all_states
              << ", composantes résiduelles " << misses.size() << ", classes résiduelles "
              << missing_classes << ", états résiduels " << missing_states << std::endl;
}

int main(){
    Graph g;
    solve(g,1);
    solve(g,1024);
    return 0;
}
