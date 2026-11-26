# 00. ერთიანი ფუძის მოქმედება — სრული გამოყვანა, შურის მდგრადობა და 8-კარიბჭიანი აუდიტი (`Master Action v4d`)

**სექტორი:** `work/00_master_action_and_geometry` (LOD 300 — უგადამრთველო **`Master Action v4d`**, სინქრონიზებული `00`–`08`-ზე)  
**კონვენცია:** მეტრიკის სიგნატურა $(-,+,+,+)$, ერთეულები $c = 1$ (საჭიროებისას $c$ აღდგება ცხადად), $M_{\text{Pl}}^2 \equiv \frac{1}{8\pi G_N}$.  
**ვერიფიკაციის სკრიპტი:** [verify_master_action.py](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/00_master_action_and_geometry/verify_master_action.py)

> **`v4c → v4d` არქიტექტურული გამარტივება (Codex & Claude რეცენზიების პასუხად):**
> 1. **ვეილის გადამრთველის სრული გაუქმება (`F-2`):** ამოღებულია $\mathcal{I}_{\text{crit}}$, $K_B^{(2)}$, $K_{2,\text{bare}}^{(1)}$ და მთელი ვეილის გადამრთველი $\chi(w) = 1 - e^{-w^4}$! ერთი მუდმივი $K_B = 1.0\times 10^{-9}$, მუდმივი $c_2 = (1+\varepsilon_{c_2})K_B/(1-2K_B)$, მუდმივი $K_2 = 5.0\times 10^3$ და სინათლის UV-თანხვედრა $c_t = 2.0$ **ერთი დარტყმით აუქმებს**: (ა) ვეილის მე-4 რიგის მეტრიკულ წარმოებულებს (Ostrogradsky გარდამავალ გარსში), (ბ) თავისუფლად ვარდნილი PG ეთერისა და ლაგრანჟის წერტილების ნულოვან ხვრელებს, (გ) ხელით ჩაწერილ $Q_2^{(K_B)} = 1.2\times 10^{-30}$-ს ($Q_2^{(K_B)} \equiv 0$ ზუსტად!), (დ) `J1738+0333`-ის `+2%` დიპოლურ დაძაბულობას (`200×` მცირდება!) და (ე) `M87*`-ის ფოტონურ სფეროს გარეთ გაჭრილ სპინ-0 ჰორიზონტს (`r_H(0-) = 1.0001 r_s`).
> 2. **შურის დამატების (Schur Complement) ანალიზური დამტკიცება:** ორი არადინამიკური ბმის $(\tilde{\Phi}, V)$ გამორიცხვით მტკიცდება $\mathcal{K}_{\text{red}} \succ 0$ (ნულოვანი მოჩვენება) და $\mathcal{G}_{\text{red}} \succeq 0$ (ნულოვანი ტაქიონი) ყველა რეჟიმში (`El Gordo`-ს ჩათვლით).
> 3. **გულწრფელი `F-1` გადაწყვეტილების კარიბჭე:** ამოღებულია Hu+2000-ის ხელოვნური `min(x³, π/2)` ჩამოჭრა (`T²(1.5) = 1.634×10⁻³`) და ამოხსნილია ზუსტი 3D რადიალური შრედინგერ–პუასონის განტოლება ირმის ნახტომის ორმოში, რაც ღიად აფიქსირებს **`F-1 CRITICAL TENSION`**-ს (`χ` მასის შევიწროება სპირალებსა და `Ly-α`-ს შორის).

---

## 1. `Master Action v4d`-ის სრული ფორმულირება (განუსაზღვრელი სიმბოლოების გარეშე)

$$S_{\text{RefG}}^{(v4d)} = \int d^4x\, e \left\{ -\frac{M_{\text{Pl}}^2}{2}\,\mathbb{T}(e) + \frac{M_{\text{Pl}}^2}{2}\left[ -\frac{K_B}{2} F_{\mu\nu} F^{\mu\nu} - c_2\,\Theta^2 + \lambda(g^{\mu\nu}u_\mu u_\nu + 1) + 2(2 - K_B)\,a^\mu\nabla_\mu\phi - \mathcal{F}_{\text{sp}}(\mathcal{Y}) - (2 - K_B)\,L_H^2\,(D^2\phi)^2 + c_t\,L_H^2\,(D_\mu Q)(D^\mu Q) + K_2\,Q^2 - (2 - K_B)\left(\frac{\phi^4}{2\,\Lambda_{\text{IR}}^2} + \xi_\Theta\,\Theta^2\,\phi^2\right) \right] - \frac{1}{2} g^{\mu\nu}\partial_\mu\chi\,\partial_\nu\chi - \frac{1}{2 L_\Psi^2}\chi^2 - V_{\text{rel}} \right\} + S_{\text{matter}}[\psi, g_{\mu\nu}]$$

