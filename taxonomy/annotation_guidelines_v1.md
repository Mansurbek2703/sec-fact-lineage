# Oltin namuna (gold set) annotatsiya yo'riqnomasi v1.0

Fayllar:
- `gold/gold_set_v1_annotate.xlsx`: **annotator shu faylda ishlaydi.** Avtomatik yorliqlar va strata yashirilgan.
- `gold/gold_set_v1_full.csv`: avtomatik yorliqlar, strata va og'irliklar bilan to'liq versiya. **Annotatsiya tugamaguncha ochmang.**

Sinflar ta'rifi: `C1_C8_taxonomy_v1.md`. Bu hujjat faqat *ish tartibini* belgilaydi.

## 1. Nega bunday tuzilgan

| Tamoyil | Qanday amalga oshirilgan |
|---|---|
| Ko'r annotatsiya (anchoring bias yo'q) | Annotator varag'ida `auto_*` va `stratum` ustunlari yo'q; qatorlar tasodifiy tartibda |
| Har bir sinf va qoida uchun precision o'lchanadi | Strata = (pool × avtomatik qoida × ishonch darajasi), har birida 10–35 ta element |
| Butun populyatsiyaga baho berish mumkin | `sampling_weight = stratum_pop / stratum_n` (to'liq faylda) |
| Bir kompaniya natijani buzmaydi | Bitta stratumda bir kompaniyadan ≤2 ta, umumiy namunada ≤6 ta element |
| Takrorlanuvchanlik | Seed 20261219; kod `taxonomy/code/build_gold_set.py` |
| Kelishuv (inter-annotator agreement) | 65 ta element `double_annotate = TRUE`: ikkinchi annotator mustaqil belgilaydi → Cohen κ |

## 2. Hajm va bosqichlar

| | Elementlar | Taxminiy vaqt (3–5 daq/element) |
|---|---|---|
| 1-bosqich: `priority = 1` (asosiy) | 335 | 17–28 soat |
| 2-bosqich: `priority = 2` (kengaytma) | 222 | 11–18 soat |
| Ikkinchi annotator (`double_annotate`) | 65 | 3–5 soat |

Maqola uchun 1-bosqich va ikkinchi annotator yetarli. 2-bosqich ishonch oraliqlarini toraytiradi.

**Tavsiya:** ikkinchi annotator buxgalteriya bilimiga ega bo'lsin (masalan, moliya/audit bo'yicha hamkasb). Taqrizchilar bitta annotatorli oltin namunani zaif deb hisoblaydi.

## 3. Bitta elementni belgilash tartibi

1. **Juftlikni tushuning:** `company`, `concept`, `period`, `old_value → new_value`, `old_form/old_filed → new_form/new_filed`. Pool A qatorlarida `old_*` ba'zan bo'sh bo'ladi (asl filing topilmagan); unda "previously reported" qiymati (`xbrl_members` dagi `prior`) eski qiymat hisoblanadi.
2. **Bir xil faktmi?** Agar yo'q bo'lsa, `X`. Agar hech narsa o'zgarmagan bo'lsa, `C0`.
3. **Yangi filingni oching** (`new_filing_url` → asosiy .htm hujjat). Qidiring (Ctrl+F): `restat`, `revis`, `reclassif`, `as previously reported`, `discontinued`, `split`, `adopt`, `measurement period`, `transition period`. Odatda Explanatory Note, 1- yoki 2-izoh.
4. **8-K bo'lsa** (`event_8k_url`, `evt_excerpt`): non-reliance sababini o'qing. Item 4.02 o'z ta'rifiga ko'ra xato tufayli beriladi. Lekin bitta filingda xatodan tashqari boshqa o'zgarishlar ham bo'lishi mumkin. Shuning uchun aynan shu fakt nima uchun o'zgarganini tekshiring.
5. **Qaror daraxtini qo'llang** (taksonomiya, 4-bo'lim). Matn XBRL a'zosiga zid bo'lsa, **matn ustun** (masalan, "Reclassification" a'zosi + "misstatement" matni = C6, qo'shimcha C5).
6. **To'ldiring:**
   - `gold_primary`: bitta kod (C0…C8, X);
   - `gold_secondary`: qolgan sabablar, `|` bilan (masalan `C5|C2`);
   - `gold_c6_subtype`: C6a / C6b / C6_unclear (faqat C6 asosiy yoki qo'shimcha bo'lsa, aks holda NA);
   - `gold_irregularity`: yes/no/unknown (faqat C6, aks holda NA);
   - `gold_evidence_type`: eng kuchli dalil (E1…E6);
   - `gold_evidence_quote`: ≤ 40 so'zli aynan iqtibos (yoki jadval qatori);
   - `gold_evidence_location`: hujjat va bo'lim ("10-K/A, Note 2 Restatement", "8-K Item 4.02");
   - `gold_confidence`: high (E3/E4/E6 bilan aniq), medium (dalil bilvosita), low (faqat E1/E2/E5);
   - `annotator`, `annotated_on`; `notes`: C8 bo'lsa nima tekshirilganini albatta yozing.
