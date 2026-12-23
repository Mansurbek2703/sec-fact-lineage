# C1–C8: SEC moliyaviy faktlari o'zgarish sabablari taksonomiyasi (v1.0)

Sana: 2026-12-19 · Holat: **taklif, oltin namuna bilan tasdiqlanishi kerak** · Kod: `taxonomy/code/` · Namuna: `taxonomy/gold/`

---

## 0. Asos va asl g'oyadan farqi

ChatGPT suhbatida (2026-yil noyabr) ikki xil ro'yxat taklif qilingan:

| | v0 (ANTV bo'limi) | v0.5 (Twinlab tahlilidan keyin) |
|---|---|---|
| C1 | Legitimate period change | VALUE_CORRECTION |
| C2 | Taxonomy / concept change | RESTATEMENT_PRIOR_VALUE |
| C3 | Unit or scale change | RESTATEMENT_ADJUSTMENT |
| C4 | Scope / dimension change | NEW_DIMENSION |
| C5 | Reclassification / presentation change | PRESENTATION_CHANGE |
| C6 | Restatement / error correction | UNRELATED_CHANGE |
| C7 | Revenue recognition timing change | UNRESOLVED |
| C8 | Unresolved / insufficient evidence | — |

**Qaror:** v1 asos sifatida **v0** ni oladi, chunki u o'zgarish *sababi* ni tasniflaydi. v0.5 esa ikki xil narsani aralashtiradi: sabablar (VALUE_CORRECTION, PRESENTATION_CHANGE) va faktning *roli* (PRIOR_VALUE, ADJUSTMENT). Rol alohida atribut sifatida saqlanadi (6-bo'lim), sinf emas.

v0 ga kiritilgan uchta tuzatish (sababi bilan):

1. **C7 kengaytirildi:** "Revenue recognition timing change" → **"Accounting principle or estimate change"**. Sabab: ASC 606 (daromadni tan olish vaqti) bu sinfning faqat bitta holati. Faqat daromad bilan cheklasak, ASU 2018-12 (LDTI), ASU 2016-02 (lizing), ASC 805 measurement-period tuzatishlari sinfsiz qoladi. Daromadni tan olishdagi *xato* esa C6 ga tegishli, C7 ga emas.
2. **C3 kengaytirildi:** "Unit or scale" → **"Unit, scale, share-basis or representation change"**. Stock split, reverse split va SPAC birlashuvidagi exchange ratio ham aksiya *birligini* qayta ta'riflaydi (ASC 260-10-55-12). XBRL'dagi ishora, masshtab va yaxlitlash farqlari ham shu yerga kiradi.
3. **C6 ikkiga bo'lindi:** C6a "Big R" (Item 4.02 non-reliance, qayta e'lon) va C6b "little r" (immaterial revision). Bu Choudhary, Merkley va Schipper (2021) ishidagi farqqa mos keladi.

