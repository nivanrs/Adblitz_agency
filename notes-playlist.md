# Notes: D05 | Project: Marketing Campaign Analysis - AdBlitz Agency

**Source:** https://www.youtube.com/playlist?list=PLcIzUe1DEgTJnzyxIfZZg5mcUGiFXcVjD
**Channel:** [Windata](https://www.youtube.com/@windataid)
**Total:** 6 video • ~34 menit total

---

## Konteks Proyek

Kamu berperan sebagai **Performance Marketing Analyst** yang membantu **Ibu Maya** (Performance Lead) di **AdBlitz Agency** untuk mengoptimalkan budget iklan klien.

**Goal:** Membangun tracker otomatis yang mengukur efisiensi iklan di berbagai channel digital (Facebook, Google Ads, Instagram, TikTok).

**Tools:** Google Sheets / Excel

---

## Daftar Video

| # | Judul | Durasi |
|---|-------|--------|
| 1 | AdBlitz Agency: Marketing Campaign Tracker (1/6) | 2:36 |
| 2 | AdBlitz Agency: Marketing Campaign Tracker (2/6) | 3:29 |
| 3 | AdBlitz Agency: Marketing Campaign Tracker (3/6) | 2:36 |
| 4 | AdBlitz Agency: Marketing Campaign Tracker (4/6) | 5:33 |
| 5 | AdBlitz Agency: Marketing Campaign Tracker (5/6) | 5:27 |
| 6 | AdBlitz Agency: Marketing Campaign Tracker (6/6) | 14:49 |

---

## Yang Dipelajari

### 1. Data Cleaning
Mendeteksi dan menangani masalah kualitas data pada dataset iklan:
- Nilai negatif pada kolom Impressions, Clicks, Spend, Conversions, Revenue
- Transaksi tanpa nilai (zero/null)
- Anomali tanggal (format salah, tanggal di luar range wajar)

### 2. RoAS Performance Analysis
Menghitung efisiensi tiap channel iklan menggunakan rumus:

```
ROAS = Revenue / Spend
```

- ROAS > 1 → untung (revenue lebih besar dari spend)
- ROAS < 1 → rugi (bakar duit)
- Semakin tinggi ROAS, semakin efisien channel tersebut

### 3. Channel Efficiency Comparison
Membandingkan performa antar channel (Facebook, Google Ads, Instagram, TikTok):
- Channel mana yang paling **cuan** (ROAS tinggi)
- Channel mana yang **boros** (ROAS rendah / negatif)
- Dasar pengambilan keputusan alokasi budget

### 4. Interactive Marketing Dashboard
Membangun visualisasi di Google Sheets/Excel:
- Trend performa iklan dari waktu ke waktu
- Perbandingan **Spend vs Revenue** per channel
- Filter dinamis (by channel, by date range)

---

## Dataset

Kolom yang tersedia di `dataset/data.csv`:

| Kolom | Keterangan |
|-------|-----------|
| CampaignID | ID unik kampanye |
| Channel | Platform iklan (Facebook, Google Ads, Instagram, TikTok) |
| Date | Tanggal kampanye |
| Impressions | Total tayangan iklan |
| Clicks | Total klik |
| Spend | Biaya iklan (IDR) |
| Conversions | Total konversi |
| Revenue | Pendapatan yang dihasilkan (IDR) |

---

## Metrik Turunan Penting

| Metrik | Rumus | Keterangan |
|--------|-------|-----------|
| ROAS | Revenue / Spend | Efisiensi pengeluaran iklan |
| CTR | Clicks / Impressions | Seberapa menarik iklan diklik |
| CPC | Spend / Clicks | Biaya per klik |
| CPA | Spend / Conversions | Biaya per konversi |
| CVR | Conversions / Clicks | Tingkat konversi dari klik |
