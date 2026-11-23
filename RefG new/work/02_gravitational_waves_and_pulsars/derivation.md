# 02. გრავიტაციული ტალღები და ორმაგი პულსარები — გამოყვანა (`Master Action v4c`)

**სექტორი:** `work/02_gravitational_waves_and_pulsars` (LOD 300 — ფაზა 2B, სინქრონიზებულია `Master Action v4c`-ზე)  
**ბაზისი:** [00_master_action_and_geometry/derivation.md](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/00_master_action_and_geometry/derivation.md) (`Master Action v4c`: $L_H = 30.0\,\text{პს}, c_t = 4.0$, $\Lambda_{\text{IR}} = (10^{-5}\,c^2)\cdot(120\,\text{კპს}), \xi_\Theta = 1.5\times 10^6$, $\mathcal{I}_{\text{crit}} = 1.0\times 10^{-37}\,\text{მ}^{-2}$, $K_B^{(1)} = 2.0\times 10^{-7}$, $c_2^{(1)} = \frac{1.002\,K_B^{(1)}}{1-2K_B^{(1)}}$, $K_{2,\text{bare}}^{(1)} = 1.5\times 10^{10}$, $\bar{Q} = 0$, მინიმალურად ბმული $\chi$ [$L_\Psi = 3.0\,\text{პს}$, ნულოვანი პორტალი!])  
**ვერიფიკაციის სკრიპტი:** [verify_gw_and_pulsars.py](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/02_gravitational_waves_and_pulsars/verify_gw_and_pulsars.py)

---

## 1. ნეიტრონული ვარსკვლავის დაცვა ($L_H$ კოჰერენტულობა + $\bar{Q}=0$) და 7-DOF სპექტრი

$1.4\,M_\odot$ ნეიტრონულ ვარსკვლავზე ($R = 12\,\text{კმ}$):
* ვეილის ინვარიანტია $w_{\text{NS}} = 8.29\times 10^{28} \implies 1 - \chi(w_{\text{NS}}) = e^{-w_{\text{NS}}^4} \equiv 0$; $\bar{Q} = 0 \implies \Delta c_4^{(DQ)} = 0.0$ და $\rho_\phi \equiv 0$ ზუსტად!
* ზედენადი კოჰერენტულობის რიცხვია $(k_{\text{NS}} L_H)^2 = (L_H / R)^2 = 5.95\times 10^{27}$, რაც სკალარულ პრეცესიულ წანაცვლებას თრგუნავს **$\Delta\alpha_2(\text{NS}) = 3.36\times 10^{-28}$**-მდე (19 რიგით დაბალი მილიწამიანი პულსარების $1.6\times 10^{-9}$ ზღვარზე!).
* მინიმალურად ბმული ტალღური კონდენსატი $\chi$ ($L_\Psi = 3.0\,\text{პს}$): გრავიტაციული შეწყვილება $\alpha_\chi(\text{NS}) = r_s/(2 L_\Psi) = 2.23\times 10^{-14} \approx 0$ (ნულოვანი სკალარული თმა); NANOGrav PTA $2\omega$ დროითი ნარჩენი `dt = 6.87e-3 ns << 100 ns`!

ორმაგი პულსარების გამოსხივების ტალღურ რიცხვზე ($k_{\text{rad}} = 2\omega_{\text{orb}} / c_{s,-} \implies k_{\text{rad}} L_H \in [1.8\times 10^6, 6.2\times 10^6]$), `Master Action v4c`-ის ზუსტი წრფივი **7-DOF სპექტრია**:
1. **სპინ-2 ტენზორი ($h_+, h_\times$, 2 DOF):** $c_T = 1.000000000000000\,c$ (ზუსტი GW170817 PASS!).
2. **სპინ-1 ვექტორი ($\delta u_i^\perp$, 2 DOF):** $c_{\text{EA},1} = 1.000000000000000\,c$ (**ნულოვანი სპინ-1 ჩერენკოვი!**).
3. **ტალღური კონდენსატი ($\chi$, 1 DOF):** $c_\chi^{\text{UV}} = 1.000000000000000\,c$ (მინიმალურად ბმული, $Z_\chi \equiv 1$, ნულოვანი პორტალი/ფლოკე/ჩერენკოვი!).
4. **სპინ-0 შეჭიდული სკალარები (2 DOF, $4\times 4$ ჰერმიტული ფესვები [G1]):** $c_{s,+}^{(1)} = 1.001000\,c \ge c$ (**ნულოვანი EA სპინ-0 ჩერენკოვი**, ფოლიაციურად კაუზალური!), $c_{s,-}^{(1)} = 0.707054\,c$ (ჩერენკოვ-უსაფრთხო $(k L_H)^{-2}$-ით: $L_{\text{loss}} \sim 6\times 10^{52}\,\text{მპს}$!).

