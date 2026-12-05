# PROGRES Syarh al-Waraqat

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-05 17:50 WIB_

- Bahasan berterjemah: **46 / 46** · bersyarah: **46**
- Takhrij tercatat: 34
- File syarah bahasan: B00: 8 bahasan, B01: 3 bahasan, B02: 4 bahasan, B03: 1 bahasan, B04: 5 bahasan, B05: 2 bahasan, B06: 2 bahasan, B07: 3 bahasan, B08: 3 bahasan, B09: 2 bahasan, B10: 3 bahasan, B11: 3 bahasan, B12: 2 bahasan, B13: 1 bahasan, B14: 2 bahasan, B15: 2 bahasan
<!-- OTOMATIS:SELESAI -->

## Posisi terakhir

- **SELESAI 100%** (2026-12-05): seluruh **16 bab (Bab 0–15)**, **46 bahasan** (`00-001` s.d. `15-002`), dan **16 `kitab.json` lengkap** (`intro`, `bg`, `ks`, `ms`, `lt`) telah rampung.
- Seluruh bab lulus `python3 cek_mutu.py N --lengkap` (`N = 0..15`) dengan **`TOTAL ISSUES: 0`**, lulus pemeriksaan lintas kitab `python3 cek_mutu.py 00-001..15-002` dengan **`TOTAL ISSUES: 0`**, seluruh SVG bab dan bahasan organik/ilustratif (0 kotak), dan `python3 build.py` selesai tanpa galat (`dist/Syarh-al-Waraqat.html`, 1,87 MB).

## Keputusan Udox

- Kitab: *Syarh al-Waraqat* al-Mahalli atas *al-Waraqat* al-Juwaini, syarah ditampilkan utuh (seperti proyek Bidayatul Hidayah).
- Struktur per bahasan: teks Arab berharakat, terjemah, mufradat/istilah, penjelasan, kaidah, dalil, contoh dan terapan (**harus banyak**), miskonsepsi, catatan khilaf.
- Per bab: pengantar dan tujuan, bagan, ringkasan, rekap miskonsepsi, latihan.
- Tampilan/gaya UI sama dengan kitab lain dalam seri (pembaca Kitabuna). Tema: biru dongker + kuningan (bisa diganti bila Udox mau).
- Bagian **Mufradat dan Istilah** di `template.html` dibuat **default terlipat** (`<details class="mfd">` tanpa atribut `open`) atas permintaan Udox (2026-12-05).
- Sampel disetujui Udox (2026-12-05) dan seluruh kitab dirampungkan sampai tuntas.

## Istilah baku

