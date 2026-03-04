# D05 | AdBlitz Agency: Marketing Campaign Tracker (3/6)

## 📝 Catatan / Insight

- CTR (Click-Through Rate) = Clicks / Impressions × 100% — mengukur daya tarik kreatif iklan terhadap audience
- CPC (Cost Per Click) = Spend / Clicks — mengukur efisiensi biaya untuk mendatangkan satu klik
- CTR rata-rata industri: Facebook ~0.9%, Google Search ~2–5%, Instagram ~0.6%, TikTok ~1–3% — gunakan sebagai benchmark
- CPC berbeda signifikan antar channel: Google Ads biasanya paling mahal karena berbasis keyword intent, TikTok biasanya paling murah
- Hati-hati dengan pembagian di mana denominator = 0 — gunakan `df['CTR'] = df['Clicks'] / df['Impressions'].replace(0, pd.NA)`
- Groupby channel kemudian hitung mean weighted (sum total / sum total) lebih akurat daripada mean of means

---
## 🚀 Action Items (Langkah Praktek)

- [ ] Tambahkan kolom: `df['CTR'] = df['Clicks'] / df['Impressions'].replace(0, pd.NA)`
- [ ] Tambahkan kolom: `df['CPC'] = df['Spend'] / df['Clicks'].replace(0, pd.NA)`
- [ ] Groupby Channel: `df.groupby('Channel')[['CTR','CPC']].mean().sort_values('CTR', ascending=False)`
- [ ] Buat tabel perbandingan CTR dan CPC per channel — identifikasi channel dengan CTR tertinggi dan CPC terendah
- [ ] Plot horizontal bar chart: CTR per channel (sorted descending) dan CPC per channel
