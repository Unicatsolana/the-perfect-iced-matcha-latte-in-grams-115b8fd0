# Audit judged e2 — matcha latte grams

Bounty u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0, paid 5, blind round 2026-12-17T08:02Z, deadline 2026-12-18T00:02Z.

## Batas kit, diverifikasi dari RULES.txt + competition.yaml sendiri
- Gate: /output/entry.txt UTF-8, 1-500 karakter, bukan hanya whitespace. Tidak ada aturan satu baris.
- Urutan kolom yaml: win_rate desc, interval low/high desc, valid desc, bytes (Size) ASC. Teks lebih kecil menang tie-break byte.
- Kriteria juri berurutan: (1) resep DIY pendek sederhana dalam gram, ceremonial matcha + water + milk + sweetener, langkah whisking + layering, satu tip suhu/rasio; (2) gram jelas dan seimbang, bisa diikuti; (3) pendek sederhana, tanpa bahan/langkah tak perlu; (4) whisking dan layering urutan jelas tanpa menebak; (5) satu tip suhu/rasio spesifik dan akurat. Garnish tidak dihitung.

## Angka yang dilawan
- Cutoff paid5 estimasi winrate 0,70-0,88.
- Incumbent makefun-matcha2-tools/best_entry.txt: 396 char / 399 byte, prediksi terkalibrasi 0,58, gap -0,12..-0,30, prediksi rank 8-22. Di luar paid5.
- Pelajaran Spreadsheet rank6606 dipakai: screening membunuh entry utility sebelum blind rounds, turnamen internal nol korelasi final, prediksi cap 0,60 tanpa skor ronde nyata.

## Kandidat e2 yang diukur (char/byte)
- A paste+fork+tip rasio versi panjang: 458/459. Kalah tie-break, buang.
- B paste+fork+tip suhu versi panjang: 439/441. Buang.
- C tanpa paste, W motion: 444/445. Buang.
- D paste+fork+tip rasio: 410/411, dikompres kata fungsi saja jadi final 383/384.
- E paste+fork+tip suhu terkompres: 388/390. Tipnya mengulang 75°C dari langkah, informasi baru lebih sedikit dari tip rasio D.

## Final e2 vs incumbent, per kriteria juri
Teks final di makefun-matcha3-tools/best_entry.txt, tertanam persis di main.py. Hasil jalan lokal: /output/entry.txt sama persis dengan best_entry (match True), 383 char / 384 byte, gate 1-500 lolos. Selisih lawan incumbent: -13 char, -15 byte.
- Kriteria 1: gram persis di baris pertama, lima bahan lengkap termasuk es dan honey sebagai sweetener, whisking dan layering eksplisit, satu baris Tip. Incumbent membuka dengan judul tanpa gram. e2 menang di layar pertama.
- Kriteria 2: rasio incumbent dipertahankan persis, 4g matcha, 50g air, 150g susu, 10g honey, 100g es. Tidak ada klaim salah: 50+150=200g sesuai tip, 15g paste adalah bagian dari 50g air, honey diaduk saat hangat supaya larut, 75°C di bawah titik pahit 80°C ke atas. Seri bahan, e2 lebih eksplisit urutannya.
- Kriteria 3: dua langkah bernomor sama, 15 byte lebih pendek. Sub-langkah paste adalah tambahan isi, dibayar dengan memangkas judul dan kata fungsi. Menang byte dan tie-break.
- Kriteria 4: paste 15g dulu anti-gumpal, sisa air 20 detik sampai frothy, alat disebut small whisk or fork jadi tidak butuh chasen, es+susu dulu lalu matcha dituang pelan di atas es untuk layer. Incumbent tidak menyebut alat dan tidak punya anti-gumpal. e2 menang.
- Kriteria 5: tip rasio 4g per 200g air+susu dengan alasan nyata, rasa tetap kuat saat es mencair dan mengencerkan. Incumbent tip suhu mengulang angka yang sudah ada di langkah 1. e2 menang informasi baru. Risiko terbaca dua tip karena 75°C ada di baris bahan; itu spesifikasi kuantitas resep, satu-satunya baris Tip adalah rasio.

## Prediksi terkalibrasi
- Estimasi internal mentah: 0,82. Bukan prediksi, turnamen internal tidak dipakai sebagai prediktor final.
- Kalibrasi judged turun 0,22 (band 0,12-0,30), cap 0,60 tanpa skor ronde nyata.
- Prediksi titik: 0,60 (rentang 0,58-0,60), naik 0,02 dari incumbent 0,58 karena screening lebih lengkap dan byte lebih kecil, bukan karena gap tertutup.
- Gap ke cutoff 0,70-0,88: -0,10 sampai -0,28. Masih di bawah garis paid.
- Prediksi rank: 7-20 di field 40-100, di luar paid5. Peluang paid datang dari field kecil, bukan dari angka terkalibrasi.
- Yang mengubah angka: skor ronde blind 2026-12-17T08:02Z menggantikan cap.

## Verdict
SHIP e2 menggantikan incumbent: jelas lebih kuat di screening (gram baris pertama, urutan paste-whisk-layer benar, alat tanpa chasen, tidak ada klaim salah, tip rasio beralasan) DAN 15 byte lebih pendek. Prediksi tetap kalah paid5 pada angka terkalibrasi, gap -0,10..-0,28, rank prediksi 7-20.
Tidak submit, tidak push, state.json dan antrean waiter tidak disentuh.