---

## 2. $k_{\text{rad}} L_H$ კვადრუპოლი და 8×-გასწორებული პულსარის დიპოლი

1. **ოპტიკური თეორემის ზუსტი სკალარული კვადრუპოლი ($4\times 4$ მოდური შერევის რეზიდუუმით):**
   $$\frac{\dot{E}_{\text{quad},\phi}}{\dot{E}_{\text{GR}}} = \frac{1}{6\,(k_{\text{rad}} L_H)^2\left(1 - c_{s,-}^2 / c_{s,+}^2\right)^2}\left(\frac{c}{c_{s,-}}\right)^5 \le 1.2\times 10^{-12}$$
   *(EA კვადრუპოლი $+\frac{1}{2}c_{14} = +1.00\times 10^{-7}$; `v4c` კვარტიკული $\Lambda_{\text{IR}}$ წვლილი პულსარის ტალღურ რიცხვზე $< 10^{-21}$, ხოლო $(1-\chi(w_{\text{NS}}))\xi_\Theta \Theta^2 \phi^2 \equiv 0$ ზუსტად!)*
2. **ზუსტი 8×-გასწორებული დიპოლური გამოსხივება (Foster 2006 / Yagi et al. 2014):**
   $$\frac{\dot{P}_b}{\dot{P}_b^{\text{GR}}} = A_{\text{quad}} + \frac{5}{48\,c_{14}}\left(\frac{2}{c_{\text{EA},1}^3} + \frac{1}{c_{s,+}^3}\right)(\sigma_A - \sigma_B)^2 \left(\frac{c}{v_{\text{orb}}}\right)^2 \frac{f_{\text{dip}}(e)}{f(e)}, \qquad \sigma_A^{\text{WF}} = \left|\alpha_1 - \frac{2}{3}\alpha_2^{\text{exact}}\right|(0.6\,C_A).$$

### `verify_gw_and_pulsars.py`-ის შედეგები (`Master Action v4c` — მკაცრი $|\text{pred} - \text{obs}| < 2\sigma$ ტესტი)

| ორმაგი პულსარი | $k_{\text{rad}} L_H$ / $\dot{E}_{\text{quad},\phi}/\dot{E}_{\text{GR}}$ | დაკვირვება ($\pm 2\sigma$) | სუსტი ველი ($1.0\times$) | ძლიერი ველი ($1.6\times$) | ხისტი EOS ($2.0\times$) | ვერდიქტი |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Hulse–Taylor B1913+16** | $2.0\times 10^6$ / $9.7\times 10^{-13}$ | $0.9983 \pm 0.0032$ | `1.000002` ($1.06\sigma$) | `1.000005` ($1.07\sigma$) | `1.000008` ($1.07\sigma$) | **PASS (3/3)** |
| **Double Pulsar J0737** | $6.2\times 10^6$ / $9.7\times 10^{-14}$ | $0.999963 \pm 0.000126$ | `1.000008` ($0.72\sigma$) | `1.000021` ($0.92\sigma$) | `1.000032` ($1.10\sigma$) | **PASS (3/3)** |
| **PSR–WD J1738+0333** | $1.8\times 10^6$ / $1.2\times 10^{-12}$ | $0.93 \pm 0.13$ | `1.0079` ($1.20\sigma$) | `1.0201` ($1.39\sigma$) | `1.0314` ($1.56\sigma$) | **PASS (3/3)** |
