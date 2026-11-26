# 10. ინერცია და სივრცის დროითი მეხსიერება (`10_inertia_and_space_memory`) — აუდიტი (`v2`)

**მოდული:** [derivation.md](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/10_inertia_and_space_memory/derivation.md)  
**კოდი:** [verify_inertia.py](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/10_inertia_and_space_memory/verify_inertia.py) (`EXIT CODE 0`)

---

## 1. ოთხი აუდიტის სისუსტის გასწორების სტატუსი (`v1 → v2`)

| # | წინა აუდიტის სისუსტე (`v1`) | რა გასწორდა (`v2`) | შედეგი | სტატუსი |
| :---: | :--- | :--- | :--- | :---: |
| **1** | არაჰერმიტული $-\frac{i}{2\tau}$ რელაქსაცია და ამოტუმბვის გარეშე საწყისი ორმოები | ჩაკეტილი ჰერმიტული ჰიპერბოლური ლაგრანჟიანი $\mathcal{L}_{\text{coll}}$ + დინამიკური ამოტუმბვა `1e-8` ხმაურიდან (`TEST 2B`) | ვაკუუმში და 1 AU-ზე `1.22e-8` (=0); გროვაში იზრდება `3.89`-მდე **`2.12e-4`** ენერგიის შენახვით | **`[FIXED + PDE VERIFIED]`** |
| **2** | დედამიწასა და მზის სისტემაში ნელი $\tau_{\text{rec}}$-ის ეკრანირების არარსებობა | კოვარიანტული აჩქარებითი ეკრანირება $\chi_{\text{act}} = [1 + (g_N/a_0)^2]^{-1}$ (`TEST 2A`) | `LIGO`: `1.45e-42`, დედამიწა: `1.49e-22`, `1 AU`: `4.09e-16`; `MW`: `0.971`, `Bullet`: `0.922` | **`[FIXED + QUANTIFIED]`** |
| **3** | 1D შეჯახება და არათვითშეთანხმებული გრავიტაცია გალაქტიკებსა და გაზზე | სრული 2D შეჭიდული სიმულაცია (`224×144`): 2D Q-ball + 2D რუსანოვის გაზი + 600 გალაქტიკა **ერთ საერთო 2D FFT $\Phi_{\text{tot}}$-ში** (`TEST 3`) | გაზის მასა `0.00e+00`, ორმოს ენერგია `7.94e-4`, დაშორება **`722.9 კპს`** (`6.9 კპს` დასავლეთის გალაქტიკებთან), `West/Gas = 39.7×` | **`[FIXED + 2D VERIFIED]`** |
| **4** | შრედინგერის განტოლებაში სუსტი წინა შეკუმშვა (`1.14×`) | ჰიპერბოლური ტალღური განტოლება ($c_{\text{med}} = 4{,}050\,\text{კმ/წმ}, v_W = 0.78\,c_{\text{med}}$) | ბუნებრივი ლორენც-შეკუმშვა $\sigma_y/\sigma_x = \mathbf{1.27\times}$ + წინა/უკანა გრადიენტის ასიმეტრია `1.18×` (`u_center = 0.54`) | **`[FIXED + 2D VERIFIED]`** |

---

## 2. მიკროსკოპული ტესტის (`TEST 1`) სტატუსი
* **`1A` (ხახუნი $= 0$, $v = 0.35\,c$):** $|a_{\text{drag}}| = 1.31\times 10^{-10}$, სიჩქარის სიზუსტე `7.5e-5` — **`[DERIVED + PDE VERIFIED]`**.
* **`1B` (წრფივი $m_i = E_0/c^2$ და $\gamma^3$):** 3 მასაზე `4.2e-5 – 1.4e-4`; $v=0.60\,c$-ზე `3.5e-3` — **`[DERIVED + PDE VERIFIED]`**.
* **`1C` (სამმაგი ეკვივალენტობა 4 სახეობაზე `SG` + `$\phi^4$`):** სახეობათშორისი სხვაობა `3.9e-4` — **`[DERIVED + PDE VERIFIED]`**.

---

