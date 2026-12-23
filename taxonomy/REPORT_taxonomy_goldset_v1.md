# C1–C8 taksonomiyasi va oltin namuna: hisobot v1

Sana: 2026-12-19. Fayllar `sec_restatement/taxonomy/` papkasida.

## 1. Qisqa xulosa

- C1–C8 rasman ta'riflandi (`C1_C8_taxonomy_v1.md`). Asos sifatida ChatGPT suhbatidagi asl ro'yxat (v0) olindi. Unga 3 ta asoslangan tuzatish kiritildi: C7 kengaytirildi, C3 kengaytirildi, C6 ikkiga bo'lindi (C6a/C6b).
- Qoidaviy oldindan belgilovchi **ANTV-R0** yozildi. Bu shaffof baseline, ANTV algoritmining o'zi emas. U ikki manbada ishlatildi:
  - **Pool A:** RestatementAxis bilan teglangan 210 045 ta fakt (butun dataset);
  - **Pool B:** 150 ta tasodifiy 4.02-kompaniya bo'yicha companyfacts'dagi barcha qiymat o'zgarishlari (38 557 ta), konsept almashuvlari va davr siljishlari.
- Stratifikatsiyalangan **oltin namuna: 557 ta element** (335 asosiy, 65 tasi ikkinchi annotator uchun), 311 kompaniya. Annotatsiya varag'i ko'r (avtomatik yorliqlar yashirilgan).
- **Asosiy topilma:** emitentlarning XBRL a'zolari (ayniqsa "Reclassification" va "AccountingStandardsUpdate/ChangeInAccountingPrinciple") sabab haqida ko'pincha noto'g'ri ma'lumot beradi. Shuning uchun dalilni a'zo nomidan emas, matn va arifmetik testlardan olish kerak. Bu maqola uchun kuchli argument.

## 2. Avtomatik oldindan belgilash natijalari

### Pool A (RestatementAxis, 210 045 fakt)

71 517 ta fakt (34,0%) **C0**: previously reported = restated, ya'ni qiymat o'zgarmagan. Qolgan **138 528** ta o'zgargan faktning taqsimoti:

| Sinf | HIGH | MEDIUM | REVIEW | Jami | Ulush |
|---|---:|---:|---:|---:|---:|
| C3 unit/scale/share-basis | 0 | 143 | 126 | 269 | 0,2% |
| C4 scope/entity | 0 | 14 | 1 027 | 1 041 | 0,8% |
| C5 reclassification | 0 | 76 | 3 169 | 3 245 | 2,3% |
| C6 error correction | 15 667 | 88 508 | 27 972 | 132 147 | 95,4% |
| C7 principle/estimate | 0 | 0 | 1 189 | 1 189 | 0,9% |
| C8 unresolved | 0 | 0 | 637 | 637 | 0,5% |
| **Jami** | **15 667 (11,3%)** | **88 741 (64,1%)** | **34 120 (24,6%)** | 138 528 | |

- C6 kichik turlari: C6a Big R 74 797; C6a? (ehtimol) 8 910; C6b little r 1 791; aniqlanmagan 46 649.
- C7: C7a principle 1 150; C7b measurement-period 39.
- Hodisa darajasida: o'zgargan fakti bor 1 570 ta 4.02 hodisasining 1 553 tasida C6 bor. 201 ta hodisada bir nechta sabab (C6 dan tashqari) bor: C5 102, C7 56, C3 62, C4 10 hodisada.
- **C6 ning ustunligi kutilgan holat:** Pool A ataylab 4.02 hodisalariga bog'langan filinglardan yig'ilgan. Bu taksonomiyaning muvozanatini emas, namunaning tanlanishini aks ettiradi. Shuning uchun Pool B kerak.

### Pool B (companyfacts diff, 150 kompaniya, 147 tasida ma'lumot bor)

- Jami 38 557 ta qiymat o'zgarishi. Ulardan faqat **29,0% RestatementAxis bilan qamrab olingan** (Pool A'da bor). **71,0% (27 376 ta) RestatementAxis'siz o'zgargan.**
- Qamrab olinmaganlarning taqsimoti:

