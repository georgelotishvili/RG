# 03. შავი ხვრელები, EHT და ფენომენოლოგიური ასხლეტა (`Master Action v4d`)

**სექტორი:** `work/03_black_holes_and_bounce` (LOD 300 — უგადამრთველო **`Master Action v4d`**, თავსებადობა + ფენომენოლოგია)  
**ბაზისი:** [00_master_action_and_geometry/derivation.md](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/00_master_action_and_geometry/derivation.md) (`Master Action v4d`)  
**ვერიფიკაციის სკრიპტი:** [verify_black_holes.py](file:///c:/Users/george/Desktop/fizikis%20statiebi/RefG/RefG%20new/work/03_black_holes_and_bounce/verify_black_holes.py)

---

## 1. უგადამრთველო ძლიერი ველი (`PG` თავისუფალი ვარდნის სრული დაცვა)

მუდმივი $K_B = 1.0\times 10^{-9}$, $c_2 = 1.002\times 10^{-9}$, $K_2 = 5.0\times 10^3$ და $c_t = 2.0$-ით გადამრთველი საერთოდ აღარ არსებობს — ამიტომ თავისუფლად ვარდნილი Painlevé–Gullstrand ეთერი ($a_\mu = 0$) იგივეობრივად რჩება $K_B = 10^{-9}$ რეჟიმში:
* **კოჰერენტული ეკრანირება და $\chi$ სუპერგამოსხივება (`5` კატალოგი — `10 M☉`-დან `TON 618`-მდე):** $(r_s / L_H)^2 \le 4.4\times 10^{-8}$, $\alpha_\chi = r_s/(2L_\Psi) \le 1.05\times 10^{-3} \ll 0.05$;
* **BJS რეგულარული უკუზემოქმედების შეფასება:** $\mathcal{O}(c_2) = \frac{9}{4}c_2 = \mathbf{2.25\times 10^{-9}}$ (`0.0000002%`);
* **M87* მახასიათებელი სიჩქარეები (მუდმივი სიჩქარის PG შეფასება, არა სრული დისპერსიული BVP):** $c_T = c_{\text{EA},1} = 1.000\,c$, $c_{s,+} = 93.12\,c$ ($r_H/r_s \sim 1.15\times 10^{-4}$ ჰორიზონტის შიგნით), ხოლო $c_t = 2.0$-ის წყალობით **$c_{s,-} = 0.999950\,c \implies r_H(0^-)/r_s \approx 1.0001$** (ზუსტად მეტრიკულ ჰორიზონტზე — `v4c`-ს `5.23 r_s` აღმოფხვრილია!).

## 2. GR-ზღვრის EHT, LIGO QNM და ფენომენოლოგიური ასხლეტა

| შემოწმება | `Master Action v4d` შედეგი | დაკვირვება | კატეგორია |
| :--- | :--- | :--- | :---: |
| **M87* კრიტიკული რგოლი** | $39.69\,\mu\text{as}$ (GR-ზღვარი, $\delta b/b = +4.6\times 10^{-11}$) | EHT რგოლი: $42 \pm 3\,\mu\text{as}$ | **`CONSISTENCY: PASS`** |
| **Sgr A* კრიტიკული რგოლი** | $52.06\,\mu\text{as}$ | EHT ნათელი რგოლი: $51.8 \pm 2.3\,\mu\text{as}$; ჩრდილი: $48.7 \pm 7.0\,\mu\text{as}$ | **`CONSISTENCY: PASS`** |
| **GW150914 Kerr QNM** | $249.9\,\text{Hz}$ (EA წანაცვლება $\le 2.25\times 10^{-7}\%$) | LIGO: $\sim 251\,\text{Hz}$ | **`CONSISTENCY: PASS`** |
| **შიდა პლანკის ასხლეტა (ODE)** | პოსტულირებული $(du/ds)^2 = (1/u)(1 - 1/u^3)$: `10 M☉` $\Delta\tau = 1.31\times 10^{-4}\,\text{წმ}$, `M87*` $\Delta\tau = 23.7\,\text{სთ}$; გარე $t_{\text{tunnel}} \sim 10^{27}\text{–}10^{44}\,\text{წ.}$ | კლასიკური `v4d` მოქმედებიდან არ გამომდინარეობს (`G-9`) | **`PHENO / CONSISTENCY`** |
