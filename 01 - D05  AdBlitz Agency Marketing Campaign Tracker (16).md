# D05 | AdBlitz Agency: Marketing Campaign Tracker (1/6)

## 📝 Catatan / Insight

- Dataset: 1.000 baris campaign records dengan 8 kolom — `CampaignID`, `Channel`, `Date`, `Impressions`, `Clicks`, `Spend`, `Conversions`, `Revenue` dalam IDR
- 4 channel yang dianalisis: Facebook, Google Ads, Instagram, TikTok — masing-masing memiliki karakteristik audience dan biaya yang berbeda
- Pastikan kolom `Date` sudah di-parse sebagai `datetime64` — ini kritis untuk analisis tren temporal
- EDA pertama: `df.shape`, `df.dtypes`, `df.describe()`, dan `df['Channel'].value_counts()` untuk memahami distribusi data
- Cek distribusi per channel: apakah semua 4 channel memiliki jumlah kampanye yang seimbang, atau ada channel yang dominan?
- Plotting line chart sederhana total spend per bulan sebagai langkah pertama untuk melihat tren awal

---
## 🚀 Action Items (Langkah Praktek)

- [ ] Load `dataset/data.csv` ke pandas, print `df.shape`, `df.dtypes`, dan `df.head()`
- [ ] Parse kolom Date: `df['Date'] = pd.to_datetime(df['Date'])`, sort ascending
- [ ] Print `df['Channel'].value_counts()` — berapa kampanye per channel?
- [ ] Plot line chart total spend per bulan: `df.groupby(df['Date'].dt.to_period('M'))['Spend'].sum().plot()`
- [ ] Print `df.describe()` untuk semua kolom numerik — catat nilai min/max yang mencurigakan