| Taxminiy sinf | MEDIUM | REVIEW | Jami |
|---|---:|---:|---:|
| C3 (yaxlitlash 2 240, split 935, masshtab/ishora 1 282) | 3 175 | 1 282 | 4 457 |
| C4 (discontinued yoki 8-K recast) | 0 | 953 | 953 |
| C6 (4.02 dan keyingi amendment yoki hisobot, davr qamrab olingan) | 2 711 | 3 715 | 6 426 |
| C7 (purchase price allocation) | 0 | 11 | 11 |
| C8 (sabab noma'lum: C5, C6b, C4 nomzodlari) | 0 | 15 529 | 15 529 |

- Bundan tashqari: 7 891 ta konsept almashuvi nomzodi (C2) va 568 ta davr siljishi nomzodi (C1).
- **Ma'nosi:** RestatementAxis'ga tayangan ground truth faqat "teglangan" restatementlarni ko'radi. Qolgan o'zgarishlar (ayniqsa C5 comparative reclassification va C3) uchun matnga asoslangan tasnif zarur. Bu ANTV'ning ilmiy asoslanishi.
- **Ehtiyot:** bu ulush faqat 4.02 hodisasi bo'lgan kompaniyalar uchun. companyfacts dimension'li faktlarni bermaydi. Yaxlitlash va split farqlari "o'zgarish" sifatida sanaladi.

### Qancha qismi avtomatik, qanchasi qo'lda?

| | Hozir avtomatik qabul qilish mumkin | Oltin namuna tasdiqlasa avtomatik | Qo'lda yoki ANTV modeli kerak |
|---|---:|---:|---:|
| Pool A (138 528) | 11,3% (HIGH) | +64,1% (MEDIUM) | 24,6% (REVIEW) |
| Pool B qamrab olinmagan (27 376) | 0% | 21,5% | 78,5% |

"Avtomatik" faqat taxmin. Qoida oltin namunada precision quyi chegarasi ≥ 0,90 (Wilson 95%) ko'rsatsagina silver label sifatida qabul qilinadi. HIGH ham shu tekshiruvdan o'tishi kerak (A01 stratumida 30 ta element).

## 3. Oltin namuna

| Pool | Elementlar | Stratumlar | Asosiy (priority 1) |
|---|---:|---:|---:|
| A: RestatementAxis | 370 | 16 | 223 |
| B: companyfacts diff | 187 | 10 | 112 |
| **Jami** | **557** | 26 | **335** |

Avtomatik yorliq bo'yicha tarkib: C0 15 · C1 20 · C2 25 · C3 78 · C4 33 · C5 55 · C6 206 · C7 69 · C8 56. Har bir sinfda kamida 15 ta element bor, shuning uchun har bir sinf uchun precision o'lchanadi.

Stratumlar ro'yxati, populyatsiya hajmi va og'irliklar `gold/gold_set_v1_full.csv` dagi `stratum`, `stratum_pop`, `sampling_weight` ustunlarida.

Har bir elementga beriladi: asl va yangi filing havolalari, XBRL a'zolari, arifmetik belgilar, 8-K havolasi va Item 4.02 matnidan 700 belgili parcha (425 ta elementda), hamda kalit so'z bayroqlari.

## 4. Pilot tekshiruv va qoidalarga kiritilgan tuzatishlar

Men (Claude) ~45 ta elementni filing matni bilan ko'rib chiqdim. **Bu oltin yorliq emas, faqat qoidalarni sozlash uchun.** Topilgan tizimli xatolar va tuzatishlar:

| # | Xato | Misol | Tuzatish |
|---|---|---|---|
| 1 | SPAC'lar temporary equity yoki warrant xatosi uchun ASU, ChangeInAccountingPrinciple yoki Reclassification a'zosini ishlatgan | Lux Health Tech, Virtuoso, PMV Consumer, SC Health | 4.02 amendment ichida C6 "hodisa dalili" qo'shiladi. SPAC'da C5/C7 a'zosi → C6 (P3) |
| 2 | C7 a'zolari ishonchsiz (7 tadan 1 tasi to'g'ri) | GreenLight Biosciences, Disruptive Acquisition | C7 hech qachon HIGH emas (P4) |
| 3 | "Reclassification" a'zosi bilan sof foyda yoki kapital o'zgargan | Vivint Smart Home (26 ta HIGH C5 ning hammasi) | Filing darajasida jami summalar testi (P5): 2 924 fakt REVIEW ga o'tdi |
| 4 | EPS va USD faktlar split deb belgilangan (kod xatosi) | Hammer Technology EPS −0,02 → −0,01; NAPCO kapitali | EPS regex tuzatildi; split faqat aksiya-soni faktlarida, butun k ∈ [2, 1000] |
| 5 | Measurement-period tuzatishlari uchun sinf yo'q edi | Emerald Holding PPA jadvali | C7b qo'shildi (R6/B7 qoidalari) |
| 6 | C1 nomzodlari ortida korxona almashuvi bo'lishi mumkin | Utz Brands (SPAC → Utz) | Yo'riqnomaga kiritildi; C1 nomzodlari doim REVIEW |

Pilotda to'g'ri chiqqanlar: C6 HIGH (Calumet, ScanTech AI, Compass Diversified), R3/R5 C6 (Triller, GAIA, Mallard, Quantum FinTech), C3 split (Nutex, Inspirato, RYTHM 1:200), C3 yaxlitlash (Xponential, Janus), C4 8-K recast (RYTHM), C2 (Quantum Corp, Cantaloupe), C1 context sanasi (E.Merge).

## 5. Cheklovlar (maqolada ochiq yozilishi kerak)

1. `period_covered` proksi: davr oxiri ≤ 8-K sanasi. Aniq non-reliance davrlari 8-K matnidan hali ajratilmagan.
2. Pool A har bir fakt uchun bitta "eng yaxshi" hodisa bog'lanishini oladi (AMENDMENT afzal). 816 ta filing 2 yoki undan ko‘p hodisaga bog‘langan.
3. Pool B faqat 150 kompaniya va faqat dimension'siz faktlar. Oltin namunadan keyin kengaytirish kerak.
4. Dataset bo'yicha C6 ulushi tanlanishga bog'liq. Taksonomiya bo'yicha taqsimotni maqolada Pool A va Pool B uchun alohida berish kerak.
5. Pilot tekshiruvni Claude qilgan. U oltin namunaning o'rnini bosmaydi va unga kiritilmagan.

## 6. Keyingi qadamlar

1. **Siz (yoki annotator):** `gold_set_v1_annotate.xlsx`, avval `priority = 1` dagi 335 ta element. Ikkinchi annotator `double_annotate = TRUE` dagi 65 ta elementni mustaqil belgilaydi.
2. `evaluate_gold.py`: qoida va sinflar bo'yicha precision, κ, confusion matrix. Qaysi qoidalar silver label bera olishini aniqlash.
3. 8-K matnidan non-reliance davrlarini ajratish (C6a/C6b aniqligi uchun).
4. ANTV: ANTV-R0 + matn dalili (filing izohlari) + LLM tasnifchisi. Baseline'lar: faqat XBRL a'zosi, faqat diff, LLM zero-shot.

## Fayllar

| Fayl | Tavsif |
|---|---|
| `C1_C8_taxonomy_v1.md` | Sinflar ta'rifi, qoidalar, dalillar, misollar, standartlar bilan bog'lanish |
| `annotation_guidelines_v1.md` | Annotatsiya tartibi, tuzoqlar, sifat nazorati |
| `gold/gold_set_v1_annotate.xlsx` | Ko'r annotatsiya varag'i (dropdown'lar bilan) |
| `gold/gold_set_v1_full.csv` | To'liq namuna: avtomatik yorliqlar, strata, og'irliklar |
| `data/poolA_prelabel.csv` | 210 045 fakt + ANTV-R0 yorliqlari |
| `data/poolB_*.csv` | companyfacts diff: qiymat o'zgarishlari, konsept almashuvlari, davr siljishlari |
| `data/event_8k_text.csv` | 1 855 ta 8-K Item 4.02 matni (1 835 tasi yuklangan) |
| `code/antv_r0_prelabel.py`, `poolB_candidates.py`, `poolB_prelabel.py`, `build_gold_set.py`, `export_annotation_sheet.py` | Takrorlanuvchan pipeline (seed 20261219) |