Qo'shimcha ikkita yordamchi yorliq: **C0** (qiymat o'zgarmagan; taksonomiyaga kirmaydi, faqat namunadagi nazorat uchun) va **X** (bog'lanish xato: ikki fakt aslida bir xil fakt emas).

## 1. Tasniflanadigan obyekt

**O'zgarish juftligi** `(f_old → f_new)`. Bu bitta kompaniyaning (CIK) ikki XBRL fakti:
- `f_old` avvalroq e'lon qilingan (transaction time t₀ = filing sanasi),
- `f_new` keyinroq e'lon qilingan (t₁ > t₀),
- ikkalasi bitta iqtisodiy ko'rsatkichni, bitta hisobot davri (valid time) uchun ifodalaydi,
- va ular orasida farq bor: qiymat, konsept (element), birlik yoki davr chegaralari.

Sinf savoli: **"Nima uchun f_new f_old dan farq qiladi?"** Javob keyinroq filingda yoki unga tegishli hujjatda (8-K, izoh) bo'lishi kerak.

## 2. Sinflar

Har bir sinf uchun: ta'rif · kiritish mezoni · chiqarish mezoni · dalil manbalari · dataset'dan misol.

### C1. Period re-specification (davr chegaralarini qayta belgilash)
- **Ta'rif:** Hisobot davrining *o'zi* (masalan "2020 1-chorak") o'zgarmagan, lekin uning boshlanish/tugash sanalari qayta belgilangan.
- **Kiradi:** 52/53-haftalik kalendarga o'tish; moliyaviy yil oxirini o'zgartirish va 10-KT o'tish davri; XBRL context sanasini tuzatish (1–7 kun).
- **Kirmaydi:** Butunlay boshqa davr (chorak va YTD): bu **X**, chunki bog'lanish noto'g'ri. Davr bilan birga hisobot beruvchi korxona ham o'zgargan bo'lsa (predecessor → successor): asosiy **C4**, qo'shimcha C1.
- **Dalil:** context `startDate/endDate`; filingdagi "fiscal year", "52-week", "transition period" iboralari; 10-KT shakli.
- **Misol:** E.Merge Technology Acquisition Corp., `AdministrativeFeesExpense`, 2020-07-01…07-31 → 2020-07-01…07-30, ikkalasi 15 000 (10-Q 2021-08-13 → 10-K/A 2022-01-18). Context sanasi tuzatilgan, qiymat o'zgarmagan.
- **Qiyin holat:** Utz Brands, `OperatingIncomeLoss`, 2020-01-01…03-31 (−1,23 mln, SPAC Collier Creek) → 2019-12-30…2020-03-29 (+12,2 mln, Utz). Bu C4 (reverse recapitalization, korxona almashgan) + C1.

### C2. Concept / taxonomy change (XBRL elementi almashishi)
- **Ta'rif:** Iqtisodiy ko'rsatkich va uning qiymati o'sha-o'sha, lekin u boshqa XBRL elementi bilan teglangan.
- **Kiradi:** emitent elementni almashtirgan; taksonomiyada element eskirgan (deprecated); custom → standart element.
- **Kirmaydi:** element bilan birga qiymat ham o'zgargan bo'lsa, asosiy sinf qiymat o'zgarishining sababi bo'ladi (ko'pincha C5 yoki C7), C2 esa qo'shimcha yorliq.
- **Dalil:** bir davr va qiymat uchun X elementi eski filingda bor, yangisida yo'q; Y elementi esa aksincha; FASB taksonomiya deprecation ro'yxati.
- **Misol:** Cantaloupe, Inc., `CostOfRevenue` → `CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization`, FY 2022-07-01…2023-06-30, 162 405 000 (10-K 2023-09-25 → 10-K 2024-09-10). Quantum Corp: `StockIssuedDuringPeriodValueEmployeeStockPurchasePlan` → `…ShareBasedCompensation`, −354 000.

### C3. Unit, scale, share-basis or representation change
- **Ta'rif:** Iqtisodiy miqdor o'zgarmagan; o'zgargan narsa uni ifodalash usuli: o'lchov birligi, masshtab, ishora, aniqlik yoki aksiya asosi.
- **Kiradi:**
  - C3-split: stock split, reverse split, stock dividend, SPAC exchange ratio orqali retroaktiv qayta hisoblash (aksiya soni ×k, EPS ×1/k);
  - C3-scale: ×10^k (XBRL `decimals`/`scale` xatosi);
  - C3-sign: ishora teskari (balance turi xatosi);
  - C3-precision: yaxlitlash (62 696 023 → 62 696 000).
- **Kirmaydi:** HTML hisobotdagi raqam ham haqiqatda o'zgargan bo'lsa (masalan, aksiya soni xato hisoblangan va tuzatilgan): bu **C6**.
- **Dalil:** aniq nisbat (k butun son, 2…1000), bir filingda kamida ikkita aksiya-soni faktida bir xil k; "reverse stock split", "retroactively adjusted" iboralari; ±1 yoki 10^k nisbat.
- **Misollar:** Nutex Health, `WeightedAverageNumberOfSharesOutstandingBasic` 48 492 347 → 4 849 235 (aniq 1:10 nisbat, reverse split). Inspirato, `WeightedAverageNumberOfDilutedSharesOutstanding` 105 513 000 → 5 276 000 (1:20). NAPCO Security: 2:1 split "retrospective effect" jadvali. Xponential Fitness: 62 696 023 → 62 696 000 (aniqlik). Avenir Wellness: `ProfitLoss` −18 363 000 → +18 363 000 (ishora, tekshirilishi kerak).

### C4. Scope / reporting-entity / dimension change
- **Ta'rif:** Qator elementi o'lchaydigan *qamrov* o'zgargan: korxona, segment yoki davom etayotgan faoliyat chegarasi.
- **Kiradi:** discontinued operations (ASC 205-20) bo'yicha qayta ko'rsatish; segment tarkibini qayta ko'rsatish (ASC 280); change in reporting entity va common-control birlashuvi (ASC 250, ASC 805-50); predecessor/successor almashuvi.
- **Kirmaydi:** qamrov o'sha-o'sha, summa faqat bir qatordan boshqasiga o'tgan: **C5**.
- **Konvensiya:** discontinued operations ba'zi manbalarda "reclassification" deyiladi. Biz uni C4 ga qo'yamiz, chunki "davom etayotgan faoliyat" qatorlarining qamrovi o'zgaradi. C4↔C5 chalkashligi baholashda alohida ko'rsatiladi.
- **Dalil:** `us-gaap:ChangeInReportingEntityAdjustmentMember`, `SegmentDiscontinuedOperationsMember`, custom `…DiscontinuedOperations…`, `…Recast…` a'zolari; discontinued operations to'g'risidagi 8-K (Item 8.01/9.01) recast eksponatlari.
- **Misol:** RYTHM, Inc., `OperatingIncomeLoss` FY2023 −13 024 000 (10-K 2025-03-21) → −10 163 000 (8-K 2025-10-08, "Extraction Business" discontinued operations sifatida qayta ko'rsatilgan).

### C5. Reclassification / presentation change
- **Ta'rif:** Qamrov va iqtisodiy natija o'zgarmagan; summalar qatorlar orasida ko'chirilgan yoki taqdimot o'zgargan ("reclassified to conform to the current period presentation").
- **Kiradi:** ixtiyoriy reclassification; gross/net taqdimot; qatorlarni birlashtirish yoki ajratish.
- **Kirmaydi:** reclassification *xatoni tuzatsa* (masalan, SPAC Class A aksiyalarini permanent equity dan temporary equity ga o'tkazish, pul oqimlari hisobotidagi noto'g'ri tasnif): asosiy **C6**, qo'shimcha C5.
- **Majburiy izchillik testi:** sof reclassification sof foydani, kapitalni, EPS'ni, umumiy daromadni va pul qoldig'i o'zgarishini o'zgartira olmaydi. Agar ular o'zgargan bo'lsa, C5 rad etiladi (`P5` qoidasi).
- **Dalil:** `srt:RevisionOfPriorPeriodReclassificationAdjustmentMember`, `us-gaap:ReclassificationTypeAxis`; "reclassified to conform" iborasi.
- **Ogohlantiruvchi misol:** Vivint Smart Home, 10-Q 2021-11-15: reclassification a'zosi ishlatilgan, lekin `RetainedEarnings` va `EPS` ham o'zgargan. Demak bu toza C5 emas (P5 test uni ushladi).

### C6. Error correction (restatement yoki revision)
- **Ta'rif:** Avval e'lon qilingan hisobotdagi xato tuzatilgan (ASC 250-10-20: "error in previously issued financial statements").
- **C6a "Big R":** emitent Item 4.02 non-reliance e'lon qilgan; hisobot 10-K/A yoki 10-Q/A da yoki keyingi hisobotda "As Restated" sifatida qayta e'lon qilingan.
- **C6b "little r":** xato immaterial deb topilgan; keyingi hisobotda "As Revised" sifatida tuzatilgan; o'sha davr uchun 4.02 yo'q.
- **Atribut (sinf emas):** `irregularity` = ha/yo'q/noma'lum. Hennes, Leone va Miller (2008) mezonlari: "fraud/irregularity" so'zlari, SEC/DOJ tergovi yoki mustaqil tergov.
- **Kiradi:** noto'g'ri qo'llangan GAAP (SPAC warrantlari va temporary equity, 2021), hisob-kitob xatolari, kesish (cut-off) xatolari, noto'g'ri tasnif xatolari.
- **Kirmaydi:** faqat XBRL'dagi ifoda xatosi, HTML to'g'ri bo'lsa: **C3**. Bahoni o'zgartirish: **C7**.
- **Dalil (kuchlidan kuchsizga):** `RevisionOfPriorPeriodErrorCorrectionAdjustmentMember` va `ErrorCorrectionsAndPriorPeriodAdjustments…Axis`; davrni qamragan 4.02 + amendment; "As Restated"/"As Revised" sarlavhalari; Note "Restatement of Previously Issued Financial Statements".
- **Misol:** Twinlab (pilot), `AccountsReceivableNetCurrent` 8 043 000 → 5 213 000 (10-Q 2020-07-06 → 10-Q/A 2020-08-17; GNC bankrotligi bo'yicha 2,83 mln allowance xatosi); `previously reported + adjustment = restated`, 10/10 mos.
- **Qiyin holat (C6 + C5 a'zosi):** Lincoln National Corp, 10-K/A 2023-03-30, `AmortizationOfDeferredGainOnBusinessSoldThroughReinsurance` 74 mln → 42 mln. XBRL'da reclassification a'zosi bor, lekin matnda sabab xato: deferred gain o'rniga bir martalik gain tan olinishi kerak edi. To'g'ri yorliq: **C6a**, qo'shimcha C5.
- **Qiyin holat (C6b → C6a):** PMV Consumer Acquisition Corp.: Class A aksiyalar avval Q3 2021 10-Q da "Revision" (little r) sifatida tuzatilgan, keyin moddiy deb topilib, 4.02 va 10-Q/A (Big R) ga o'tgan.

### C7. Accounting principle or estimate change
- **C7a principle:** buxgalteriya tamoyili o'zgarishi yoki yangi ASU qabul qilinishi, agar o'tish usuli oldingi davr raqamlarini qayta ko'rsatsa. Masalan ASU 2018-12 LDTI (o'tish sanasidan boshlab taqqoslanadigan davrlar qayta ko'rsatiladi), ASC 606/842 full retrospective, ixtiyoriy tamoyil almashuvi (inventar FIFO↔LIFO va h.k.).
- **C7b estimate/provisional:** oldin e'lon qilingan *taxminiy* summa yangilangan. Asosiy holat ASC 805 measurement-period tuzatishlari (purchase price allocation).
- **Kirmaydi:** oldingi davrlarni qayta ko'rsatmaydigan o'tish usullari (masalan ASC 606/842 modified retrospective), chunki unda oldingi davr faktlari o'zgarmaydi. Tamoyilni *noto'g'ri qo'llash*: **C6**. 2021-yilgi SPAC hisobotlarida ASU/ChangeInAccountingPrinciple a'zosi temporary equity xatosi uchun noto'g'ri ishlatilgan: bu **C6**.
- **Dalil:** `RevisionOfPriorPeriodAccountingStandardsUpdateAdjustmentMember`, `…ChangeInAccountingPrincipleAdjustmentMember`, `AdjustmentsForNewAccountingPronouncementsAxis`, `CumulativeEffectPeriodOfAdoption…`; "adoption of ASU 20xx-xx … retrospective" iborasi; C7b uchun "measurement period adjustment".
- **Misol (C7a, tekshirilishi kerak):** The Lincoln National Life Insurance Co., 10-Q 2023-08-07, 2022 yil 2-chorak `Revenues` (previously reported 4 433 mln, `AdjustmentsForNewAccountingPronouncementsAxis`). 2023 yilda LDTI (ASU 2018-12) qabul qilingan va taqqoslanadigan davrlar qayta ko'rsatilgan. Qo'shimcha C5, chunki filingda "reclassified to conform" ham bor.
- **Diqqat:** pilotda filing matni bilan tekshirilgan 7 ta C7-a'zoli holatdan faqat 1 tasi aniq C7 bo'ldi. 5 tasi SPAC xatosi (warrant yoki temporary equity), 1 tasi ehtimol recapitalization. Shu sababli C7 a'zosi hech qachon avtomatik qabul qilinmaydi.

### C8. Unresolved / insufficient evidence
- **Ta'rif:** Mavjud dalillar sababni belgilashga yetarli emas, yoki dalillar bir-biriga zid.
- **Qoida:** C8 "boshqa" emas. Annotator nimani tekshirganini (`notes`) va eng ehtimolli sinfni (`gold_secondary`) yozadi.
- **Misol:** Eledon Pharmaceuticals, `…ExpectedVolatilityRateMaximum` FY2020 1,07 → 0,87 (10-K 2022-03-24). Izohsiz o'zgarish.

### Yordamchi yorliqlar
- **C0 no change:** qiymat, konsept va davr bir xil. Masalan, RestatementAxis'da "previously reported = restated" bo'lgan faktlar (71 517 ta).
- **X invalid pair:** juftlik bir fakt emas (boshqa davr, boshqa dimension, boshqa korxona). Bu lineage xatosi; precision o'lchovida ishlatiladi.

## 3. Ko'p yorliqli holatlar va ustuvorlik

Bitta o'zgarishga bir nechta sabab hissa qo'shishi mumkin (datasetda 1 006 ta fakt bir vaqtda ERROR_CORRECTION va RECLASSIFICATION a'zolariga ega). Qoida:
- `gold_primary`: delta'ning katta qismini tushuntiradigan sabab. Agar ulushlarni ajratib bo'lmasa, ustuvorlik: **C6 > C7 > C4 > C3 > C5 > C2 > C1**. Mantiq: iqtisodiy mazmun va ishonchlilikka ta'sir kuchliroq bo'lgan sabab birinchi.
- `gold_secondary`: qolgan barcha sabablar.
- Istisno: aksiya soni va EPS faktlarida split nisbati aniq bo'lsa, C3 asosiy bo'ladi, hatto u 4.02 amendment ichida bo'lsa ham.

## 4. Qaror daraxti (annotator uchun qisqa)

1. Ikki fakt bir xil kompaniya, ko'rsatkich va davrga tegishlimi? Yo'q bo'lsa, **X**. Qiymat, konsept va davr bir xil bo'lsa, **C0**.
2. Faqat davr sanalari 1–7 kunga siljiganmi va qiymat bir xilmi? **C1** (korxona almashmaganini tekshiring).
3. Faqat element nomi almashganmi va qiymat bir xilmi? **C2**.
4. Nisbat aniq (k, 1/k, 10^k, −1) yoki faqat yaxlitlash farqimi, va HTML'dagi iqtisodiy miqdor o'zgarmaganmi? **C3**.
5. Filing yoki 8-K xato, "restated", "revised", "misstatement", non-reliance deyaptimi? **C6**. Item 4.02 yoki "As Restated" bo'lsa **C6a**; "immaterial", "As Revised" bo'lsa **C6b**. Tergov yoki firibgarlik haqida aytilgan bo'lsa irregularity'ni belgilang.
6. Yangi standart yoki tamoyil retrospektiv qo'llanganmi, yoki provisional summa yangilanganmi? **C7a/C7b**.
7. Discontinued operations, segment, korxona yoki common-control qayta ko'rsatilganmi? **C4**.
8. Summalar qatorlar orasida ko'chirilganmi va jami ko'rsatkichlar (NI, kapital, EPS) o'zgarmaganmi? **C5**.
9. Aks holda **C8**.

5-qadam 6–8-qadamlardan oldin turadi, chunki XBRL a'zosi "reclassification" yoki "accounting principle" deyishi mumkin, matn esa xato deydi. Bunday holda matn ustun.

## 5. Dalil turlari (`gold_evidence_type`)

| Kod | Dalil | Kuchi |
|---|---|---|
| E1 | Standart XBRL a'zosi yoki o'qi (srt/us-gaap) | o'rta: emitentlar noto'g'ri ishlatishi mumkin (C5/C7 da ko'p) |
| E2 | Custom a'zo yoki o'q nomi | past–o'rta |
| E3 | Filing matni: izoh, "As Restated/Revised", Explanatory Note | yuqori |
| E4 | 8-K Item 4.02 matni | yuqori (C6a uchun) |
| E5 | Arifmetik yoki tuzilmaviy belgi (nisbat, yaxlitlash, jami summalar testi) | C3 uchun yuqori, boshqalar uchun past |
| E6 | HTML hisobotlarni bevosita solishtirish | yuqori |

Oltin yorliq kamida bitta E3, E4 yoki E6 dalilga tayanishi kerak. Faqat E1/E2/E5 ga tayangan yorliqning `gold_confidence` qiymati "low" bo'ladi. C3 uchun E5 yetarli.

## 6. Ortogonal atributlar (sinf emas)

- **fact_role:** ORIGINAL · PREVIOUSLY_REPORTED (`ScenarioPreviouslyReportedMember`) · ADJUSTMENT · RESTATED · COMPARATIVE_REPEAT. Bu v0.5 dagi C2/C3/C4 g'oyalarining to'g'ri o'rni.
- **event_link:** 4.02 hodisasi, link turi (AMENDMENT / NEXT_ORIGINAL), davr qamrab olinganmi.
- **irregularity** (faqat C6 uchun).
- **materiality:** Big R / little r (C6a/C6b).

## 7. Standartlar va adabiyot bilan bog'lanish

| Sinf | Buxgalteriya asosi | XBRL asosi | Adabiyot |
|---|---|---|---|
| C1 | ASC 250 tashqarisida; SEC Rule 13a-10 (transition report) | context period | — |
| C2 | — | FASB taxonomy deprecations | FinTagging (Wang va b., 2025): konseptni bog'lash |
| C3 | ASC 260-10-55-12 (split) | `decimals`, unit, balance type | Debreceny va b. (2010): XBRL sifati |
| C4 | ASC 205-20, ASC 280, ASC 250 (reporting entity), ASC 805-50 | ChangeInReportingEntityAdjustmentMember | — |
| C5 | Reg S-X 3-01…; "conform" amaliyoti | ReclassificationAdjustmentMember | dev.to (restatement vs comparative reclassification) |
| C6 | ASC 250-10 (error), SAB 108, 8-K Item 4.02 | ErrorCorrectionAdjustmentMember | Hennes va b. (2008); Choudhary va b. (2021); JIS 35(3) |
| C7 | ASC 250 (principle, estimate), ASC 805-10-25-13 | AccountingStandardsUpdateAdjustmentMember, AdjustmentsForNewAccountingPronouncementsAxis | Lyle va b. (2024): Compustat qayta yozishi |
| C8 | — | — | — |

## 8. Ochiq savollar (oltin namunadan keyin hal qilinadi)

1. C4↔C5 chegarasi: discontinued operations qaysi sinfda bo'lishi kerak? Joriy konvensiya C4. Kelishuv (κ) past chiqsa, ikkalasi birlashtiriladi.
2. C3-sign: XBRL ishora xatosi va haqiqiy tuzatishni HTML'siz ajratib bo'lmaydi. Ehtimol C3/C6 qarori faqat E6 bilan qabul qilinadi.
3. C6a/C6b: `period_covered` (davr oxiri ≤ 8-K sanasi) faqat proksi. Aniq non-reliance davrlari 8-K matnidan olinishi kerak (keyingi bosqich).
4. Sinflar soni: oltin namunada C1 va C2 kam uchrasa, ular "XBRL-level change" deb bitta sinfga birlashtirilishi mumkin. Maqolada 8 sinf ham, birlashtirilgan 5 sinf ham ko'rsatiladi.