**ყველა კოვარიანტული ობიექტის ცხადი განმარტება:**
* $\mathbb{T}(e)$ — ტელეპარალელური ტორსიული სკალარი (გრავიტაციული ტოლფასი $R + \text{სრული დივერგენცია}$);
* $u^\mu$ — ერთეულოვანი დროითი ეთერის ვექტორი ($u_\mu u^\mu = -1$), $F_{\mu\nu} \equiv \nabla_\mu u_\nu - \nabla_\nu u_\mu$, $\Theta \equiv \nabla_\mu u^\mu$, და **$J^\mu \equiv a^\mu \equiv u^\nu\nabla_\nu u^\mu$** (ეთერის 4-აჩქარება — სრულად განსაზღვრული პირველი რიგის ინვარიანტი!);
* $q^{\mu\nu} \equiv g^{\mu\nu} + u^\mu u^\nu$ — $u^\mu$-ზე მართობული სივრცითი მეტრიკა; $D_\mu \equiv q_\mu{}^\nu\nabla_\nu$ (წმინდა სივრცითი წარმოებული $u^\mu$-ს მართობულ ჰიპერსიბრტყეზე), $D^2\phi \equiv q^{\mu\nu}\nabla_\mu(q_\nu{}^\alpha\nabla_\alpha\phi)$ (იძლევა მე-4 **სივრცით** წარმოებულს $\nabla^4\phi$, ხოლო ეთერის გასწვრივ დროითი დინამიკა რჩება **მე-2 რიგის**!), $Q \equiv u^\mu\nabla_\mu\phi$ ($\bar{Q} = 0$ იგივეობრივად), $\mathcal{Y} \equiv q^{\mu\nu}\nabla_\mu\phi\nabla_\nu\phi$;
* $V_{\text{rel}} \equiv M_{\text{Pl}}^2 \Lambda_{\text{rel}} = 3 M_{\text{Pl}}^2 H_0^2 \Omega_{\text{rel},0} = \text{const}$ — ფონური ვაკუუმური/რელაქსაციური მუდმივა (აღრიცხულია როგორც მე-12 ლაგრანჟული მუდმივა);
* არჩეული ინტერპოლაციური ფუნქცია:
  $$\mathcal{F}_{\text{sp}}(\mathcal{Y}) = (2 - K_B)\left[\mathcal{Y} + \int_0^{\mathcal{Y}} s_{\text{gal}}\!\left(\frac{\sqrt{\tilde{\mathcal{Y}}}}{a_0}\right) d\tilde{\mathcal{Y}}\right], \qquad s_{\text{gal}}(y) = \lambda_{\text{gal}}\tanh\!\left(\frac{y\,e^{\sigma_2 y^2}}{\lambda_{\text{gal}}}\right).$$

---

## 2. ველის განტოლებები, შურის მდგრადობა და $c_4(k), \Delta\alpha_2(k)$ გამოყვანა