## 3. პატიოსანი შენიშვნები — რა რჩება ჯერ კიდევ ღიად შემდეგი ეტაპისთვის
1. **აღმოსავლეთის ორმოს 3 `NW–SE` ქვე-კვანძად გახლეჩვა (`Cha et al. 2025`):** ორი სუფთა 2D Q-ball-ის ერთჯერადი გავლისას (`TEST 3`) აღმოსავლეთის ორმო ოდნავ გაიწელა (`1.08×`), მაგრამ **ერთ მთლიან ბირთვად** დარჩა და 3 ცალკეულ ქვე-კვანძად თავისით არ დაიშალა. ეს პატიოსნად აჩვენებს, რომ `JWST 2025`-ის 3 აღმოსავლეთის კვანძის მისაღებად საჭიროა ან მრავალკვანძიანი საწყისი მდგომარეობა (წინა შერწყმის კვალი, როგორც `Cha+25` ვარაუდობს), ან უფრო ძლიერი 3D გრიგალური/ტურბულენტური არამდგრადობა.
2. **არაწრფივი Q-ball გაბნევის სიჩქარეზე დამოკიდებული მუხრუჭი (`σ_eff/m` ზღვარი):** ტესტირებისას გამოჩნდა რეალური ფიზიკური შეზღუდვა — ზედმეტად ღრმა, ბრტყელბირთვიანი Q-ball ($\omega_E = 0.62$) შეჯახებისას არაწრფივად ამუხრუჭებს დასავლეთის „ტყვიას“ (`+275 კპს` გალაქტიკების `+496 კპს`-თან შედარებით), მაშინ როცა რბილბირთვიანი სწრაფი რეჟიმი ($\omega_E = 0.71, \omega_W = 0.80$) გალაქტიკებს `6.9 კპს` სიზუსტით მიჰყვება. ეს იძლევა პრინციპულად შემოწმებად ზედა ზღვარს თვითქმედების კონსტანტაზე $g_4 / c_{\text{med}}^2$.
3. **UV გამოყვანა ფუნდამენტური მიკრო-ქსელიდან და 3D კალიბრაცია:** $\mathcal{L}_{\text{coll}}$ უკვე ჩაკეტილი, კონსერვატიული ეფექტური ველის თეორიაა, მაგრამ მისი 4 მაკროსკოპული პარამეტრის ($c_{\text{med}}, \mu_{\text{IR}}, g_4, g_6$) გამოყვანა ფუნდამენტური პიქსელ-ქსელის მოქმედებიდან (`§1.3`, `§2.1`) და 3D აბსოლუტური მასების კალიბრაცია (`Bradač+06` `2.8 / 2.3e14 M_sun`) რჩება მომდევნო ეტაპის ამოცანად.

---

## 4. შენახული ფიგურები (`figures/`)
* [fig1_micro_inertia_equivalence.png](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/10_inertia_and_space_memory/figures/fig1_micro_inertia_equivalence.png) — მიკროსკოპული ხახუნი $=0$, წრფივი $m_i=E_0/c^2$ და 4 სახეობის WEP.
* [fig2_screening_and_dynamic_pumping.png](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/10_inertia_and_space_memory/figures/fig2_screening_and_dynamic_pumping.png) — ეკრანირება `LIGO`-დან `Bullet`-მდე + დინამიკური ამოტუმბვა `1e-8`-დან (`dE = 2.12e-4`).
* [fig3_bullet_cluster_2d_live_collision.png](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/10_inertia_and_space_memory/figures/fig3_bullet_cluster_2d_live_collision.png) — სრული 2D ჰიპერბოლური შეჯახება (`723 კპს`, `1.27×` ლორენც-შეკუმშვა, `West/Gas = 39.7×`).
* [bullet_cluster_refg_jwst2025.png](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/10_inertia_and_space_memory/figures/bullet_cluster_refg_jwst2025.png) / [bullet_cluster_refg_pure.png](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/10_inertia_and_space_memory/figures/bullet_cluster_refg_pure.png) — `JWST 2025` მორფოლოგიური რუკები.
* [george_capsule_lensing_analysis.png](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/10_inertia_and_space_memory/figures/george_capsule_lensing_analysis.png) — წაგრძელებული კაფსულის ოპტიკური ტესტი.
