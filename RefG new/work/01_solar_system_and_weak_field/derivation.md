# 01. მზის სისტემა, სუსტი ველი, ზუსტი PPN და კასინის $Q_2$ (`Master Action v4d`)

**სექტორი:** `work/01_solar_system_and_weak_field` (LOD 300 — უგადამრთველო **`Master Action v4d`**, თავსებადობის აუდიტი)  
**ბაზისი:** [00_master_action_and_geometry/derivation.md](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/00_master_action_and_geometry/derivation.md) (`Master Action v4d`)  
**ვერიფიკაციის სკრიპტი:** [verify_solar_system_ppn.py](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/01_solar_system_and_weak_field/verify_solar_system_ppn.py)

---

## 1. უგადამრთველო ეკრანირება (`Master Action v4d`) და GR საკონტროლო PPN

`Master Action v4d`-ში ვეილის გადამრთველი გაუქმებულია: მთელ სამყაროში ერთი მუდმივი $K_B = 1.0\times 10^{-9}$, $c_2 = 1.0020\times 10^{-9}$, $K_2 = 5.0\times 10^3$ და $c_t = 2.0$ მოქმედებს. მზის სისტემაში ($r \ll L_H = 30.0\,\text{პს}$) $\phi$ ეკრანირდება ბიჰარმონიული $(k L_H)^2$ წევრით (`00/derivation.md §2.3`-დან გამოყვანილი ფორმულებით):
* $c_1 = K_B = 1.0\times 10^{-9}$, $c_3 = -K_B$ ($c_{13} \equiv 0$), $c_4(\text{Sat}) = \frac{2-K_B}{1+s_{\text{eff}}} = 4.80\times 10^{-12}$, $c_{14} = 1.0048\times 10^{-9}$;
* **არაწრფივი DOP853 ODE + ანალიზური იგივეობა და GR საკონტროლო ბაზა (`c₁₄ = 0`, F-3):**
  * მოცემული სტატიკური სფერული სისტემის ასიმპტოტური გაშლა ($U = M/r$: $y = U + 2U^2 + \mathcal{O}(U^3)$, $A = -U - U^2 + \mathcal{O}(U^3)$, $\rho = r[1 - U + \mathcal{O}(U^2)]$) ანალიზურად იძლევა ზუსტ **$\gamma = \beta = 1$**-ს ყოველი $c_{14}$-ისთვის;
  * GR ბაზა (`c₁₄ = 0`): $|\gamma_{\text{GR}}-1| = 1.25\times 10^{-11}$, $|\beta_{\text{GR}}-1| = 2.74\times 10^{-8}$; RefG (`c₁₄ = 1.005×10⁻⁹`): $|\gamma-1| = 1.22\times 10^{-11}$, $|\beta-1| = 2.55\times 10^{-8}$ — სხვაობა $|\Delta\gamma| = 3.03\times 10^{-13}$, $|\Delta\beta| = 1.95\times 10^{-9}$ წარმოადგენს პოლინომური მორგების რიცხვით ნაშთს (და არა ფიზიკურ გადახრას $\beta = 1$-დან);
* **პრივილეგირებული სისტემის პარამეტრები (როგორც სტატიკურ, ისე Hubble+MW ფონზე):**
  * $\alpha_1 = -4 c_{14} = -4.019\times 10^{-9} \ll 4\times 10^{-5}$;
  * $\alpha_2(\text{static } c_2) = +6.198\times 10^{-12}$ (`323×` მარაგი $2\times 10^{-9}$-თან);
  * $\alpha_2(\text{Hubble+MW } \Delta c_2 = (2-K_B)\xi_\Theta\hat{\phi}_{\text{MW}}^2) = -4.975\times 10^{-10}$ (`4.0×` მარაგი $2\times 10^{-9}$-თან — **გადამრთველის გარეშე!**).

---

## 2. კასინის $Q_2$ ($Q_2^{(K_B)} \equiv 0$ ზუსტად!) და სატურნის პერიჰელიუმი

