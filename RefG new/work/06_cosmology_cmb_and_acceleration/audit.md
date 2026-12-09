# 06. კოსმოლოგია (`06_cosmology_cmb_and_acceleration`) — აუდიტი (`RefG v5`)

**სტატუსი:** **`[DERIVED / VERIFIED]` (BBN + დრეიფი) + `[RefG DATA PASS]` (`CC × BAO`) + `[CRITICAL OPEN PROBLEM — G-1]` ($\chi=0, \Lambda=0$ CMB & დაჩქარება)**  
**ვერიფიკაციის კოდი:** [verify_cosmology.py](verify_cosmology.py) (`EXIT CODE 0`, `4/4` ტესტი)  
**გამოყვანა:** [derivation.md](derivation.md)

---

## 1. აუდიტის შეჯამება (`RefG v5`)

| ტესტი | შედეგი (`RefG v5`, $\chi = 0, \Lambda = 0$) | სტატუსი |
| :--- | :--- | :---: |
| **`TEST 1` (BBN ინვარიანტობა)** | ყველა $m \ge 1$ რიგზე $\partial_p(\mathrm{d}Y_i/\mathrm{d}A) \equiv 0$; ODE $p \sim 2.9\times 10^6$-ზე: `diff < 1e-11`, $\Delta\alpha/\alpha=0$ | **`[DERIVED / VERIFIED]`** |
| **`TEST 2` (`20 CC × 4 BAO`)** | $d=2$: $\widehat{\kappa} = 0.104$ `[-0.101, +0.319]`, $\chi^2 = 8.739/19$, `0.50σ` ნულიდან (ფონისგან თავისუფალი!) | **`[RefG DATA PASS]`** |
| **`TEST 3` (ოპერაციული დრეიფის ეტალონები)** | `p=1/2` coasting $\to 0$; `p=1` de Sitter $\to +z$ (ELT/ANDES ტესტი) | **`[DERIVED / VERIFIED]`** |
| **`TEST 4` (`Pantheon+` & CMB `χ=0`)** | EdS `+657`, Milne `+31`; სუფთა ბარიონები $z_{\text{eq}} = 531 \neq 3{,}403$ | **`[CRITICAL OPEN PROBLEM — G-1]`** |

---

## 2. ონტოლოგიური ფილტრი
* **შეტანილია:** კოსმოლოგიური ქრონომეტრიის მხოლოდ 2 სუფთა ტექნიკური შედეგი (BBN ინვარიანტობა და `CC × radial-BAO`), ოპერაციული მოდელის დრეიფის 2 ეტალონი და რეალური `Pantheon+` კინემატიკური ბაზისი.
* **გამორიცხულია:** ძველი `v4d` ($\Omega_{\chi,0}=0.261, V_{\text{rel}}$) და კოსმოლოგიური ქრონომეტრიის $\Omega_{\Lambda 0}=0.68472$, $\omega_C=0.12000$ და ფენომენოლოგიური JWST $\beta_{\text{asm}}$.
* **მთავარი ღია ზღვარი (`G-1`):** კოსმოლოგია $\chi = 0, \Lambda = 0$ პირობებში ჯერ გადაუჭრელია (`09/gaps_and_roadmap.md`).
