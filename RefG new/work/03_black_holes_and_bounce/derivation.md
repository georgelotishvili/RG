# 03. შავი ხვრელები, ჰორიზონტი და ადგილობრივი პლანკის პიქსელის ასხლეტა — გამოყვანა (`Master Action v4c`)

**სექტორი:** `work/03_black_holes_and_bounce` (LOD 300 — ფაზა 2C, სინქრონიზებულია `Master Action v4c`-ზე)  
**ბაზისი:** [00_master_action_and_geometry/derivation.md](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/00_master_action_and_geometry/derivation.md) (`Master Action v4c`: $L_H = 30.0\,\text{პს}, c_t = 4.0$, $\Lambda_{\text{IR}} = (10^{-5}\,c^2)\cdot(120\,\text{კპს}), \xi_\Theta = 1.5\times 10^6$, $\mathcal{I}_{\text{crit}} = 1.0\times 10^{-37}\,\text{მ}^{-2}$, $K_B^{(1)} = 2.0\times 10^{-7}$, $c_2^{(1)} = \frac{1.002\,K_B^{(1)}}{1-2K_B^{(1)}}$, $\bar{Q} = 0$, მინიმალურად ბმული $\chi$ [$L_\Psi = 3.0\,\text{პს}$, ნულოვანი პორტალი!])  
**ვერიფიკაციის სკრიპტი:** [verify_black_holes.py](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/03_black_holes_and_bounce/verify_black_holes.py)

---

## 1. ვეილის რეჟიმი 1, კოჰერენტული ეკრანირება, $\rho_\phi \equiv 0$ და 7-DOF ჰორიზონტების იერარქია

ყველა ასტროფიზიკური შავი ხვრელის ჰორიზონტზე ($10\,M_\odot \to \text{TON 618}\ 6.6\times 10^{10}\,M_\odot$) $w_H = \sqrt{12}/(r_s^2\mathcal{I}_{\text{crit}}) \in [9.12\times 10^8, 3.97\times 10^{28}] \implies 1 - \chi(w_H) = e^{-w_H^4} \equiv 0$, ხოლო კოჰერენტულობის ჩახშობაა $(r_s / L_H)^2 \in [1.0\times 10^{-27}, 4.4\times 10^{-8}]$.
* **კონდენსატური აკრეციული აფეთქების სრული გაქრობა (`v3c n=14 → v4c`):** $\bar{Q} = 0 \implies \rho_\phi \equiv 0$ იგივეობრივად ყველა შავი ხვრელის გარშემო (`0` საჭიროება ვეილის ეკრანირებისა კონდენსატზე!).
* **ტალღური კონდენსატი $\chi$ ($L_\Psi = 3.0\,\text{პს}$):** გრავიტაციული შეწყვილების პარამეტრი $\alpha_\chi = r_s / (2 L_\Psi)$ არის:
  * $10\,M_\odot$ BH: $1.60\times 10^{-13}$; GW150914 ($62\,M_\odot$): $9.89\times 10^{-13}$; Sgr A*: $6.62\times 10^{-8}$; M87*: **$1.04\times 10^{-4}$**; TON 618 ($6.6\times 10^{10}\,M_\odot$): **$1.05\times 10^{-3} \ll 0.05$** $\implies$ ნულოვანი სუპერგამოსხივება და ნულოვანი სკალარული თმა სამყაროს უმძიმეს კვაზარზეც!
* **მულტი-ჰორიზონტების იერარქია `Master Action v4c`-ში (ზუსტი $4\times 4$ დეტერმინანტით + $\chi$, M87*-ზე):**
  * სპინ-2 ტენზორი ($c_T = c$): $r_{H,2} = 1.000000\,r_s$;
  * სპინ-1 ვექტორი ($c_{\text{EA},1} = c$): **$r_{H,1} = 1.000000\,r_s$** (ემთხვევა მეტრიკულ ჰორიზონტს!);
  * ტალღური კონდენსატი $\chi$ ($c_\chi^{\text{UV}} = c$): **$r_{H,\chi} = 1.000000\,r_s$** (ემთხვევა მეტრიკულ ჰორიზონტს!);
  * სწრაფი სპინ-0 ($c_{s,+} = 1.001507\,c \ge c$ [G1]): **$r_{H,0+} = 0.996992\,r_s$ (მკაცრად ჰორიზონტის შიგნით!)**;
  * ნელი სპინ-0 ($c_{s,-} = 0.437244\,c$ M87*-ზე): $r_{H,0-} = 5.230612\,r_s$ (M87*), ხოლო მატერიასთან ბმა ჩახშობილია $(r_s / L_H)^2 \le 4.3\times 10^{-10}$-ით ($10^{-27}$ ვარსკვლავურ BH-ზე!).

