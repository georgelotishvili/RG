# 04. გალაქტიკები: SPARC RAR, 2D შერეული PDE ($L_H, \Lambda_{\text{IR}}$), რენცოს წესი, NGC 4550, EFE, ფართო ორმაგები და NGC 2419 (`Master Action v4d`)

**სექტორი:** `work/04_galaxies_rar_and_vortices` (LOD 300 — სრულად სინქრონიზებულია `Master Action v4d` Zero-Switch მოქმედებაზე)  
**ბაზისი:** [00_master_action_and_geometry/derivation.md](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/00_master_action_and_geometry/derivation.md) (`Master Action v4d`: $a_0 = 1.2\times 10^{-10}\,\text{მ/წმ}^2$, $L_H = 30.0\,\text{პს}$, $c_t = 2.0$, $\Lambda_{\text{IR}} = (10^{-5}\,c^2)\cdot(120\,\text{კპს})$, $\xi_\Theta = 1.5\times 10^6$, $L_\Psi = 3.0\,\text{პს}$, მუდმივი $K_B = 1.0\times 10^{-9}$, ნულოვანი ვეილის გადამრთველი $\implies G_{\text{gal}}/G_{\text{sol}} = 1.000000$ ზუსტად!)  
**ვერიფიკაციის სკრიპტი:** [verify_galaxies.py](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/04_galaxies_rar_and_vortices/verify_galaxies.py)

---

## 1. გალაქტიკური 2D შერეული ბიჰარმონიული+AQUAL+კვარტიკული განტოლებები (`Master Action v4d`)

სტატიკურ ვირიალიზებულ გალაქტიკებში ($\Theta = 0$, პორტალი $= 0$, $G_{\text{gal}} = G_{\text{sol}}$ ზუსტად):
$$\nabla^2 \hat{\Phi} = 4\pi G_{\text{gal}}\rho_{\text{bar}}, \qquad \nabla\cdot\!\left[s_{\text{gal}}\!\left(\frac{|\nabla\varphi|}{a_0}\right)\nabla\varphi\right] - L_H^2\,\nabla^4\varphi - \frac{\varphi^3}{\Lambda_{\text{IR}}^2} = 4\pi G_{\text{gal}}\rho_{\text{bar}}.$$

* **პირობითობის გაფრთხილება (`F-1` — კრიტიკული დაძაბულობა `00`-ში):** ქვემოთ მოყვანილი SPARC შედეგი ითვლება სუფთა ბარიონულ სიმკვრივეზე ($\rho_\chi = 0$ გალაქტიკაში). `00`-ის ზუსტმა 3D შრედინგერ–პუასონის გამოთვლამ აჩვენა, რომ თავისუფალი მინიმალურად ბმული $\chi$ ველი $L_\Psi = 3.0\,\text{პს}$-ზე გროვდება ირმის ნახტომში (`M_chi(<10 kpc)/M_b = 0.084–0.697`). შესაბამისად, SPARC-ის **`[RefG DATA PASS]`** სტატუსი ოფიციალურად არის **პირობითი `F-1`-ზე** (თუ მომავალი თეორია დააზუსტებს $\chi$-ს სექტორს ან სპირალებში დაგროვების მექანიზმს).
* **ზუსტი კვარტიკული EFE ჯვარედინი წევრები:** გარე ველში $\varphi_{\text{tot}} = \varphi_{\text{ext}} + \delta\varphi$ კვარტიკული პოტენციალი იშლება სრულად:
  $$(\varphi_{\text{ext}} + \delta\varphi)^3 - \varphi_{\text{ext}}^3 = 3\varphi_{\text{ext}}^2\,\delta\varphi + 3\varphi_{\text{ext}}\,\delta\varphi^2 + \delta\varphi^3,$$
  რაც იაკობიანში იძლევა $3(\varphi_{\text{ext}} + \delta\varphi)^2 \ge 0$ (მკაცრად დადებითად განსაზღვრული ენერგეტიკული ფუნქციონალი!).

---

## 2. რეალური 175-გალაქტიკიანი SPARC კატალოგი (`2,803` რეალური წერტილი `164` ხარისხიან გალაქტიკაზე)

| მოდელი | სრული SPARC RAR RMS (`dex`) | საშუალო გადახრა (`dex`) | გარე რადიუსების სიჩქარის ნაშთი (`124` გალაქტიკა) | სტატუსი |
| :--- | :---: | :---: | :---: | :---: |
| **მხოლოდ ნიუტონის ბარიონები** ($\Upsilon_d = 0.5, \Upsilon_b = 0.7$) | `0.5175 dex` | `+0.4322 dex` | ჩავარდნა | — |
| **McGaugh-ის ემპირიული RAR** | `0.1441 dex` | `-0.0082 dex` | — | საყრდენი |
| **RefG `Master Action v4d`** ($\Upsilon_d = 0.5, \Upsilon_b = 0.7$) | **`0.1540 dex`** | `-0.0561 dex` | **`0.0757 dex`** | **`[RefG DATA PASS — პირობითი F-1-ზე]`** |
| **RefG `v4d` + 2D შიდა დისკის კურლ-შესწორება** (`R<=3 kpc, g_bar>a0`: `225/2803 = 8.0%`) | **`0.1520 dex`** | `-0.0505 dex` | — | **გამოყენების არეალის შემოწმება** |
| **RefG `Master Action v4d`** (SPS $\Upsilon_d = 0.40, \Upsilon_b = 0.60$) | **`0.1465 dex`** | **`-0.0090 dex`** | — | McGaugh: `0.1526 dex` |

