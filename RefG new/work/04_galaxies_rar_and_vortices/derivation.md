# 04. გალაქტიკები: SPARC RAR, BTFR, 2D შერეული PDE ($L_H, \Lambda_{\text{IR}}$), რენცოს წესი, NGC 4550, EFE, ფართო ორმაგები და NGC 2419 (`Master Action v4c`)

**სექტორი:** `work/04_galaxies_rar_and_vortices` (LOD 300 — ფაზა 3A, სინქრონიზებულია `Master Action v4c`-ზე)  
**ბაზისი:** [00_master_action_and_geometry/derivation.md](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/00_master_action_and_geometry/derivation.md) (`Master Action v4c`: $a_0 = 1.2\times 10^{-10}\,\text{მ/წმ}^2$, $L_H = 30.0\,\text{პს}$, $c_t = 4.0$, $\Lambda_{\text{IR}} = (10^{-5}\,c^2)\cdot(120\,\text{კპს})$, $\xi_\Theta = 1.5\times 10^6$, $L_\Psi = 3.0\,\text{პს}$ [ნულოვანი პორტალი!], $K_B^{(2)} = 4.0\times 10^{-3} \implies G_{\text{gal}}/G_{\text{sol}} = 1.002004$)  
**ვერიფიკაციის სკრიპტი:** [verify_galaxies.py](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/04_galaxies_rar_and_vortices/verify_galaxies.py)

---

## 1. გალაქტიკური 2D შერეული ბიჰარმონიული+AQUAL+კვარტიკული განტოლებები (`Master Action v4c`)

სტატიკურ ვირიალიზებულ გალაქტიკებში ($\chi(w) = 0, \Theta = 0, T^2(\text{MW}) = 0$, პორტალი $= 0$):
$$\nabla^2 \hat{\Phi} = 4\pi G_{\text{gal}}\rho_{\text{bar}}, \qquad \nabla\cdot\!\left[s_{\text{gal}}\!\left(\frac{|\nabla\varphi|}{a_0}\right)\nabla\varphi\right] - L_H^2\,\nabla^4\varphi - \frac{\varphi^3}{\Lambda_{\text{IR}}^2} = 4\pi G_{\text{gal}}\rho_{\text{bar}}.$$
* **`W1` და `W2` დახურვა:** იზოლირებულ გალაქტიკებში $|\varphi|/c^2 \sim 1.7\times 10^{-6} \ll \Phi_* = 10^{-5}$, რის გამოც კვარტიკული ეკრანირება $25\times$ უფრო რბილია `v4b`-ის წრფივ $L_{\text{IR}} = 200\,\text{კპს}$-ზე: იზოლირებული ირმის ნახტომი რჩება ბრტყელი **`500 kpc`-მდე** (`179.6 / 175.5 / 168.6 / 161.2 / 146.6 km/s`, `06` `TEST 4`), ხოლო გიგანტურ SPARC სპირალებზე (`UGC 09133 @ 108.3 kpc`) წანაცვლება მცირდება `< 1.5%`-მდე!

---

## 2. რეალური 175-გალაქტიკიანი SPARC კატალოგი (2,803 რეალური წერტილი, 0 თავისუფალი პარამეტრი)

| მოდელი | სრული SPARC RAR RMS (`dex`) | საშუალო გადახრა (`dex`) | BTFR $V_{\text{flat}}$ RMS (124 გალაქტიკა) |
| :--- | :---: | :---: | :---: |
| **მხოლოდ ნიუტონის ბარიონები** ($\Upsilon_d = 0.5, \Upsilon_b = 0.7$) | `0.5175 dex` | `+0.4322 dex` | ჩავარდნა |
| **McGaugh-ის ემპირიული RAR** | `0.1441 dex` | `-0.0082 dex` | `~0.06–0.08 dex` |
| **RefG `Master Action v4c`** ($\Upsilon_d = 0.5, \Upsilon_b = 0.7$) | **`0.1542 dex`** | `-0.0567 dex` | **`0.0759 dex`** |
| **RefG `Master Action v4c`** (SPS $\Upsilon_d = 0.40, \Upsilon_b = 0.60$) | **`0.1466 dex`** | **`-0.0096 dex`** | — |

4 საჩვენებელი გალაქტიკა: `DDO154` (`51.8` vs `48.2 km/s`, `RMS=5.7`), `NGC2403` (`132.4` vs `136.0 km/s`, მედიანა `2.2%`), `NGC3198` (`174.3` vs `157.0`), `NGC2841` (`281.2` vs `323.0`).

---

## 3. ზუსტი 2D შერეული PDE (`solve_2d_axisym`), NGC 4550, EFE, ფართო ორმაგები და NGC 2419

* **დისკი, რენცოს წესი და პოლარული რგოლი (51 იტერაცია, `diff = 9.8e-8`):** $L_H = 30\,\text{პს}$ წანაცვლება `max |dV/V| = 0.0150%`; 2D კურლ-ჩახშობა ($R = 2\,\text{კპს}$) `104.8` vs `113.6 km/s` (`-7.7%`); რენცოს HI რგოლი `+5.62 -> +6.23 km/s`; პოლარული რგოლი `159.0` vs `182.8 km/s` (`0.870`).
* **NGC 4550 (`c13 = 0` თეორემა):** $\pm 124.4\,\text{კმ/წმ}$, ასიმეტრია $|\Delta v| \sim 6.11\times 10^{-5}\,\text{კმ/წმ}$.
* **Crater II & SPARC EFE:** Crater II იზოლირებული ($L_H = 0$): **`3.99 km/s`** (მილგრომის ზუსტი `3.98 km/s`!), `v4c` ($30\,\text{პს}$): `3.86 km/s`, MW EFE: **`1.22–1.73 km/s`** vs Ji+2021 `2.3 ± 0.3 km/s`. SPARC გარე დისკის EFE (`35.6 kpc`): `161.6 -> Field 161.2 (-0.2%) | Cluster 146.6 (-9.3%)`.
* **Gaia DR3 ფართო ორმაგები (`1–30 kAU`, 2D PDE `diff = 6.5e-8`):** $v/v_N(G_{\text{gal}}) = \mathbf{1.000001\text{–}1.000008}$ (ანიზოტროპია $\le 2.0\times 10^{-6}$, სრული თანხვედრა Banik+2024-თან!).
* **NGC 2419 (`Plummer a_p = 20 pc`, 2D PDE):** ვირიალური $\sigma_{\text{los}}$: ნიუტონური `4.36`, AQUAL `6.50` $\to$ **`v4c` `5.35 km/s`** (`5 pc: 1.057x`, `20 pc: 1.104x`, `80 pc: 1.628x`).
