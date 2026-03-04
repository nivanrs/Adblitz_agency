# Proyek: Marketing Campaign Analytics — AdBlitz Agency

## Ringkasan
Analisis performa kampanye digital multi-channel (Facebook, Google Ads, Instagram, TikTok) untuk agensi periklanan. Dataset mencakup 1.000 kampanye dengan metrik impressions, clicks, spend, conversions, dan revenue dalam IDR. Output akhir berupa PDF presentation multi-halaman siap dipresentasikan ke klien.

## Tech Stack
- Python (pandas, matplotlib, seaborn)
- DuckDB + JupySQL untuk query SQL langsung pada CSV
- Jupyter Notebook
- Matplotlib PDF generator (make_presentation.py)

## Tujuan Analisis
- Mengidentifikasi channel dengan performa terbaik berdasarkan ROAS dan CPA
- Menganalisis tren pengeluaran vs revenue per bulan dan per channel
- Menghasilkan insight yang dapat digunakan untuk optimasi budget kampanye

## Langkah Pengerjaan
1. Load dataset dan eksplorasi awal — struktur, tipe data, distribusi per channel
2. Data cleaning — deteksi anomali: nilai negatif, duplikat, future dates, zero impressions
3. Analisis efisiensi channel: CTR dan CPC per platform
4. Analisis return: ROAS, CPA, CVR per channel
5. Visualisasi — bar chart ranking, line chart tren, scatter spend vs revenue
6. Generate PDF presentation multi-halaman dengan Signal Noir design