რადგან $K_B$ მუდმივია, გადამრთველის კვადრუპოლი **$Q_2^{(K_B)} \equiv 0$ იგივეობრივად** (აღარ არსებობს ხელით ჩაწერილი `1.2e-30`!). ყველა კომპონენტი გამოითვლება უშუალოდ მოქმედებიდან:
1. ბიჰარმონიული+AQUAL $Q_2^{(\text{pol})} = 7.26\times 10^{-41}\,\text{წმ}^{-2}$;
2. კვარტიკული IR + კოსმოსური $\Theta_0$ ზედა ზღვარი ($|\phi_{\text{MW}}| = 1.70\times 10^{-6}\,c^2$): $Q_2^{(\text{IR}+\Theta)} = 1.44\times 10^{-34}\,\text{წმ}^{-2}$;
3. **სრული $|Q_2|_{\text{tot}} = 1.44\times 10^{-34}\,\text{წმ}^{-2}$** (**$1.53\times 10^7\times$ დაბალი კასინის $2.2\times 10^{-27}$ ზღვარზე!**);
4. სატურნის პერიჰელიუმის დრიფტი (`L_H = 30 pc`): **$0.0052\,\text{mas/cy} \ll 0.4\,\text{mas/cy}$**;
5. 7-ვე პლანეტაზე მუდმივი ბიჰარმონიული ანომალია $\delta g_{L_H} = \frac{GM_\odot}{2 s_{\text{ext}} L_{\text{eff}}^2} = 7.74\times 10^{-17}\,\text{მ/წმ}^2$ (იხ. `verify_solar_system_ppn.py`).

---

## 3. შეჯამებული ცხრილი (`Master Action v4d` — `CONSISTENCY` სექტორი)

| შემოწმება | `Master Action v4d` შედეგი | დაკვირვებითი ზღვარი | კატეგორია |
| :--- | :--- | :--- | :---: |
| $\gamma, \beta$ (ანალიზური + ODE კონტროლი) | ზუსტი $\gamma=\beta=1$ (ODE ფიტის ნაშთი `3.0e-13 / 1.95e-9`) | $< 2.3\times 10^{-5} / 8.0\times 10^{-5}$ | **`CONSISTENCY: PASS`** |
| $\alpha_1$ / $\alpha_2$ (stat & MW) | $-4.02\times 10^{-9}$ / $+6.2\times 10^{-12}$ ($-4.98\times 10^{-10}$ MW) | $< 4\times 10^{-5}$ / $< 2\times 10^{-9}$ | **`CONSISTENCY: PASS`** |
| **კასინის $Q_2$ (რადიალური შეფასება, $Q_2^{(K_B)} \equiv 0$)** | **$1.44\times 10^{-34}\,\text{წმ}^{-2}$** (3D $Q_{ij}$ ღიაა `G-9`-ში) | $< 2.2\times 10^{-27}\,\text{წმ}^{-2}$ | **`CONSISTENCY: PASS`** |
| სატურნის პერიჰელიუმი & 7 პლანეტა | $0.0052\,\text{mas/cy}$ / $7.74\times 10^{-17}\,\text{მ/წმ}^2$ | $< 0.4\,\text{mas/cy}$ / $< 10^{-11}$ | **`CONSISTENCY: PASS`** |
| სპექტრი სატურნზე & BBN | $c_{s,-} = 1.0000\,c$, $c_{s,+} = 93.1\,c$, BBN $|\delta G/G| = 2.0\times 10^{-9}$ | ჩერენკოვის გარეშე / $< 1\%$ | **`CONSISTENCY: PASS`** |
| სინათლის გადახრა / მერკური / GPS | $1.7512''$ (GR ბაზისი) / $42.98''/\text{ს.}$ / $+45.72\,\mu\text{წმ/დღე}$ | VLBI / $42.98\pm 0.04$ / $+45.85$ | **`CONSISTENCY: PASS`** |
| ადგილობრივი $\chi$ და PTA | ფონური იატაკი `6.87e-3 ns`; **ბმული MW ჰალო `151.9–971.9 ns` (`0.0276–0.1766 GeV/cm^3 < EPTA ~0.3`; იხ. `00` F-1)** | EPTA 2023 / NANOGrav | **`OPEN (იხ. 00 F-1)`** |
