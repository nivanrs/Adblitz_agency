# D05 | AdBlitz Agency: Marketing Campaign Tracker (6/6)

## 📝 Catatan / Insight

- `make_presentation.py` adalah script matplotlib yang generate PDF multi-halaman — setiap halaman = satu insight utama dengan layout dark Signal Noir
- Struktur PDF: halaman 1 (cover + KPI summary), halaman 2 (channel performance ROAS/CPA), halaman 3 (spend vs revenue trend), halaman 4 (scatter efficiency), halaman 5 (rekomendasi budget allocation)
- `from matplotlib.backends.backend_pdf import PdfPages` — gunakan ini untuk multi-page PDF dalam satu file
- Setiap halaman dibangun dengan `fig, axes = plt.subplots(...)` — pastikan ukuran figure konsisten (misal 16×9 inch untuk landscape)
- Teks headline di setiap halaman: font besar (36–48pt), bold, warna putih atau gold — ini yang pertama dibaca klien
- Final check: buka `adblitz_presentation.pdf` dan review setiap halaman dari perspektif klien non-teknis

---
## 🚀 Action Items (Langkah Praktek)

- [ ] Jalankan `python make_presentation.py` dari direktori `day_5_Adblitz_agency/`
- [ ] Buka `adblitz_presentation.pdf` — review semua halaman untuk keterbacaan dan akurasi angka
- [ ] Pastikan semua metrik di PDF konsisten dengan angka di notebook (tidak ada discrepancy)
- [ ] Cek PDF di berbagai ukuran tampilan: apakah chart masih terbaca jelas saat di-zoom out?
- [ ] Simpan versi final notebook dengan nama `analysis_final.ipynb` atau pastikan `analysis.ipynb` sudah bersih dari debugging output