*შენიშვნა `TEST 2`-ზე:* `0.0757 dex` არის გარე რადიუსებზე (ბოლო 3 წერტილი) დაკვირვებულ და `v4d`-ის მიერ ნაწინასწარმეტყველებ სიჩქარეთა ლოგარითმული ნაშთი `log10(V_obs / V_v4d)` და არა დამოუკიდებელი $M_b$-BTFR რეგრესია.
* 4 საჩვენებელი გალაქტიკა: `DDO154` (`51.8` vs `48.2 km/s`, `RMS = 5.6`), `NGC2403` (`132.3` vs `136.0 km/s`, მედიანა `2.2%`), `NGC3198` (`174.2` vs `157.0`), `NGC2841` (`281.0` vs `323.0`).

---

## 3. ზუსტი 2D შერეული PDE (`solve_2d_axisym`), NGC 4550, EFE, ფართო ორმაგები და NGC 2419

* **დისკი, რენცოს წესი და პოლარული რგოლი (51 იტერაცია, `diff = 9.8e-8`):** $L_H = 30\,\text{პს}$ წანაცვლება `max |dV/V| = 0.0151%`; 2D კურლ-ჩახშობა ($R = 2\,\text{კპს}$) `104.8` vs `113.6 km/s` (`-7.7%`); რენცოს HI რგოლი `+5.61 -> +6.22 km/s`; პოლარული რგოლი `158.9` vs `182.7 km/s` (`0.870`).
* **NGC 4550 (`c13 = 0` თეორემა):** ორი ურთიერთსაწინააღმდეგოდ მბრუნავი დისკისთვის `v4d` (`M* = 1.5e10 M_sun`) იძლევა სიმეტრიულ `±124.3 km/s` სიჩქარეს (Coccato+2013 დაკვირვებით ორ დისკს განსხვავებული პროფილები აქვს: `~140` და `~110–118 km/s` არათანაბარი მასური წილების გამო); გრავიტომაგნიტური წრფივი ბმა $= 0$, ხოლო არაწრფივი/GR ნაშთი $|\Delta v| \sim 6.11\times 10^{-5}\,\text{კმ/წმ}$ (`[CONSISTENCY]`).
* **Crater II, SPARC EFE და კლასიკური MW ჯუჯები (ზუსტი კვარტიკული EFE ჯვარედინი წევრებით და რიცხვითი σ-სტატუსებით):**
  * `SPARC` გარე დისკის EFE (`35.6 kpc`): `161.5 -> Field 161.1 (-0.2%) | Cluster 146.5 (-9.3%)` (`[CONSISTENCY]`).
  * `Crater II` იზოლირებული ($L_H=0$): `3.99 km/s` (მილგრომის ზუსტი `3.98 km/s`), `v4d`: `3.85 km/s`; MW EFE: **`1.22 km/s`** ($\Upsilon_*=2 \implies \mathbf{3.6\sigma}$ vs `2.3 ± 0.3` **`[CRITICAL TENSION]`**) და **`1.73 km/s`** ($\Upsilon_*=4 \implies \mathbf{1.9\sigma}$ **`[MARGINAL/TENSION]`**).
  * `Fornax`: `10.73` vs `11.7 ± 0.9` (**`1.1σ` `[CONSISTENCY]`**); `Leo T`: `3.61` vs `7.5 ± 1.6` (**`2.4σ` `[TENSION]`**); `Sculptor`: `5.03` vs `9.2 ± 1.1` (**`3.8σ` `[CRITICAL TENSION]`**); `Sextans`: `1.53` vs `7.9 ± 1.3` (**`4.9σ` `[CRITICAL TENSION]`**); `Draco`: `1.90` vs `9.1 ± 1.2` (**`6.0σ` `[CRITICAL TENSION]`**).
* **Gaia DR3 ფართო ორმაგები (`1–30 kAU`, 2D PDE `diff = 6.5e-8`):** $v/v_N(G_{\text{gal}}) = \mathbf{1.000001\text{–}1.000008}$ (`G_gal/G_sol = 1.000000`, ანიზოტროპია $\le 2.0\times 10^{-6}$, `[CONSISTENCY]` Banik+2024-თან!).
* **NGC 2419 (`Plummer a_p = 20 pc`, 2D PDE, vs Ibata+2011 `4.1 ± 0.5 km/s`):** ნიუტონური `4.35`, სტანდარტული AQUAL `6.50` (**`4.8σ`**) $\to$ **`v4d` `5.34 km/s` (`2.5σ` `[TENSION]` — ნაწილობრივი შერბილება $L_H = 30\,\text{პს}$-ით; `5 pc: 1.057x`, `20 pc: 1.104x`, `80 pc: 1.628x`)**.
