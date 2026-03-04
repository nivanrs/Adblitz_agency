# Marketing Campaign Analytics — AdBlitz Agency

![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=flat-square&logo=python&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-SQL-FFC107?style=flat-square)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white)

---

## Overview

Analisis performa kampanye iklan digital multi-channel untuk AdBlitz Agency. Dataset mencakup 1.000 rekaman kampanye dari 4 platform (Facebook, Google Ads, Instagram, TikTok) dengan metrik lengkap: impressions, clicks, spend, conversions, dan revenue dalam IDR.

Fokus utama: mengidentifikasi channel paling efisien berdasarkan ROAS dan CPA, menganalisis tren bulanan, dan menghasilkan PDF presentation siap klien menggunakan desain Signal Noir (dark aesthetic).

---

## Data Source

| Property | Value |
|---|---|
| File | `dataset/data.csv` |
| Records | 1.000 kampanye |
| Date Range | Januari 2025 – Mei 2026 |
| Channels | Facebook, Google Ads, Instagram, TikTok |

### Schema

| Kolom | Tipe | Deskripsi |
|-------|------|-----------|
| `CampaignID` | string | ID unik kampanye (e.g. `CMP_0522`) |
| `Channel` | string | Platform iklan |
| `Date` | date | Tanggal kampanye (YYYY-MM-DD) |
| `Impressions` | integer | Total tayangan iklan |
| `Clicks` | integer | Total klik |
| `Spend` | integer | Biaya iklan dalam IDR |
| `Conversions` | integer | Total konversi |
| `Revenue` | integer | Revenue yang dihasilkan dalam IDR |

---

## Derived Metrics

| Metrik | Formula | Interpretasi |
|--------|---------|--------------|
| CTR | Clicks / Impressions | Daya tarik kreatif iklan |
| CPC | Spend / Clicks | Biaya per klik |
| CPA | Spend / Conversions | Biaya per konversi |
| ROAS | Revenue / Spend | Return per Rp yang dibelanjakan |
| CVR | Conversions / Clicks | Kualitas traffic ke landing page |

---

## Analysis Phases

| Fase | Deskripsi |
|------|-----------|
| 1. Load & EDA | Load CSV, parse tanggal, distribusi per channel |
| 2. Data Cleaning | Deteksi nilai negatif, zero impressions, duplikat — buat anomaly log |
| 3. Channel Efficiency | Hitung dan bandingkan CTR & CPC per platform |
| 4. Return Analysis | Hitung ROAS, CPA, CVR — ranking channel berdasarkan profitabilitas |
| 5. Visualization | Bar chart, line chart tren, scatter spend vs revenue (Signal Noir style) |
| 6. PDF Presentation | Generate `adblitz_presentation.pdf` dengan `make_presentation.py` |

---

## Project Structure

```
Adblitz_agency/
├── dataset/
│   ├── data.csv                    # Dataset 1.000 kampanye
│   └── data.xlsx
├── analysis.ipynb                  # Notebook analisis utama
├── make_presentation.py            # Script generator PDF presentation
├── adblitz_presentation.pdf        # Output: PDF presentation final
├── channel_performance.png         # Chart: ROAS per channel
├── monthly_trend.png               # Chart: Spend vs Revenue trend
├── scatter_spend_revenue.png       # Chart: Scatter efficiency analysis
├── design_philosophy.md            # Signal Noir design system
├── Marketing Campaign - windata.id.pdf  # Referensi analisis
├── catatan_belajar.md
└── README.md
```

---

## How to Run

```bash
# Install dependencies
pip install pandas matplotlib seaborn duckdb jupysql openpyxl

# Launch notebook
jupyter notebook analysis.ipynb

# Generate PDF presentation
python make_presentation.py
```

Output: `adblitz_presentation.pdf` — PDF multi-halaman dengan layout Signal Noir.

---

## Signal Noir Design System

Semua visualisasi mengikuti **Signal Noir** — filosofi desain data berbasis dark aesthetic:
- Background: Deep navy `#0D1B2A`
- Palette: Electric accent per channel, gold untuk emphasis
- Typography: Bold besar untuk angka KPI, thin untuk label pendukung
- Prinsip: Setiap elemen visual harus earn its place by carrying meaning

Detail: `design_philosophy.md`

---

## Tech Stack

| Tool | Fungsi |
|------|--------|
| pandas | Data wrangling dan feature engineering |
| DuckDB + JupySQL | SQL query langsung pada CSV (`%sql` magic cells) |
| matplotlib | Chart PNG dan PDF multi-halaman |
| seaborn | Heatmap dan correlation plots |
