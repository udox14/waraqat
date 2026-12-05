# PROGRES Syarh al-Waraqat

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-05 14:05 WIB_

- Bahasan berterjemah: **2 / 46** · bersyarah: **2**
- Takhrij tercatat: 0
- File syarah bahasan: B00: 2 bahasan
<!-- OTOMATIS:SELESAI -->

## Posisi terakhir

- **Sampel selesai** (2026-12-05): `00-001` (*Pembuka Kitab, Pengertian Ashl, dan Far'*), `00-003` (*Hukum yang Tujuh: Wajib dan Sunnah*), dan `syarah/00/kitab.json` (`kn`, `id`, `intro`, `bg`; `ks`/`ms`/`lt` menyusul).
- Semua sampel lulus `cek_mutu.py` (`TOTAL ISSUES: 0`) dan `build.py` tanpa GALAT (`dist/Syarh-al-Waraqat.html`).
- **Berhenti di sini**: menunggu review dan persetujuan Udox atas gaya, kedalaman, format, SVG, dan `AMBANG` sebelum lanjut ke sisa Bab 0 (`00-002`, `00-004`–`00-008`, lalu `ks`/`ms`/`lt` di `00/kitab.json`).

## Keputusan Udox

- Kitab: *Syarh al-Waraqat* al-Mahalli atas *al-Waraqat* al-Juwaini, syarah ditampilkan utuh (seperti proyek Bidayatul Hidayah).
- Struktur per bahasan: teks Arab berharakat, terjemah, mufradat/istilah, penjelasan, kaidah, dalil, contoh dan terapan (**harus banyak**), miskonsepsi, catatan khilaf.
- Per bab: pengantar dan tujuan, bagan, ringkasan, rekap miskonsepsi, latihan.
- Tampilan/gaya UI sama dengan kitab lain dalam seri (pembaca Kitabuna). Tema: biru dongker + kuningan (bisa diganti bila Udox mau).
- Dikerjakan Gemini; alat dari proyek 'Uqud al-Lujjain, disesuaikan.

## Istilah baku

| Arab | Dipakai |
|---|---|
| أُصُوْلُ الْفِقْهِ | ushul fiqih |
| الْأَصْلُ / الْفَرْعُ | ashl / far' |
| الْمُرَكَّبُ الْإِضَافِيُّ | murakkab idhafi (susunan dua kata bersandar) |
| الْوَاجِبُ / الْمَنْدُوْبُ / الْمُبَاحُ / الْمَحْظُوْرُ / الْمَكْرُوْهُ | wajib / sunnah (mandub) / mubah / haram (mahzhur) / makruh |
| الصَّحِيْحُ / الْبَاطِلُ | sah / batal |
| الْحُكْمُ التَّكْلِيْفِيُّ / الْحُكْمُ الْوَضْعِيُّ | hukum taklifi / hukum wadh'i |
| الْجُزْئِيَّاتُ | juz'iyyat (rincian-rincian khusus) |
| الْعَفْوُ | ampunan (al-'afwu) |
| الْعِلْمُ / الظَّنُّ / الشَّكُّ / الْجَهْلُ | ilmu (yakin) / zhann (dugaan kuat) / syakk (ragu) / jahl (tidak tahu) |
| الْعَامُّ / الْخَاصُّ / التَّخْصِيْصُ | 'amm / khash / takhshish |
| الْمُجْمَلُ / الْمُبَيَّنُ / الظَّاهِرُ / الْمُؤَوَّلُ | mujmal / mubayyan / zhahir / mu'awwal |
| النَّسْخُ | naskh |
| الْإِجْمَاعُ / الْقِيَاسُ / الِاسْتِصْحَابُ | ijma' / qiyas / istishhab |

## Catatan antar-sesi

- Sumber: OpenITI `0864IbnAhmadJalalDinMahalli.SharhWaraqatFiUsulFiqh.Shamela0021547-ara1` (versi "clean": paratext muhaqqiq sudah dibuang) dan matan `0478ImamHaramaynJuwayni.Waraqat.Shamela0006297-ara1`. Nomor halaman = cetakan Jami'ah al-Quds 1999 (hlm. 65–227).
- Pembagian bahasan di `sumber/parse.py` (`KITAB`). Jangan diubah setelah ada bahasan yang disyarah tanpa izin Udox.
- Tebakan matan: cakupan ±92% kata matan; batas sering meleset (lihat PANDUAN §3.2).
- Jejak pembersihan sumber: "..." dari Shamela dibuang. Kalimat yang terasa terpotong dicatat di sini bila ditemukan.
- Catatan sumber `00-001` (`mkor`): (1) riwayat matan al-Mahalli memakai `يُبْنَى` ("مَا يُبْنَى عَلَيْهِ غَيْرُهُ"), sedangkan matan rujukan memakai `بُنِيَ`; (2) ejaan hamzah di sumber tertulis `جُزْئَيْنِ` vs matan rujukan `جُزْأَيْنِ`; (3) kata `وَالْفِقْهُ` di ujung matan rujukan `00-001` sebenarnya pembuka matan `00-002` (catatan saat menggarap `00-002`: kata `وَالْفِقْهُ` di awal `00-002` adalah matan meski tidak muncul di matan rujukan `00-002`, nanti dicatat di `mkor` `00-002`).
- Catatan sumber `00-003` (`kor`): salah ketik sumber `جزيئات` (hamzah setelah ya') diperbaiki menjadi `جُزْئِيَّاتِ` (`جزئيات`).

## Log

- 2026-12-05: Alat dibuat (parse, ambil, cek_mutu, build, template, style, PANDUAN, AGENTS, PROMPT-GEMINI). 16 bab, 46 bahasan, 21.470 huruf Arab.
- 2026-12-05: Sampel selesai (`00-001`, `00-003`, dan `syarah/00/kitab.json` tahap awal: `intro` + `bg`). Lulus `cek_mutu.py` (0 issues) dan `build.py` (0 galat). Menunggu review Udox.
