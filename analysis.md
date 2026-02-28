# Marketing Campaign Analysis — AdBlitz Agency

**Dataset:** `dataset/data.csv` | 1.000 kampanye | Jan 2025 – Mei 2026
**Tools:** Python (analisis) | Google Sheets/Excel (tracker & dashboard)

---

## 1. Overall Performance

| Metrik | Nilai |
|--------|-------|
| Total Kampanye | 1.000 |
| Total Impressions | 49.612.530 |
| Total Clicks | 1.758.478 |
| Total Spend | Rp 5.225.951.852 |
| Total Revenue | Rp 60.996.610.679 |
| **Overall ROAS** | **11,67x** |
| Overall CTR | 3,54% |
| Overall CPA | Rp 53.904 |
| **Total Profit** | **Rp 55.770.658.827** |

> Secara keseluruhan portfolio iklan AdBlitz **sangat profitable** — setiap Rp 1 yang dikeluarkan menghasilkan Rp 11,67 revenue.

---

## 2. Performa per Channel

| Channel | Campaigns | Spend | Revenue | ROAS | CTR | CVR | CPA |
|---------|-----------|-------|---------|------|-----|-----|-----|
| **Facebook** | 251 | Rp 588 jt | Rp 9,3 M | **15,88x** | 3,05% | 4,95% | Rp 30.275 |
| **Instagram** | 263 | Rp 401 jt | Rp 6,3 M | **15,58x** | 2,57% | 4,38% | Rp 27.755 |
| **Google Ads** | 228 | Rp 4,0 M | Rp 44,2 M | 10,96x | **6,69%** | **7,40%** | Rp 68.063 |
| **TikTok** | 258 | Rp 206 jt | Rp 1,2 M | 5,97x | 1,97% | 1,63% | Rp 53.551 |

### Insight Kunci per Channel

**Facebook** — Efisiensi tertinggi (ROAS 15,88x), CPA paling murah kedua. Channel paling cost-efficient untuk konversi.

**Instagram** — ROAS kompetitif (15,58x) dengan CPA termurah (Rp 27.755). Budget kecil tapi menghasilkan profit solid.

**Google Ads** — Menyerap 77% total spend tapi juga menghasilkan 72% total revenue. CTR dan CVR tertinggi — trafik yang datang lebih qualified. Mahal per konversi (CPA Rp 68K) tapi volume besar.

**TikTok** — Performa terendah (ROAS 5,97x, CVR 1,63%). Masih profitable tapi jauh di bawah channel lain. Perlu evaluasi ulang strategi kreatif atau targeting.

### Rekomendasi Alokasi Budget

```
Priority 1: Facebook + Instagram  →  Pertahankan/naikkan budget (ROAS > 15x)
Priority 2: Google Ads            →  Optimasi CPA, sudah volume tinggi
Priority 3: TikTok                →  Review strategi, ROAS baru 5,97x
```

---

## 3. Tren Bulanan (2025–2026)

| Bulan | Spend | Revenue | ROAS |
|-------|-------|---------|------|
| Jan 2025 | Rp 339 jt | Rp 4,67 M | 13,77x |
| Feb 2025 | Rp 403 jt | Rp 4,97 M | 12,32x |
| Mar 2025 | Rp 502 jt | Rp 6,59 M | 13,12x |
| Apr 2025 | Rp 362 jt | Rp 4,09 M | 11,31x |
| Mei 2025 | Rp 442 jt | Rp 5,96 M | 13,48x |
| Jun 2025 | Rp 377 jt | Rp 5,05 M | 13,40x |
| **Jul 2025** | Rp 407 jt | Rp 3,90 M | **9,58x** ← drop |
| **Agu 2025** | Rp 332 jt | Rp 3,44 M | **10,38x** |
| Sep 2025 | Rp 545 jt | Rp 5,47 M | 10,04x |
| Okt 2025 | Rp 234 jt | Rp 2,37 M | 10,12x |
| Nov 2025 | Rp 343 jt | Rp 3,86 M | 11,25x |
| Des 2025 | Rp 412 jt | Rp 4,58 M | 11,11x |
| Jan 2026 | Rp 482 jt | Rp 5,72 M | 11,86x |

