# D05 | AdBlitz Agency: Marketing Campaign Tracker (4/6)

## 📝 Catatan / Insight

- ROAS (Return on Ad Spend) = Revenue / Spend — setiap Rp 1 yang dibelanjakan menghasilkan berapa Rp revenue? ROAS > 1 = profitable
- CPA (Cost Per Acquisition) = Spend / Conversions — biaya untuk mendapatkan satu konversi (pembelian/lead/signup)
- CVR (Conversion Rate) = Conversions / Clicks — mengukur kualitas traffic yang datang ke landing page
- Channel ranking by ROAS sering berbeda dari ranking by CTR — channel yang "murah" tidak selalu yang paling menguntungkan
- Analisis lanjutan: ROAS per bulan per channel — apakah ada channel yang ROAS-nya memburuk di bulan tertentu?
- Target ROAS yang baik bergantung pada industri: e-commerce biasanya target ROAS 3–5×, B2B bisa lebih rendah

---
## 🚀 Action Items (Langkah Praktek)

- [ ] Tambahkan kolom: `df['ROAS'] = df['Revenue'] / df['Spend'].replace(0, pd.NA)`
- [ ] Tambahkan kolom: `df['CPA'] = df['Spend'] / df['Conversions'].replace(0, pd.NA)`
- [ ] Tambahkan kolom: `df['CVR'] = df['Conversions'] / df['Clicks'].replace(0, pd.NA)`
- [ ] Buat tabel ranking channel berdasarkan ROAS: `df.groupby('Channel')['ROAS'].mean().sort_values(ascending=False)`
- [ ] Analisis ROAS per bulan per channel: `df.groupby([df['Date'].dt.to_period('M'), 'Channel'])['ROAS'].mean().unstack()`