| Arab | Dipakai |
|---|---|
| أُصُوْلُ الْفِقْهِ | ushul fiqih |
| الْأَصْلُ / الْفَرْعُ | ashl / far' |
| الْمُرَكَّبُ الْإِضَافِيُّ | murakkab idhafi (susunan dua kata bersandar) |
| الْوَاجِبُ / الْمَنْدُوْبُ / الْمُبَاحُ / الْمَحْظُوْرُ / الْمَكْرُوْهُ | wajib / sunnah (mandub) / mubah / haram (mahzhur) / makruh |
| الصَّحِيْحُ / الْبَاطِلُ | sah / batal |
| الْحُكْمُ التَّكْلِيْفِيُّ / الْحُكْمُ الْوَضْعِيُّ | hukum taklifi / hukum wadh'i |
| النُّفُوْذُ / الْاِعْتِدَادُ / الْاِمْتِثَالُ | nufudz (berlakunya akibat hukum) / i'tidad (pengakuan syariat) / imtitsal (kepatuhan) |
| الْجُزْئِيَّاتُ / الْعَفْوُ | juz'iyyat (rincian-rincian khusus) / ampunan (al-'afwu) |
| الْعِلْمُ / الظَّنُّ / الشَّكُّ / الْوَهْمُ / الْجَهْلُ | ilmu (yakin) / zhann (dugaan kuat) / syakk (ragu) / wahm (dugaan lemah) / jahl (tidak tahu: basith & murakkab) |
| الْعِلْمُ الضَّرُوْرِيُّ / الْمُكْتَسَبُ | ilmu dharuri (serta-merta) / ilmu muktasab (hasil usaha nalar) |
| النَّظَرُ / الْاِسْتِدْلَالُ / الدَّلِيْلُ | nazhar (penalaran) / istidlal (pencarian dalil) / dalil (ijmali & tafshili) |
| الْكَلَامُ / الْحَقِيْقَةُ / الْمَجَازُ | kalam / hakikat (lughawiyyah, syar'iyyah, 'urfiyyah) / majaz (ziyadah, nuqshan, naql, isti'arah) |
| الْأَمْرُ / النَّهْيُ / الصِّيْغَةُ / الْقَرِيْنَةُ | perintah (amr) / larangan (nahy) / shighat / qarinah |
| التَّكْرَارُ / الْمَرَّةُ / الْفَوْرُ / التَّرَاخِيْ | tikrar (pengulangan) / marrah (sekali) / faur (segera) / tarakhi (longgar waktu) |
| الْإِجْزَاءُ / الْعُهْدَةُ / الْفَسَادُ | ijza' (menggugurkan kewajiban) / 'uhdah (tanggungan) / fasad (rusak/batal) |
| الْعَامُّ / الْخَاصُّ / التَّخْصِيْصُ / الْاِسْتِثْنَاءُ | 'amm / khash / takhshish (muttashil & munfashil) / istitsna' (pengecualian) |
| الْمُطْلَقُ / الْمُقَيَّدُ / وَاقِعَةُ عَيْنٍ | muthlaq / muqayyad / waqi'at 'ain (kasus perseorangan) |
| الْمُجْمَلُ / الْمُبَيَّنُ / الْبَيَانُ / النَّصُّ / الظَّاهِرُ / الْمُؤَوَّلُ | mujmal / mubayyan / bayan / nash / zhahir / mu'awwal (zhahir bid-dalil) |
| الْأَفْعَالُ / الْإِقْرَارُ / الْقُرْبَةُ / الْجِبِلِّيَّةُ | perbuatan Nabi ﷺ (af'al) / persetujuan diam (iqrar) / qurbah / jibilli |
| النَّسْخُ / النَّاسِخُ / الْمَنْسُوْخُ / الرَّسْمُ | naskh / nasikh / mansukh / rasm (tilawah) |
| التَّعَارُضُ / الْجَمْعُ / التَّرْجِيْحُ / التَّوَقُّفُ | ta'arud / al-jam' (kompromi) / tarjih (penguatan) / tawaqquf (penangguhan) |
| الْإِجْمَاعُ / انْقِرَاضُ الْعَصْرِ / الْإِجْمَاعُ السُّكُوْتِيُّ | ijma' / inqiradh al-'ashr / ijma' sukuti |
| قَوْلُ الصَّحَابِيِّ / الْقَوْلُ الْجَدِيْدُ / الْقَدِيْمُ | qaul shahabi / Qaul Jadid / Qaul Qadim |
| الْخَبَرُ / الْمُتَوَاتِرُ / الْآحَادُ / الْمُسْنَدُ / الْمُرْسَلُ / الْعَنْعَنَةُ | khabar / mutawatir / ahad / musnad / mursal / 'an'anah (mu'an'an) |
| الْقِيَاسُ / الْعِلَّةُ / الْاِطِّرَادُ / النَّقْضُ | qiyas ('illah, dalalah, syabah) / 'illah / iththirad (konsistensi) / naqdh |
| الْحَظْرُ / الْإِبَاحَةُ / الِاسْتِصْحَابُ / الْعَدَمُ الْأَصْلِيُّ | hazhr / ibahah / istishhab / al-'adam al-ashli (bara'ah ashliyyah) |
| تَرْتِيْبُ الْأَدِلَّةِ / النُّطْقُ / الْجَلِيُّ / الْخَفِيُّ | tartib al-adillah / nuthq (nash langsung) / jali / khafi |
| الْمُفْتِيْ / الْمُسْتَفْتِيْ / التَّقْلِيْدُ / الْاِجْتِهَادُ | mufti / mustafti / taqlid / ijtihad (mushawwibah & mukhaththi'ah) |

## Catatan antar-sesi

- Sumber: OpenITI `0864IbnAhmadJalalDinMahalli.SharhWaraqatFiUsulFiqh.Shamela0021547-ara1` (versi "clean": paratext muhaqqiq sudah dibuang) dan matan `0478ImamHaramaynJuwayni.Waraqat.Shamela0006297-ara1`. Nomor halaman = cetakan Jami'ah al-Quds 1999 (hlm. 65–227).
- Pembagian bahasan di `sumber/parse.py` (`KITAB`). Jangan diubah setelah ada bahasan yang disyarah tanpa izin Udox.
- **Ringkasan koreksi salah ketik sumber (`kor`, 6 bahasan)**:
  - `00-003`: `"جزيئات": "جزئيات"` (`جُزْئِيَّاتِ`).
  - `01-003`: `"شيىء": "شيء"` (QS. Asy-Syura: 11).
  - `04-001`: `"الذينءامنوا": "الذين آمنوا"` (QS. al-'Ashr: 3).
  - `05-002`: `"لأن": "لأنه"` (`لِأَنَّهُ الْمَعْنَى الْحَقِيْقِيُّ`).
  - `06-001`: `"علىالاختصاص": "على الاختصاص"` (spasi hilang).
  - `15-001`: `"بناءا": "بناء"` (`بِنَاءً`).
- **Catatan naskah khusus tanpa `kor` global** (dipertahankan utuh di `mt`, dijelaskan transparan di `tr`/`ex`/`fn`):
  - `08-001` ¶6: sumber Shamela tertulis `ثم الذي يلونهم` (tunggal), dicatat lafaz *Shahihain* `الَّذِيْنَ` di `fn` #2.
  - `08-002` ¶6: tahrif cetak sumber `ومن جملته الوطء فيما فوق الإزار` (maksud ilmiah: *ghair al-wath' fima tahta al-izar*) — dipertahankan di `mt` agar tidak mengganti kata `الوطء`/`فوق` di ¶4–5, dijelaskan transparan di `tr` dan `ex`.
  - `11-002` ¶4: `بدليل يقول به القياس` dibaca `الْقَيَّاسُ` (ahli qiyas, varian naskah `القائس`), dijelaskan di `mf` dan `ex`.
  - `15-002` ¶4: memuat khatimah dan kolofon penyalin naskah (9 Shafar 1120 H), diberi catatan filologis di `ex`.
- **Perbedaan matan & batas rujukan (`mkor`)**: seluruh penandaan `<span class="m">` telah diperiksa manual kata demi kata pada 46 bahasan; perbedaan riwayat matan versi al-Mahalli vs matan rujukan Shamela 6297 (serta batas judul/kata lintas bahasan yang meleset di matan rujukan) didokumentasikan rinci di `mkor` masing-masing bahasan.
- **Takhrij (`fn` = 34 entri) dan Catatan Takhrij (`tk`, 4 bahasan)**:
  - `04-002`: hadits *mursal* al-Hasan tentang *syuf'ah* tetangga (`df`) + `tk` lengkap.
  - `08-003`: tambahan Ibnu Majah *illa ma ghalaba 'ala rihihi...* jalur Risydin bin Sa'd (`df`) + `tk` lengkap (hukumnya tetap qath'i lewat ijma').
  - `09-002`: hadits *ashhabi kan-nujum* (`df`) + `tk` lengkap (selaras jawaban al-Mahalli *wa ujiba bi dha'fihi*).
  - `15-002`: hadits pahala mujtahid (`sh`, *muttafaq 'alaih*) + `tk` mengenai *riwayah bi al-ma'na* di matan dan susunan hafalan al-Mahalli.

## Log

- 2026-12-05: Alat dibuat (parse, ambil, cek_mutu, build, template, style, PANDUAN, AGENTS, PROMPT-GEMINI). 16 bab, 46 bahasan, 21.470 huruf Arab.
- 2026-12-05: Sampel selesai (`00-001`, `00-003`, dan `syarah/00/kitab.json` tahap awal: `intro` + `bg`), lulus `cek_mutu.py` (0 issues) dan `build.py` (0 galat), di-push (`e03e2ba`).
- 2026-12-05: Sampel disetujui Udox; `template.html` diubah agar Mufradat dan Istilah default terlipat. Seluruh sisa kitab (44 bahasan + 16 `kitab.json` lengkap untuk Bab 0–15) dirampungkan, lulus `cek_mutu.py N --lengkap` (Bab 0–15) dan `cek_mutu.py 00-001..15-002` dengan **`TOTAL ISSUES: 0`**, dibuild ulang (`dist/Syarh-al-Waraqat.html`, 1,87 MB, 46/46 bahasan, 34 takhrij).
- 2026-12-05: Audit SVG (Claude): 62 SVG dicek di lebar ponsel; 22 dibetulkan (teks keluar bingkai, garis menabrak teks, teks terpotong bentuk). Dirombak: 00-001 (pohon), 08-003 (Venn), 13-001 (tangga), 13/kitab (piramida). Alat baru `cek_svg.py`.
- 2026-12-05: Peningkatan ilustrasi (Claude): 17 SVG berpola elips+cabang diganti metafora (jalan berliku, corong, jejak kaki & mata, jam pasir, tiang penunjuk jalan, meja bundar, mata air, pintu & jangkar, lentera, prisma, saringan, jembatan/kalender/timbangan/rambu, stempel, guru-kitab-murid, jembatan batu vs tali, fajar bi'tsah, cermin).