7. **15 daqiqadan ko'p ketsa:** C8, confidence = low, sababini `notes` ga yozing va keyingisiga o'ting.

## 4. Tez-tez uchraydigan tuzoqlar (pilotda topilgan)

| Holat | To'g'ri yorliq |
|---|---|
| SPAC (2021): Class A aksiyalar temporary equity ga o‘tkazilgan; XBRL’da "AccountingStandardsUpdate", "ChangeInAccountingPrinciple" yoki "Reclassification" a’zosi | **C6** (ASC 480-10-S99-3A noto‘g‘ri qo‘llangan), qo‘shimcha C5 |
| SPAC warrantlari equity → liability | **C6** (SEC Staff Statement, 2021-04-12) |
| Little r keyin Big R ga aylangan (avval "Revision", keyin 4.02 va 10-Q/A) | Juftlikdagi *yangi* filingga qarab: 10-Q/A bo'lsa C6a, "As Revised" 10-Q bo'lsa C6b |
| "Reclassification" a'zosi, lekin sof foyda, kapital yoki EPS o'zgargan | C5 emas; ehtimol **C6** |
| Discontinued operations uchun 8-K recast | **C4** |
| Reverse split yoki SPAC exchange ratio; aksiya soni k marta, EPS 1/k marta o'zgargan | **C3**, hatto restatement filing ichida bo'lsa ham (qo'shimcha C6) |
| Purchase price allocation jadvalidagi summa o'zgargan (measurement period) | **C7** (C7b) |
| Davr 1 kunga siljigan, qiymat bir xil | **C1** |
| Davr siljigan va qiymat keskin farq qiladi (SPAC → operatsion kompaniya) | **C4**, qo'shimcha C1 |
| Faqat yaxlitlash (…023 → …000) | **C3** |
| Ishora teskari | HTML'ni tekshiring: HTML o'zgarmagan bo'lsa C3, o'zgargan bo'lsa C6 |

## 5. Sifat nazorati

- Har 50 elementdan keyin 5 tasini (10%) qaytadan ko'rib chiqing; o'zgarishlarni `notes` da belgilang.
- Ikkinchi annotator birinchi annotatorning yorliqlarini **ko'rmaydi**. Kelishmovchiliklar uchinchi shaxs yoki muhokama orqali hal qilinadi (adjudication). Asl ikkala yorliq ham saqlanadi.
- Maqolada beriladigan raqamlar: `gold_primary` bo'yicha Cohen κ (umumiy va sinflar kesimida); C6a/C6b bo'yicha alohida κ.

## 6. Annotatsiyadan keyin (avtomatik)

`taxonomy/code/` ga keyingi bosqichda `evaluate_gold.py` qo'shiladi:
- har bir avtomatik qoida (R1…R9, B1…B9) uchun precision va Wilson 95% ishonch oralig'i;
- **avtomatik qabul qilish qoidasi:** qoidaning precision quyi chegarasi ≥ 0,90 bo'lsa, shu qoida bilan belgilangan barcha faktlar "silver label" sifatida qabul qilinadi; aks holda qo'lda tekshirish yoki ANTV modeli kerak;
- sinflar taqsimotini og'irliklar bilan butun populyatsiyaga baholash;
- confusion matrix: auto vs gold, ayniqsa C5↔C6, C7↔C6, C4↔C5.