### 2.1. ეილერ–ლაგრანჟის განტოლებები
1. **$\phi$-ს კოვარიანტული განტოლება** ($\delta S/\delta\phi = 0$, $G_{\text{gal}} = \frac{2}{2-K_B}G_N \approx (1+5\times 10^{-10})G_N$):
   $$\nabla_\mu\!\left[(1 + s_{\text{gal}})D^\mu\phi - a^\mu\right] - L_H^2\,(D^2)^\dagger(D^2\phi) - \frac{\phi^3}{\Lambda_{\text{IR}}^2} - \xi_\Theta\Theta^2\phi - \frac{1}{2-K_B}\nabla_\mu\!\left[\Bigl(K_2 Q - c_t L_H^2\,\nabla_\alpha(q^{\alpha\beta}\nabla_\beta Q)\Bigr)u^\mu\right] = 0,$$
   სადაც $\nabla_\alpha(q^{\alpha\beta}\nabla_\beta Q) = D^2 Q + a^\alpha D_\alpha Q$ (ეთერის აჩქარების წევრი $a^\alpha D_\alpha Q$ აუცილებელია $\int\sqrt{-g}\,(D_\alpha Q)(D^\alpha Q)\,d^4x$-ის ზუსტი კოვარიანტული ვარიაციისას და ქრება სტატიკურ ზღვარში $Q = 0$), ხოლო $(D^2)^\dagger$ არის $D^2$-ის შეუღლებული ოპერატორი $\int\sqrt{-g}\,d^4x$ ზომით (მაგ. არაერთგვაროვან სტატიკურ $ds^2 = -N(x)^2 dt^2 + d\mathbf{x}^2$ მეტრიკაზე $(D^2)^\dagger(D^2\phi) = (N\phi'')''/N \neq \phi''''$; სუსტ სტატიკურ ზღვარში $N \approx 1$ იგი ზუსტად დადის $\nabla^4\phi$-ზე). სუსტ სტატიკურ ველში ($a_i = \partial_i\Phi$, $\nabla^2\Phi = 4\pi G_{\text{gal}}(\rho_b + \rho_\chi) + \nabla^2\phi$) გაყოფით $\Phi = \hat{\Phi} + \phi$ მიიღება:
   $$\nabla^2\hat{\Phi} = 4\pi G_{\text{gal}}(\rho_b + \rho_\chi), \qquad \nabla\cdot\!\left[s_{\text{gal}}\!\left(\frac{|\nabla\phi|}{a_0}\right)\nabla\phi\right] - L_H^2\,\nabla^4\phi - \frac{\phi^3}{\Lambda_{\text{IR}}^2} = 4\pi G_{\text{gal}}(\rho_b + \rho_\chi).$$
2. **$\chi$-ს განტოლება** ($\delta S/\delta\chi = 0$): $\Box\chi - L_\Psi^{-2}\chi = 0$ (ნულოვანი პორტალი $\phi$-სთან).
3. **მეტრიკა და ეთერი** ($\delta S/\delta g_{\mu\nu} = 0$, $\delta S/\delta u^\mu = 0$): აინშტაინ–ეთერის სისტემა მუდმივი $c_1 = K_B$, $c_3 = -K_B$ ($c_{13} \equiv 0 \implies c_T = c_{\text{EA},1} = c$), $c_2^{\text{eff}} = c_2 + (2-K_B)\xi_\Theta\hat{\phi}^2$ და $\phi$-ს კოჰერენტულად ეკრანირებული $c_4(k)$ (*შენიშვნა:* ქვემოთ მოყვანილი მდგრადობის დამტკიცება ეხება გაწრფივებულ რედუცირებულ სისტემას; ზოგად ძლიერად გამრუდებულ ფონზე სრული არაწრფივი მდგრადობა ღიაა).

### 2.2. შურის დამატებით კინეტიკური და გრადიენტული დადებითობის ზუსტი დამტკიცება
ნიუტონის კალიბრაციაში ($ds^2 = -(1+2\Phi)dt^2 + (1-2\Psi)d\mathbf{x}^2$, $u_i = \partial_i V$) ფურიეს სივრცეში ($\omega, k$), გადავდივართ ცვლადზე $\tilde{\Phi} \equiv \Phi - i\omega V$. ორივე არადინამიკური ბმა $\tilde{\Phi}$ და $V$ (რომელთაც დროითი წარმოებულები აღარ აქვთ!) ზუსტად გამოირიცხება ალგებრულად:
$$\tilde{\Phi} = \frac{2\Psi - (2 - K_B)\delta\phi}{K_B}, \qquad V = \frac{i\omega}{k^2}\frac{2 + 3 c_2^{\text{eff}}}{c_2^{\text{eff}}}\,\Psi.$$
უკან ჩასმით ორი ფიზიკური სპინ-0 მოდისთვის $q = (\Psi, \delta\phi)^T$ მიიღება ზუსტი რედუცირებული 2×2 ლაგრანჟიანი $\mathcal{L}^{(2)}_{\text{red}} / (M_{\text{Pl}}^2/2) = \omega^2\,q^\dagger\mathcal{K}_{\text{red}}\,q - k^2\,q^\dagger\mathcal{G}_{\text{red}}\,q$:
$$\mathcal{K}_{\text{red}} = \begin{pmatrix} \dfrac{2(2 + 3 c_2^{\text{eff}})}{c_2^{\text{eff}}} & 0 \\ 0 & K_{2,\text{eff}}(k) \end{pmatrix} \succ 0, \qquad \mathcal{G}_{\text{red}} = \begin{pmatrix} \dfrac{2(2 - K_B)}{K_B} & -\dfrac{2(2 - K_B)}{K_B} \\ -\dfrac{2(2 - K_B)}{K_B} & \dfrac{(2 - K_B)^2}{K_B} + (2 - K_B)(1 + s_{\text{eff}}(k)) \end{pmatrix}.$$
**ზუსტი თეორემა:** ყოველი $0 < K_B < 2$, $c_2^{\text{eff}} > 0$, $K_{2,\text{eff}} > 0$, $s_{\text{eff}} \ge 0$-თვის:
* $\mathcal{K}_{\text{red}}$ დიაგონალურია და მკაცრად დადებითად განსაზღვრული (**ნულოვანი მოჩვენება!**);
* $\det(\mathcal{G}_{\text{red}}) = \dfrac{2(2 - K_B)^2}{K_B}\,s_{\text{eff}}(k) \ge 0$ და $\operatorname{Tr}(\mathcal{G}_{\text{red}}) > 0$ (**ნულოვანი ტაქიონი!**);
* განზოგადებული საკუთრივი მნიშვნელობები ემთხვევა სრულ 4×4 $\det(M) = 0$-ს $\le 1.2\times 10^{-15}$ სიზუსტით.

### 2.3. $c_4(k)$ და $\Delta\alpha_2(k)$-ის ზუსტი გამოყვანა
სტატიკურ ზღვარში ($\omega = 0$) $\delta\mathcal{L}/\delta\phi = 0 \implies \phi = \frac{\Phi}{1 + s_{\text{eff}}(k)}$. ლაგრანჟიანში უკან ჩასმა გვაძლევს:
$$K_B(\nabla\Phi)^2 + 2(2 - K_B)\nabla\Phi\cdot\nabla\phi - (2 - K_B)(1 + s_{\text{eff}})(\nabla\phi)^2 = \left[K_B + \frac{2 - K_B}{1 + s_{\text{eff}}(k)}\right](\nabla\Phi)^2 \implies c_{4,\text{eff}}(k) = \frac{2 - K_B}{1 + s_{\text{eff}}(k)}.$$
ეთერის მიმართ $\mathbf{w}$ სიჩქარით მოძრავ სისტემაში $Q = \mathbf{w}\cdot\nabla\phi = \frac{\mathbf{w}\cdot\nabla\Phi}{1 + s_{\text{eff}}}$, რის შედეგადაც $+\frac{1}{2}K_{2,\text{eff}}Q^2$ იძლევა პრივილეგირებული სისტემის შესწორებას:
$$\Delta\alpha_2(k) = \frac{2\,K_{2,\text{eff}}(k)}{(2 - K_B)(1 + s_{\text{eff}}(k))^2}.$$

---

## 3. პარამეტრების სამი ცალკე ცხრილი (`Master Action v4d`)

### ა) ლაგრანჟული მუდმივები (**12 მუდმივა** + 1 არჩეული ფუნქცია `s_gal(y)`)

| პარამეტრი | მნიშვნელობა | ფიზიკური როლი |
| :--- | :--- | :--- |
| $L_H, \; c_t$ | $30.0\,\text{პს}, \; 2.0$ | UV სივრცითი კოჰერენტულობა და სინათლის UV-თანხვედრა ($c_{s,-}^{\text{UV}} = 1.000\,c$) |
| $\Lambda_{\text{IR}}, \; \xi_\Theta$ | $(10^{-5}\,c^2)\cdot(120\,\text{კპს}), \; 1.5\times 10^6$ | კვარტიკული IR მასშტაბი (1 გაერთიანებული მუდმივა) + გაფართოების სიხისტე |
| $K_B, \; \varepsilon_{c_2}, \; K_2$ | $1.0\times 10^{-9}, \; 0.002, \; 5.0\times 10^3$ | მუდმივი აინშტაინ–ეთერისა და $\phi$-ს დროითი ბმები (**ნულოვანი გადამრთველი!**) |
| $a_0, \; \sigma_2, \; \lambda_{\text{gal}}$ | $1.2\times 10^{-10}\,\text{მ/წმ}^2, \; 0.55, \; 250$ | გალაქტიკური RAR პოლარიზაცია |
| $L_\Psi$ | $3.0\,\text{პს}$ ($m_\Psi = 2.1316\times 10^{-24}\,\text{ეV}$) | მინიმალურად ბმული სკალარული კონდენსატი $\chi$ |
| $V_{\text{rel}}$ | $3 M_{\text{Pl}}^2 H_0^2 \Omega_{\text{rel},0}$ | ფონური კოსმოლოგიური მუდმივა ($\Omega_{\text{rel},0} = 0.68991$) |
| *არჩეული ფუნქცია* | $s_{\text{gal}}(y) = \lambda_{\text{gal}}\tanh(y e^{\sigma_2 y^2}/\lambda_{\text{gal}})$ | *ფუნქციური ფორმის არჩევანი (ნულოვანი გადამრთველი ფუნქცია!)* |

### ბ) კოსმოლოგიური ფონური შესატანები (სტანდარტული Planck 2018)
$\Omega_{\chi,0} = 0.261$, $\Omega_{b,0} = 0.049$, $H_0 = 67.4\,\text{კმ/წმ/მპს}$, $T_{\text{CMB}} = 2.7255\,\text{K}$, $N_{\text{eff}} = 3.044 \implies \Omega_{r,0} = 9.20648\times 10^{-5}$ (ერთიანი `00`-სა და `06`-ში!), $n_s = 0.965$, $\sigma_8 = 0.811$.

### გ) ადგილობრივი ასტროფიზიკური/ადრონული შესატანები
მოდულებში ცალკე მითითებულია `M/L` (`04`), გროვების `NFW` პარამეტრები (`05`), ტომრის მოდელის $B, Z_0, \alpha_s$ და `ν = 6.2` (`07`).

---

## 4. `verify_master_action.py`-ის 8-კარიბჭიანი შედეგები (`Master Action v4d`)

| კარიბჭე | შედეგი (`Master Action v4d`) | კატეგორია / სტატუსი |
| :--- | :--- | :---: |
| **Gate 1 (შურის 7-DOF მდგრადობა, `El Gordo`-ს ჩათვლით)** | $\min(\mathcal{K}) \ge 1.98\times 10^3 > 0$, $\min(\mathcal{G}) \ge 0$, `det_err <= 1.2e-15`, `M87* c_{s,-}=0.99995 c` | **`CONSISTENCY: PASS`** |
| **Gate 2 (ზუსტი PPN, ნულოვანი გადამრთველი)** | $\alpha_1 = -4.02\times 10^{-9}$, $\alpha_2(\text{stat}) = +6.20\times 10^{-12}$, $\alpha_2(\text{MW}) = -4.98\times 10^{-10} < 2\times 10^{-9}$ | **`CONSISTENCY: PASS`** |
| **Gate 3 (3 ორმაგი პულსარი, ერთიანი `00/02` ფორმულა)** | `B1913` `1.06σ`, `J0737` `0.59σ`, `J1738` (`1σ=0.125`) `0.56σ` (`dip = 8.82e-5` — იდენტურია `02`-თან!) | **`CONSISTENCY: PASS`** |
| **Gate 4A — BBN/CMB ($\chi$)** | $z_{\text{osc}} = 226{,}952$, $z_{\text{eq}} = 3{,}366$, ჩამოუჭრელი Hu+2000: $T^2(0.2/0.3) = 0.99994 / 0.99920$ | **`CONSISTENCY: PASS`** |
| **Gate 4A — `F-1` MW ჩავარდნა & `L_Ψ` სკანი** | ჩამოუჭრელი $T^2(1.5) = 1.634\times 10^{-3}$; **$M_\chi(<10)/M_b(<10) = 0.140$ (`0.10 M_b`) და `1.163` (`0.75 M_b`)** (`> 10%` ორივე, `10%` ზღვარი `0.0717 M_b`-ზე!); `rho(8kpc)=0.0276/0.1766 GeV/cm^3` (`dt_PTA=151.9/971.9 ns`, < EPTA `~0.3`); წვრილბადიანი 5-წ. `L_Ψ` სკანი (`0.035..64.3 kpc`) | **`STRUCTURAL CRITICAL TENSION`** |
| **Gate 4B (NS, M87*, TON 618, Bullet $\lambda_{\text{dB}}$)** | NS $\Delta\alpha_2 = 3.36\times 10^{-28}$, `M87* r_H(0-) = 1.0001 r_s`, TON 618 $\alpha_\chi = 1.05\times 10^{-3}$, Bullet `1.26 kpc` | **`CONSISTENCY: PASS`** |
| **Gate 5 (Cassini $Q_2$ სკალარული ზედა შეფასება, $Q_2^{(K_B)} \equiv 0$)** | $|Q_2|_{\text{est}} = 1.44\times 10^{-34}\,\text{წმ}^{-2}$ (სფერული/კვალის შეფასება; ანიზოტროპული 3D $Q_{ij}$ ღიაა), Saturn `0.0052 mas/cy` | **`CONSISTENCY: PASS`** |
| **Gate 6 (ანალიზური RAR vs მაკგო)** | RMS = `0.0373 dex`, max = `0.0629 dex`, `x=1e-4` ratio = `1.0100` (რეალური 164-გალაქტიკიანი SPARC იხ. `04`-ში) | **`CONSISTENCY: PASS`** |
| **Gate 7 & 8 (BBN & რელაქსაცია)** | BBN $|\delta G/G| = 2.01\times 10^{-9}$, $z_{\text{eq}} = 3{,}366$, $p: 0.3347 \to 0.3981 \to 0.5290 \to 0.9934$ | **`CONSISTENCY: PASS`** |
