# D05 | AdBlitz Agency: Marketing Campaign Tracker (5/6)

## 📝 Catatan / Insight

- Chart set standar untuk analisis campaign: (1) bar chart ROAS per channel, (2) line chart monthly spend vs revenue, (3) scatter Spend vs Revenue color-coded per channel, (4) heatmap channel performance
- Signal Noir design: background `#0D1B2A` (deep navy), warna accent per channel, gold untuk highlight, angka KPI besar dengan label tipis
- `plt.rcParams['figure.facecolor'] = '#0D1B2A'` untuk set dark background secara global
- Scatter plot sangat efektif untuk melihat channel mana yang high-spend tapi low-return — titik yang jauh dari diagonal = inefficient
- Anotasi channel label di scatter dengan `ax.annotate(channel, (x_centroid, y_centroid))` agar langsung terbaca
- Simpan semua chart sebagai PNG sebelum masuk ke fase PDF generation

---
## 🚀 Action Items (Langkah Praktek)

- [ ] Set dark theme global: `plt.rcParams.update({'figure.facecolor': '#0D1B2A', 'axes.facecolor': '#0D1B2A', 'text.color': 'white'})`
- [ ] Buat `channel_performance.png`: horizontal bar chart ROAS per channel, sorted, dengan annotasi angka
- [ ] Buat `monthly_trend.png`: dual-line chart spend vs revenue per bulan per channel (multi-series)
- [ ] Buat `scatter_spend_revenue.png`: scatter dengan color per channel, diagonal reference line y=x, channel label annotations
- [ ] Review 3 chart: konsistensi warna per channel, keterbacaan label, dan apakah insight utama langsung terlihat
