# PROGRES Syarh al-Waraqat

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-05 12:36 WIB_

- Bahasan berterjemah: **0 / 46** · bersyarah: **0**
- Takhrij tercatat: 0
- File syarah bahasan: (belum ada)
<!-- OTOMATIS:SELESAI -->

## Posisi terakhir

- Alat siap (2026-12-05). Belum ada bahasan yang disyarah.
- Berikutnya: **sampel** `00-001` (pembuka, ashl dan far'), `00-003` (hukum tujuh: wajib dan sunnah), dan `syarah/00/kitab.json` (intro + bagan). Tunggu review Udox sebelum lanjut.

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
| الْوَاجِبُ / الْمَنْدُوْبُ / الْمُبَاحُ / الْمَحْظُوْرُ / الْمَكْرُوْهُ | wajib / sunnah (mandub) / mubah / haram (mahzhur) / makruh |
| الصَّحِيْحُ / الْبَاطِلُ | sah / batal |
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

## Log

- 2026-12-05: Alat dibuat (parse, ambil, cek_mutu, build, template, style, PANDUAN, AGENTS, PROMPT-GEMINI). 16 bab, 46 bahasan, 21.470 huruf Arab.