---

## 2. სტატიკური vs. რეგულარული BJS შტო (N5), EHT ჩრდილები და LIGO რინგდაუნი

1. **სტატიკური ($u^r = 0$) Eling–Jacobson-ის საეტალონო შტო ($c_{14}^{\text{M87*}} = 2.0086\times 10^{-7}$, $\Delta c_4^{(DQ)} = 0$):**
   $$\frac{r_{\text{ph}}}{M} = 3.0000000325, \qquad \frac{b_{\text{crit}}}{M} = 5.1961524484 \implies \frac{\Delta b_{\text{crit}}}{b_{\text{GR}}} = +4.95\times 10^{-9}.$$
2. **რეგულარული ჩამვარდნილი Barausse–Jacobson–Sotiriou (2011) შტო ($u^r < 0$, $c_2 \ne 0$):** რეგულარული გარე მეტრიკული უკუზემოქმედება $\mathcal{O}(c_2) \sim \frac{9}{4}c_2^{(1)} = 4.51\times 10^{-7}$ ($0.00005\%$, ნარჩუნდება $99.999955\%$ ვაკუუმური მიზიდვა!).

* **M87* ჩრდილი:** $39.69\,\mu\text{as}$ (EHT: $42 \pm 3\,\mu\text{as}$; BJS წანაცვლება $< 2\times 10^{-5}\,\mu\text{as}$) → **PASS**;
* **Sgr A* ჩრდილი:** $52.06\,\mu\text{as}$ (EHT: $51.8 \pm 2.3\,\mu\text{as}$; BJS წანაცვლება $< 3\times 10^{-5}\,\mu\text{as}$) → **PASS**;
* **GW150914 რინგდაუნი ($M_f = 62\,M_\odot, z = 0.09, a_* = 0.67$):** $f_{220} = 249.9\,\text{Hz}$ (LIGO: $\sim 251\,\text{Hz}$, BJS წანაცვლება $\le 0.00005\%$, ექოს გარეშე) → **PASS**.

---

## 3. შიდა კოლაფსი და ადგილობრივი პლანკის „პიქსელის“ დინამიკური ასხლეტა

ოპენჰაიმერ–სნაიდერის შიდა სფეროს ფენომენოლოგიური პლანკის პიქსელის დინამიკა ($\rho_{\text{Pl}} = \frac{c^5}{\hbar G^2}$):
$$\left(\frac{dR}{d\tau}\right)^2 = \frac{2 G M}{R}\left(1 - \frac{\rho}{\rho_{\text{Pl}}}\right) = \frac{2 G M}{R}\left(1 - \frac{R_{\text{min}}^3}{R^3}\right), \qquad R_{\text{min}} = \left(\frac{3 M}{4\pi \rho_{\text{Pl}}}\right)^{1/3} \gg l_{\text{Pl}}.$$
* **DOP853 ODE (`verify_black_holes.py`):** $u_{\min} = 1.00000000$, მობრუნების სიჩქარე $-2.175\times 10^{-12}$, ჰამილტონიანის ცდომილება $1.26\times 10^{-12}$ → **PASS**.
* **$10\,M_\odot$ BH:** $R_{\text{min}} = 9.73\times 10^{-23}\,\text{მ}$, $\Delta\tau_{\text{int}} = 0.131\,\text{მწმ}$, გარე მასშტაბი $1.4\times 10^{27}\text{–}2.1\times 10^{70}\,\text{წელი}$; **M87*:** $\Delta\tau_{\text{int}} = 8.54\times 10^4\,\text{წმ} \approx 23.7\,\text{საათი}$; **PBH ($2\times 10^{23}\,\text{კგ}$):** ტუნელირება $\sim 1.4\times 10^{11}\,\text{წელი}$ (ღია ჰიპოთეზა).