**Pola:**
- ROAS paling tinggi di **Q1 2025** (Jan–Mar), rata-rata ~13x
- **Drop di Jul–Okt 2025** — ROAS turun ke ~10x, perlu investigasi (musim rendah? perubahan strategi?)
- Recovery di **Q4 2025** dan **Jan 2026**

---

## 4. Data Quality Issues

Ditemukan **18 kampanye bermasalah** yang perlu dibersihkan sebelum analisis lanjutan:

| Masalah | Jumlah Kampanye |
|---------|----------------|
| Nilai negatif (Spend/Revenue/etc.) | 10 |
| Spend = 0 | 8 |
| Revenue = 0 | 8 |

**Contoh anomali:**
- `CMP_0477` — Spend **negatif** (-Rp 19.971) → data entry error
- `CMP_0779` — Revenue **negatif** (-Rp 814.089) → refund/chargeback?
- `CMP_0140` — ROAS -7,70x, Revenue -Rp 17,6 jt → kampanye dengan kerugian terbesar

> **Action item:** Filter rows dengan Spend ≤ 0 atau Revenue < 0 sebelum menghitung aggregate metrics.

---

## 5. Top & Bottom Kampanye

### Top 5 by ROAS
| CampaignID | Channel | Date | ROAS | Spend | Revenue |
|-----------|---------|------|------|-------|---------|
| CMP_0753 | Instagram | 2025-10-30 | 89,3x | Rp 475K | Rp 42,5 jt |
| CMP_0911 | Facebook | 2026-01-03 | 83,5x | Rp 17K | Rp 1,4 jt |
| CMP_0354 | Facebook | 2025-05-25 | 76,1x | Rp 923K | Rp 70,2 jt |
| CMP_0090 | Facebook | 2025-02-08 | 70,7x | Rp 369K | Rp 26,1 jt |
| CMP_0020 | Facebook | 2025-01-10 | 70,1x | Rp 431K | Rp 30,2 jt |

### Bottom 5 by ROAS (termasuk anomali)
| CampaignID | Channel | Date | ROAS | Catatan |
|-----------|---------|------|------|---------|
| CMP_0140 | Facebook | 2025-02-27 | -7,70x | Revenue negatif — kerugian terbesar |
| CMP_0470 | TikTok | 2025-07-08 | -3,72x | Revenue negatif |
| CMP_0779 | TikTok | 2025-11-10 | -1,71x | Revenue negatif |
| CMP_0509 | Instagram | 2025-07-25 | 0x | Revenue = 0 |
| CMP_0477 | Instagram | 2025-07-12 | 0x | Spend negatif |

---

## 6. Kesimpulan & Next Steps

### Kesimpulan
1. **Portfolio secara keseluruhan sangat profitable** — ROAS 11,67x jauh di atas benchmark industri (>3x sudah baik)
2. **Facebook & Instagram** adalah channel paling efisien (ROAS >15x)
3. **Google Ads** menggerakkan volume terbesar tapi butuh optimasi CPA
4. **TikTok** butuh review strategi — ROAS rendah dibanding channel lain
5. **Jul–Okt 2025** adalah periode performa rendah — perlu analisis penyebab

### Langkah Selanjutnya
- [ ] Bersihkan 18 baris data anomali (negatif / zero)
- [ ] Analisis kampanye top performer: apa yang membuat ROAS >70x? (audience, creative, timing)
- [ ] Audit TikTok campaigns: apakah creative atau targeting yang perlu diubah?
- [ ] Investigasi Jul–Okt 2025: faktor eksternal (kompetitor, musim) atau internal?
- [ ] Buat dashboard di Google Sheets dengan filter by channel & month
