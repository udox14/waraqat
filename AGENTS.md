# Aturan Wajib Proyek Syarh al-Waraqat (`C:\DATA\waraqat`)

Melengkapi `PANDUAN.md` dan `PROGRES.md` (ketiganya wajib dibaca di awal sesi). Jangan membaca `data.json` atau `dist/` langsung; pakai `ambil.py`.

## 1. Gerbang mutu
- Setiap bahasan yang ditulis/diubah **wajib lulus** `python3 cek_mutu.py <bahasan/rentang>` dengan **`TOTAL ISSUES: 0`** sebelum `python3 build.py`.
- `python3 build.py` wajib selesai tanpa GALAT. Perbarui `PROGRES.md` di akhir sesi.
- Sebelum satu bab dinyatakan selesai: `python3 cek_mutu.py N --lengkap` → 0.
- `AMBANG` di `cek_mutu.py` hanya diubah atas permintaan Udox. Jangan menulis isi asal-asalan demi lulus ambang.

## 2. Isi kitab tidak boleh dikurangi
- `mt` memuat **seluruh** teks syarah al-Mahalli bahasan itu, berharakat penuh. Pemeriksaan `TIDAK UTUH` tidak boleh diakali.
- `mtr` menerjemahkan lafaz matan saja (utuh); `tr` menerjemahkan **seluruh** `mt`. Dilarang meringkas atau melompati kalimat.
- Koreksi salah ketik sumber hanya lewat `kor`; perbedaan matan hanya dijelaskan di `mkor`.
- Yang dimuat hanya teks al-Mahalli: catatan kaki, kajian, dan judul muhaqqiq tidak disalin.

## 3. Matan
- Penandaan `<span class="m">` **diperiksa manual kata demi kata** terhadap MATAN RUJUKAN (`ambil.py`). Tebakan mesin tidak boleh diterima begitu saja.

## 4. Kejujuran sumber
- Jangan mengarang: nomor/derajat hadits, lafaz ayat, nukilan ulama, kaidah berbahasa Arab. Ragu → sebut secara umum, `tq`, atau jangan dipakai.
- Rujukan luar `sumber/` → parafrase Indonesia dengan atribusi, tanpa kutipan Arab dan tanpa nomor halaman.

## 5. Gaya
- Bahasa Indonesia natural dan hangat; tanpa kata "unit"/"halaman"/kode internal di teks pembaca (pakai "bahasan").
- ﷺ di terjemah dan prosa; di `mt` shalawat ditulis seperti kitab. Eja **taubat**.
- Mufradat `mf`: `<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>…`, tanpa `<thead>/<tbody>`; `mfn` = jumlah baris.
- Contoh **banyak dan beragam**; tiap contoh punya kasus dan terapan kaidah.
- SVG: **kreatif dan ilustratif, bukan kotak-kotak** (PANDUAN §9). Hanya kelas `sv-*`, tanpa `#hex`. Larangan `<a href="#…">`.
- Bila Playwright tersedia: `python3 cek_svg.py <bahasan>` → `SVG bermasalah: 0` (cek tabrakan teks/garis di lebar ponsel).
