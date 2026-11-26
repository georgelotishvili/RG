# RefG — LOD 300 / LOD 400 სამუშაო არქიტექტურა (`work/`)

ეს საქაღალდე აერთიანებს **რეფრაქციული გრავიტაციის (RefG)** ყველა მათემატიკურ გამოყვანას, რიცხვით სიმულაციასა და დაკვირვებებთან შედარებას **ერთიანი ჩაკეტილი `Master Action v4d` (Zero-Switch)** მოქმედების ქვეშ (**12 ლაგრანჟული მუდმივა + 1 არჩეული ფუნქცია $s_{\text{gal}}(y)$**, ნულოვანი ვეილის გადამრთველი და ნულოვანი $(\phi,\chi)$ პორტალი!).

* **ინტუიციური საფუძველი (უფორმულო):** [RefG_Core_Intuition_GE.md](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/intuitive/RefG_Core_Intuition_GE.md)
* **მათემატიკური სექტორები და LOD 400 (`00`–`09`):** ეს საქაღალდე (`work/`)

---

## თემატური საქაღალდეების სტრუქტურა (`Master Action v4d` — 4-დონიანი პატიოსანი სტატუსებით)

| № | საქაღალდე | ძირითადი თემა (`v4d` შედეგები) | სტატუსი (`F-9`) |
| :--- | :--- | :--- | :--- |
| **00** | `00_master_action_and_geometry/` | Zero-Switch `Master Action v4d` ($K_B=10^{-9}$, $c_t=2$, $L_H=30\,\text{პს}$, $\Lambda_{\text{IR}}$, $\xi_\Theta$, $L_\Psi=3\,\text{პს}$); შურის ანალიტიკური უმოჩვენებობა (`det_err <= 1.2e-15` `El Gordo`-მდე); ზუსტი 3D შრედინგერ–პუასონი MW-ში (`F-1`) | **`[CONSISTENCY]` + `[F-1 CRITICAL TENSION]`** |
| **01** | `01_solar_system_and_weak_field/` | არაწრფივი PPN + GR კონტროლი (`|\delta\beta|=1.95e-9`), ზუსტი $Q_2^{(K_B)}=0 \implies |Q_2|_{\text{tot}}=1.44\times 10^{-34}$ (`1.53e7×` მარაგი!), 7/7 პლანეტა | **`[CONSISTENCY]`** |
| **02** | `02_gravitational_waves_and_pulsars/` | 7-DOF სპექტრი ($c_T=c_{\text{EA},1}=c_{s,-}=c$, $c_{s,+}=93.1\,c$), 3/3 პულსარი (`J1738` `1σ=0.125`, დიპოლი `+0.009%` / `0.56σ`) | **`[CONSISTENCY]`** |
| **03** | `03_black_holes_and_bounce/` | Zero-Switch ჰორიზონტები (PG $a_\mu=0$ იმუნური, `M87* r_H(0-)=1.0001 r_s`), BJS `2.25e-9`, `Sgr A*` რგოლი/ჩრდილი, ფენო-ასხლეტა | **`[CONSISTENCY / PHENO]`** |
| **04** | `04_galaxies_rar_and_vortices/` | 164 SPARC (`0.1540` / 2D კურლი `0.1520` / SPS `0.1465 dex`; გარე `0.0757 dex`), რენცო, NGC 4550, Gaia ბინარები (`1.00000`), ზუსტი კვარტიკული EFE | **`[RefG DATA PASS — პირობითი F-1-ზე]` + `[dSph CRITICAL TENSION]`** |
| **05** | `05_clusters_and_bullet_cluster/` | 3D სოლიტონი (ზუსტი ვარიაციული $E(\lambda)$, შემკრები $E''/W = +1.75/+1.55/+1.26$), ჩამოუჭრელი `T^2(1.5)=1.634e-3`, 5 გროვა (Bradač+06 `2.3e14`, $T_X$ `+35–50%`), 1D/2D Bullet `711 kpc` | **`[CONSISTENCY]` + `[F-1 & T_X TENSION]`** |
| **06** | `06_cosmology_cmb_and_acceleration/` | BBN (`|dG/G|=2e-9`), `1,473` უნიკ. SN Pantheon+ (`1+zHEL`, EdS `+657`), ჩაკეტილი DESI (`20.28/12, p=0.062`), CMB დიფ. `0.0003%` + Planck 2018 I ცხრ. 5, **`S_8=0.848`** (`1.2σ` Planck / `3.2σ` DES), JWST & Nestor+23 | **`[CONSISTENCY]` + `[S_8 3.2σ CRITICAL]` + `[Ly-α OPEN]`** |
| **07** | `07_micro_oscillons_and_particles/` | SM ფიბრაცია (6/6 ანომალია), GRB 090510 (`30 ms/GeV`), `Lambda_EA <= 3.06e9 GeV`, 3-loop QCD (`328.8 MeV`), Q-Ball, MIT Bag (სრული 2×2 $m_n-m_p$, Yang+18 `~9%`), `l=0` ჭა | **`[CONSISTENCY / BRIDGE]`** |
| **08** | `08_quantum_foundations_and_entanglement/` | წყალბადი (`10.9687 GHz`), 2D ორჭრილიანი ცდა, ბელი (`2.8284`), GHZ, სათამაშო მარტინგალი (`p=0.571`), Ge ზღვრები (Donadi+21 *EPJ C* განტ. 15 `5.2e-13` & Majorana) | **`[CONSISTENCY / BRIDGE]`** |
| **09** | `09_reconciliation_and_gaps_LOD400/` | LOD 400: 4-ღერძიანი მატრიცა, `G-0..G-12` რეესტრი, 3 პარამეტრების ცხრილი, ავტომატური 13-AST + 18-doc + ცოცხალი 4-დონიანი აგრეგატორი (`9/9 PASS`) | **`[REGRESSION SUITE PASS]`** |
| **10** | `10_inertia_and_space_memory/` | ერთიანი ფუძის ინერცია ($\chi = 0$): მიკრო წრფივი $m_i=E_0/c^2$ (`0.01%`), $\gamma^3$, WEP (`3.9e-4`); აჩქარებითი ეკრანირება (`1 AU: 4.1e-16`); ჩაკეტილი ჰიპერბოლური $\mathcal{L}_{\text{coll}}$ + ამოტუმბვა `1e-8`-დან (`dE=2.1e-4`); 2D თვითშეთანხმებული ტყვიის გროვა (`723 kpc`, `1.27×` შეკუმშვა, `West/Gas=39.7×`) | **`[DERIVED + 2D PDE VERIFIED]`** |
| **11** | `11_vortex_galaxies_rar/` | ბერნულის გალაქტიკური მორევები ($\chi = 0$, `F-1` მოხსნილია): `164 SPARC` (`0.1441 dex`, ბრტყელი `0.0681 dex`), `NGC 4550`, `1 AU = 0`, `Gaia 1.00000`, ღია-სივრცის `98%` გაზის გამოდევნის PDE (`85.6%` გადარჩენა, `dQ=7.9e-16`) + 8 ჯუჯა (`Draco/Sculptor/Sextans/DF2/NGC 2419` ყველა `<1.9σ`) | **`[RefG DATA PASS + PDE VERIFIED]`** |

---

## სამუშაო წესი
1. ყოველი მოდულის კოდის რეგრესია (`exit 0`) მოწმდება ავტომატურად `09/verify_full_suite_LOD400.py`-ით;
2. ფიზიკური სტატუსები (`[RefG DATA PASS]`, `[CONSISTENCY / BRIDGE]`, `[TENSION]`, `[CRITICAL TENSION]`) იწერება რიცხვითი $\sigma$-ს საფუძველზე და არასოდეს იფარება ზოგადი „PASS“-ით.
