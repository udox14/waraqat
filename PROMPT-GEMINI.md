# Perintah untuk Gemini

Tempel salah satu blok di bawah ke Gemini (Antigravity) yang membuka folder `C:\DATA\waraqat`.

## A. Sampel (sesi pertama)

```
Kamu mengerjakan proyek buku digital Syarh al-Waraqat (al-Mahalli atas matan al-Juwaini) di folder ini.

1. Baca utuh: PANDUAN.md, AGENTS.md, PROGRES.md. Ikuti semuanya. Jangan membaca data.json atau dist/.
2. Kerjakan SAMPEL saja: bahasan 00-001 dan 00-003, lalu syarah/00/kitab.json (isi kn, id, intro, bg; ks/ms/lt boleh menyusul).
   Untuk tiap bahasan:
   - python3 ambil.py NN-UUU --html  (baca MATAN RUJUKAN dan teks sumber)
   - Tulis syarah/00/NN-UUU.json sesuai PANDUAN §4. Harakat penuh di seluruh mt.
   - Tandai matan dengan <span class="m"> secara MANUAL kata demi kata terhadap MATAN RUJUKAN (PANDUAN §3.2);
     tebakan mesin sering salah (misalnya فالواجب, فالأصل tidak tertandai, بالواجب salah tertandai).
   - Contoh dan terapan harus banyak dan beragam (klasik, sehari-hari, kontemporer); tiap contoh ada kasus + terapan.
   - SVG kreatif (bukan kotak-kotak), hanya kelas sv-*.
   - Jangan mengarang nomor/derajat hadits, lafaz ayat, nukilan ulama, atau kaidah berbahasa Arab.
3. python3 cek_mutu.py 00-001 dan python3 cek_mutu.py 00-003 sampai TOTAL ISSUES: 0 (perbaiki isinya, jangan mengakali).
4. python3 build.py tanpa GALAT.
5. Perbarui bagian manual PROGRES.md (posisi terakhir, istilah baku baru, catatan sumber, log).
6. Lapor singkat: bahasan selesai, perbedaan matan yang dicatat di mkor, koreksi kor, hal yang perlu dicek Udox.
Berhenti setelah sampel; jangan lanjut ke bahasan lain sebelum Udox menyetujui.
```

## B. Eksekusi per bab (setelah sampel disetujui dan PANDUAN dikunci)

```
Lanjutkan proyek Syarh al-Waraqat di folder ini.
1. Baca utuh PANDUAN.md, AGENTS.md, PROGRES.md. Pakai syarah/00/00-001.json dan 00-003.json sebagai standar mutu (gaya, kedalaman, jumlah contoh).
2. Kerjakan bab N (python3 ambil.py N untuk daftar bahasannya): semua bahasan NN-UUU, lalu syarah/NN/kitab.json lengkap (intro, bg, ks, ms, lt).
   Boleh memakai sub-agent per bahasan, tetapi setiap file wajib lulus python3 cek_mutu.py NN-UUU dengan TOTAL ISSUES: 0.
3. Penutup bab: python3 cek_mutu.py N --lengkap → 0, lalu python3 build.py tanpa GALAT.
4. Perbarui PROGRES.md dan lapor singkat (termasuk mkor/kor dan rujukan yang perlu dicek).
```
