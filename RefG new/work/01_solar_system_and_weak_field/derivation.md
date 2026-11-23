# 01. მზის სისტემა, სუსტი ველი, ზუსტი PPN და კასინის $Q_2$ გამოყვანა (`Master Action v4c`)

**სექტორი:** `work/01_solar_system_and_weak_field` (LOD 300 — ფაზა 2A, სინქრონიზებულია `Master Action v4c`-ზე)  
**ბაზისი:** [00_master_action_and_geometry/derivation.md](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/00_master_action_and_geometry/derivation.md) (`Master Action v4c`)  
**ვერიფიკაციის სკრიპტი:** [verify_solar_system_ppn.py](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/01_solar_system_and_weak_field/verify_solar_system_ppn.py)

---

## 1. რეჟიმი 1-ის ეკრანირება (`Master Action v4c`) და ზუსტი არაწრფივი PPN

მზის სისტემის მასშტაბებზე ($r \le 30.1\,\text{ა.ე.} \ll R_{\text{tr}}^\odot = 312.6\,\text{ა.ე.} \ll L_H = 30.0\,\text{პს}$):
* $1 - \chi(w) = e^{-w^4} \equiv 0 \implies$ `v4c`-ის გაფართოების წევრი $(1-\chi(w))\xi_\Theta \Theta^2 \phi^2 \equiv 0$ ზუსტად ($\Delta c_2(\text{Reg 1}) = 0$, ნულოვანი გამტარი სფერო!); $\bar{Q} = 0 \implies \Delta c_4^{(DQ)} = 0$, $\rho_{\phi,\odot} = 0$.
* $c_1 = K_B^{(1)} = 2.0\times 10^{-7}$, $c_2 = 2.0040\times 10^{-7}$, $c_3 = -K_B^{(1)}$ ($c_{13} = 0$), $c_4(\text{Sat}) = 4.80\times 10^{-12}$, $c_{14} = 2.00005\times 10^{-7}$.
* **DOP853 არაწრფივი ODE:** $\gamma_{\text{num}} = 0.999999999987$ ($|\gamma-1| = 1.28\times 10^{-11}$), $\beta_{\text{num}} = 0.999999973679$ ($|\beta-1| = 2.63\times 10^{-8}$), $\alpha_1 = -8.0002\times 10^{-7}$, $\alpha_2^{\text{exact}} = -1.9237\times 10^{-10}$ ($10.4\times$ დაბალი $2\times 10^{-9}$-ზე!).

---

## 2. კასინის $Q_2$ (ზუსტი $|\phi_{\text{MW}}| = 1.70\times 10^{-6}\,c^2$ [W2]) და სატურნის პერიჰელიუმი

1. **UV კოჰერენტულობა ($L_H = 30\,\text{პს}$):** $\dot{\varpi}_{\text{Sat}} = \mathbf{0.0052\,\text{mas/cy} \ll 0.4\,\text{mas/cy}}$ ($77\times$ მარაგი), $Q_2^{(\text{pol})} = 7.23\times 10^{-41}\,\text{წმ}^{-2}$.
2. **`v4c` კვარტიკული IR + კოსმოსური $\Theta_0$ ზღვარი:** ზუსტი ირმის ნახტომის პოტენციალით $|\phi_{\text{MW}}| = 1.70\times 10^{-6}\,c^2$ (`W2` გასწორებულია!), $Q_2^{(\text{IR}+\Theta)} = \frac{|\phi_{\text{MW}}|^3}{3\Lambda_{\text{IR}}^2} + \frac{k_{\Theta,0}^2 |\phi_{\text{MW}}|}{3} \le \mathbf{1.44\times 10^{-34}\,\text{წმ}^{-2}}$ (**$1.5\times 10^7\times$ დაბალი კასინიზე!**).
3. **ჯამური კასინის $Q_2$:** $Q_2^{(K_B)} \approx 1.2\times 10^{-30} \implies$ **$|Q_2|_{\text{tot}} = 1.20\times 10^{-30}\,\text{წმ}^{-2}$ ($1{,}833\times$ მარაგი!)**.
4. **ტალღური კონდენსატი $\chi$:** $\rho_{\chi,\odot} \le 2.23\times 10^{-27}\,\text{კგ/მ}^3$ ($5\times 10^9\times$ დაბალი Pitjeva-ზე!), NANOGrav PTA `dt = 6.87e-3 ns << 100 ns`.

---

## 3. `verify_solar_system_ppn.py`-ის შეჯამებული ცხრილი (`Master Action v4c`)

| ტესტი | `Master Action v4c` შედეგი | დაკვირვებითი ზღვარი | სტატუსი |
| :--- | :--- | :--- | :---: |
| $\gamma_{\text{PPN}}$ / $\beta_{\text{PPN}}$ (არაწრფივი ODE) | $|\gamma-1|=1.28\times 10^{-11}$ / $|\beta-1|=2.63\times 10^{-8}$ | $< 2.3\times 10^{-5}$ / $< 8.0\times 10^{-5}$ | **PASS** |
| $\alpha_1$ / $\alpha_2^{\text{exact}}$ | $-8.00\times 10^{-7}$ / $-1.9237\times 10^{-10}$ | $< 4\times 10^{-5}$ / $< 2\times 10^{-9}$ | **PASS** |
| **კასინის $Q_2$ ($L_H$ + $\Lambda_{\text{IR}}$ + $\Theta_0$ + $K_B$)** | **$1.20\times 10^{-30}\,\text{წმ}^{-2}$** ($Q_2^{\text{IR}+\Theta} \le 1.44\times 10^{-34}$) | $< 2.2\times 10^{-27}\,\text{წმ}^{-2}$ | **PASS** |
| **სატურნის პერიჰელიუმი ($L_H$)** | **$0.0052\,\text{mas/cy}$** ($\delta g = 7.74\times 10^{-17}\,\text{მ/წმ}^2$) | $< 0.4\,\text{mas/cy}$ | **PASS** |
| 7-DOF სპექტრი [G1] / BBN | $c_T = c_{\text{EA},1} = c_\chi^{\text{UV}} = c$, $c_{s,+} = 1.0010\,c$ / BBN $0.60\%$ | ნულოვანი ჩერენკოვი / $< 1\%$ | **PASS** |
| სინათლის გადახრა / მერკური / GPS | $1.7512''$ / $42.98''/\text{ს.}$ / $+45.72\,\mu\text{წმ/დღე}$ | $1.7512''$ / $42.98\pm 0.04$ / $+45.85$ | **PASS** |
| $\rho_{\phi,\odot}$ / $\rho_{\chi,\odot}$ / PTA $2\omega$ | `0` / $2.23\times 10^{-27}\,\text{კგ/მ}^3$ / `6.87e-3 ns` | Pitjeva $< 1.1\times 10^{-17}$ / $< 100\,\text{ns}$ | **PASS** |
| **ყველა 7 პლანეტა** | $7.73\times 10^{-17} \to 7.99\times 10^{-17}\,\text{მ/წმ}^2$ | $< 10^{-11}\text{–}2\times 10^{-10}\,\text{მ/წმ}^2$ | **PASS (7/7)** |
| რეგრესია: SPARC RAR (6 დეკადა) | RMS = $0.0373\,\text{dex}$ | $< 0.04\,\text{dex}$ | **PASS** |
