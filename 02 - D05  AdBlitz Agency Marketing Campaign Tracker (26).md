# D05 | AdBlitz Agency: Marketing Campaign Tracker (2/6)

## 📝 Catatan / Insight

- Anomali yang wajib dicek: nilai negatif di Spend/Revenue (operasional tidak mungkin negatif), Impressions = 0 (menyebabkan CTR = 0/0), duplikat CampaignID per tanggal yang sama
- Future dates: record dengan tanggal di atas hari analisis dilakukan harus di-flag sebagai anomali data entry
- Zero Clicks dengan Spend > 0 bisa terjadi (campaign berjalan tapi tidak ada yang klik) — ini valid, bukan anomali
- Zero Impressions dengan Spend > 0 adalah anomali — tidak mungkin ada spend tanpa ada impression
- Buat `df_anomaly` yang berisi semua baris anomali dengan kolom tambahan `anomaly_type`
- Setelah cleaning, simpan `df_clean` dan catat berapa baris yang dihapus vs dipertahankan

---
## 🚀 Action Items (Langkah Praktek)

- [ ] Deteksi nilai negatif: `df[(df['Spend'] < 0) | (df['Revenue'] < 0) | (df['Impressions'] < 0)]`
- [ ] Deteksi zero impressions: `df[df['Impressions'] == 0]` — flagging sebagai anomali
- [ ] Deteksi duplikat: `df.duplicated(subset=['CampaignID', 'Date', 'Channel']).sum()`
- [ ] Buat `anomaly_log` DataFrame dengan kolom `row_index`, `anomaly_type`, `affected_columns`, `values`
- [ ] Buat `df_clean` setelah remove semua anomali, print: `f"Rows removed: {len(df) - len(df_clean)}"`
