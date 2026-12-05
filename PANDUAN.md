# PANDUAN Syarh al-Waraqat

> **Status: BELUM DIKUNCI.** Format isian, urutan tampilan, dan `AMBANG` di `cek_mutu.py` dikunci setelah sampel (`00-001`, `00-003`, `00/kitab.json`) disetujui Udox. Sebelum itu, perubahan masih boleh atas permintaan Udox.

## 1. Tujuan

Buku digital *Syarh al-Waraqat fi Ushul al-Fiqh* karya Jalaluddin al-Mahalli (w. 864 H) atas matan *al-Waraqat* karya Imam al-Haramain al-Juwaini (w. 478 H), untuk pembaca Maktabah/Kitabuna. Isinya:

1. **Teks syarah utuh** al-Mahalli (yang di dalamnya sudah terjalin matan al-Waraqat), **berharakat penuh**, tanpa satu kata pun dikurangi (§3).
2. **Matan saja** (diambil otomatis dari `mt`) dengan terjemahnya, supaya matan bisa dibaca/dihafal tersendiri.
3. **Terjemah utuh** per paragraf, berpasangan dengan teks Arab.
4. **Mufradat dan istilah**, **penjelasan** per *qayd* (batasan definisi), **kaidah**, **dalil**, **contoh dan terapan yang banyak**, **miskonsepsi**, dan **catatan khilaf** bila ada.
5. Per bab: **pengantar dan tujuan**, **bagan bab**, lalu halaman penutup **Ringkasan, Rekap Miskonsepsi, dan Latihan**.

Prinsip: **isi kitab tidak boleh dikurangi; menambah catatan boleh.** Bermazhab Syafi'i (mu'tamad) sebagaimana al-Mahalli, dengan menyebut pendapat lain secara adil di catatan khilaf.

## 2. Isi folder `C:\DATA\waraqat`

| File | Fungsi | Diubah? |
|---|---|---|
| `PANDUAN.md`, `AGENTS.md` | aturan | hanya bila Udox minta |
| `PROGRES.md` | status, istilah baku, catatan antar-sesi | **ya, tiap akhir sesi** |
| `PROMPT-GEMINI.md` | perintah siap tempel untuk Gemini | bila alur berubah |
| `data.json` | kerangka: 16 bab, 46 bahasan, teks syarah per paragraf, matan rujukan per bahasan | **jangan** (hasil `sumber/parse.py`) |
| `syarah/NN/kitab.json` | isian tingkat bab | **ya** |
| `syarah/NN/NN-UUU.json` | isian satu bahasan | **ya, ini kerjanya** |
| `ambil.py` | menampilkan bahan satu bahasan | tidak |
| `cek_mutu.py` | gerbang mutu (harus `TOTAL ISSUES: 0`) | ambang hanya bila Udox minta |
| `build.py` | validasi + gabung → `dist/Syarh-al-Waraqat.html` | tidak |
| `template.html`, `style.css` | pembaca (tema biru dongker + kuningan) | bila perlu fitur baru |
| `jilid.json` | satu jilid | tidak |
| `sumber/` | `mahalli-openiti.txt` (Shamela 21547 via OpenITI), `waraqat-openiti.txt` (matan, Shamela 6297), `parse.py` | tidak |

## 3. Teks kitab: utuh, matan ditandai, harakat penuh

### 3.1 Utuh

- `mt` adalah teks syarah bahasan itu **seluruhnya**, sama dengan `ambil.py NN-UUU` (tanpa tanda kurung bantu). `cek_mutu` membandingkan kerangka huruf `mt` (tanpa harakat dan tanda baca) dengan sumber **kata demi kata**. Kata hilang, bertambah, atau tertukar = `TIDAK UTUH`.
- Sumber sudah dibersihkan dari nomor catatan kaki, penanda naskah, dan kurung siku muhaqqiq (isi kurung sikunya tetap dimuat karena itu lafaz al-Mahalli menurut naskah lain).
- Salah ketik sumber yang jelas dibetulkan lewat `"kor": {"salah": "benar"}` dan dicatat di `catatan` serta PROGRES. Bila ada kata yang jelas hilang karena pembersihan, boleh dipulihkan lewat `kor` (petakan kata sebelumnya ke "kata kata-yang-hilang") dengan penjelasan. Jangan membetulkan apa pun yang masih mungkin benar.
- **Hak cipta**: yang dimuat hanya teks al-Mahalli. Kajian, catatan kaki, dan judul-judul muhaqqiq (Husamuddin 'Afanah) tidak disalin. Judul tahqiq yang tampil di `ambil.py` hanya petunjuk; `title` bahasan ditulis sendiri dalam bahasa Indonesia.

### 3.2 Menandai matan (WAJIB diperiksa manual)

Syarah al-Mahalli adalah *syarh mamzuj*: lafaz matan dijalin dengan syarah. Sumber digital tidak membedakan keduanya, jadi `parse.py` membuat **tebakan mesin** (LCS terhadap matan rujukan) yang ditulis sebagai `( … )` di `ambil.py` dan `<span class="m">` di HTML bawaan. Tebakan ini **sering meleset**: kata pembuka matan seperti فَالْوَاجِبُ, وَالْفِقْهُ, فَالْأَصْلُ kadang tidak tertandai, dan kata syarah yang kebetulan sama kadang ikut tertandai.

Cara kerja:
1. Baca **MATAN RUJUKAN** di `ambil.py`. Itulah lafaz al-Waraqat untuk bahasan ini.
2. Telusuri `mt` dan tandai dengan `<span class="m">…</span>` **setiap** kata yang merupakan lafaz matan, dan **hanya** itu. Kata sisipan al-Mahalli di tengah matan (أَيْ, الْمُرَادَةُ, مِنْ حَيْثُ …) berada di luar span.
3. Kurung `( )` dari `ambil.py` tidak ditulis di `mt`; penandanya cukup span.
4. Riwayat matan versi al-Mahalli kadang berbeda dengan matan rujukan (mis. "يُبْنَى" vs "بُنِيَ", "الْبَاطِلُ" vs "الْفَاسِدُ"). Ikuti teks al-Mahalli dan jelaskan perbedaannya di `"mkor"`. Batas matan rujukan antar-bahasan juga bisa meleset satu-dua kata; jelaskan di `mkor` bila itu membuat kemiripan turun.
5. `cek_mutu` mengukur kemiripan lafaz span dengan matan rujukan (`MATAN_MIN` 0,90; dengan `mkor` 0,70). Angka lulus **bukan** bukti penandaan benar: tetap periksa kata demi kata.

### 3.3 Penanda lain di `mt`

- Kutipan ayat, hadits, dan atsar: `<span class="h">{ … }</span>` (kurung kurawal tetap ditulis, seperti HTML bawaan).
- Shalawat ditulis seperti di kitab (`صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ`, `- صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ -` boleh tanpa tanda pisah); jangan diganti ﷺ di `mt`. Di terjemah pakai ﷺ.
- Hadits/atsar yang dikutip al-Mahalli diberi `<sup class="fn">n</sup>` dan butir `fn` (§5).
- **Harakat penuh** di seluruh `mt` (matan dan syarah), termasuk ayat (ikuti rasm imla'i berharakat yang lazim). Rasio harakat ≥ 0,62.
- `<p>` mengikuti paragraf `ambil.py`; paragraf > ±700 huruf boleh dipecah (jumlah `<p>` `tr` ikut menyesuaikan).

## 4. Format `syarah/NN/NN-UUU.json`

```json
{
  "id": "00-003",
  "title": "Hukum yang Tujuh: Wajib dan Sunnah",
  "jn": "taqsim",
  "mt": "<p><span class=\"m\">وَالْأَحْكَامُ</span> الْمُرَادَةُ فِيْمَا ذُكِرَ <span class=\"m\">سَبْعَةٌ: الْوَاجِبُ …</span></p>",
  "mtr": "<p>Hukum itu ada tujuh: wajib, sunnah, …</p>",
  "tr": "<p><b class=\"m\">Hukum</b> yang dimaksud dalam definisi tadi <b class=\"m\">ada tujuh: wajib, …</b></p>",
  "mf": "<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr><tr><td><span class=\"lf\">الْمَحْظُوْرُ</span><span class=\"sr\">حَظَرَ – يَحْظُرُ</span></td><td>yang dilarang</td><td>…</td></tr></table>",
  "mfn": 8,
  "ex": "<h4>1. …</h4><p>…</p>",
  "kd": "<div class=\"kaidah\"><p class=\"kd-ar\" lang=\"ar\">…</p><p class=\"kd-id\">…</p><p class=\"kd-sy\">Lafaz matan / kaidah masyhur dalam …</p></div>",
  "dl": "<div class=\"dalil-i\"><p class=\"dl-ar\" lang=\"ar\">…</p><p class=\"dl-tr\">…</p><p class=\"dl-ref\">QS. … / HR. …</p><p class=\"dl-wj\"><b>Sisi pendalilan:</b> …</p></div>",
  "ct": "<div class=\"kasus\"><b><span class=\"kn\">1</span>Judul contoh</b><p>Kasus …</p><p class=\"tp\"><b>Terapan:</b> …</p></div>",
  "nt": "<section class=\"nb nb-k\"><h5>Miskonsepsi</h5><div class=\"kr\"><div class=\"k-x\"><span class=\"tag\">Anggapan keliru</span><p>…</p></div><div class=\"k-b\"><span class=\"tag\">Yang benar</span><p>…</p><p><i>Alasannya:</i> …</p></div></div></section>",
  "kr": "<p>…opsional: khilaf ulama…</p>",
  "fn": [{"n": 1, "h": "<p>Diriwayatkan …</p>", "dk": "sh"}],
  "tk": "",
  "kor": {}, "mkor": "", "catatan": "bebas, tidak ditampilkan"
}
```

| Isian | Tampil sebagai | Isi |
|---|---|---|
| `title` | judul bahasan | 2–9 kata, bahasa Indonesia, buatan sendiri |
| `jn` | label jenis | `tarif` (definisi), `taqsim` (pembagian), `masalah` (masalah/kaidah/khilaf). Tebakan ada di `ambil.py`; boleh diganti |
| `mtr` | Matan al-Waraqat (terjemah) | terjemah **lafaz matan saja**, utuh dan mengalir. Teks Arab matannya diambil otomatis oleh `build.py` dari isi span di `mt` |
| `mt` | Syarah dan Terjemah | §3 |
| `tr` | Terjemah | utuh, natural, **jumlah `<p>` sama persis** dengan `mt`; terjemah lafaz matan ditandai `<b class="m">…</b>`; penanda `<sup class="fn">n</sup>` di tempat yang sama |
| `mf`, `mfn` | Mufradat dan Istilah | 3 kolom Lafaz/Arti/Keterangan; lafaz berharakat di `<span class="lf">`, bentuk kata/akar di `<span class="sr">` bila ada. Utamakan **istilah ushul** (definisi istilahnya di kolom Keterangan) dan kata yang menentukan makna |
| `ex` | Penjelasan | `<h4>1. …</h4>` bernomor. Definisi **dipecah per qayd**: kata apa, memasukkan apa, mengeluarkan apa. Hubungan matan dan syarah, maksud tiap sisipan al-Mahalli, contoh-contoh al-Mahalli sendiri diurai. Wajib ≥ 1 SVG ilustratif (§9) dan tabel `.tbl` sesuai ambang |
| `kd` | Kaidah | ≥ 1 kotak `.kaidah`; `kd-ar` diambil dari lafaz matan/syarah atau kaidah ushul/fiqh yang masyhur (sebut sumbernya di `kd-sy`). **Jangan mengarang kalimat Arab lalu menyebutnya kaidah masyhur.** Kalimat Arab ringkasan buatan sendiri tidak dipakai; tulis saja ringkasannya dalam bahasa Indonesia di `kd-id` dengan `kd-ar` dari lafaz kitab |
| `dl` | Dalil | ayat/hadits/ijma' yang mendasari kaidah atau dipakai al-Mahalli: Arab berharakat, terjemah, rujukan (QS. surah: ayat / HR. perawi), dan `dl-wj` sisi pendalilan. Ayat harus persis mushaf; hadits hanya yang diketahui sumbernya. Ragu → jangan dipakai |
| `ct` | Contoh dan Terapan | **banyak** (ambang §6). Campuran: contoh klasik dari kitab fiqih Syafi'i, contoh sehari-hari (ibadah, muamalah, keluarga, sekolah/pesantren), dan masalah kontemporer yang aman. Tiap contoh: kasus → `<p class="tp"><b>Terapan:</b> …</p>` yang menunjukkan kaidah bahasan bekerja. Masalah kontemporer yang diperselisihkan ulama disebut sebagai khilaf, tanpa memaksakan satu fatwa |
| `nt` | Miskonsepsi dan Pelurusannya | `<section class="nb nb-k">` dengan ≥ 2 `.kr` (anggapan keliru → yang benar + alasannya dari teks bahasan) |
| `kr` | Catatan Khilaf | opsional: pendapat mazhab/ulama lain (Hanafiyah, Malikiyah, Hanabilah, Mu'tazilah bila relevan), adil dan ringkas |
| `fn`, `tk` | popup takhrij, Catatan Takhrij | §5 |
| `kor`, `mkor`, `catatan` | tidak tampil | §3 |

### Urutan tampilan satu bahasan

1. **Matan al-Waraqat**: Arab matan saja + `mtr`.
2. **Syarah dan Terjemah**: `mt` berselang-seling dengan `tr` per paragraf.
3. Mufradat dan Istilah → Penjelasan → Kaidah → Dalil → Contoh dan Terapan → Miskonsepsi → Catatan Khilaf → Catatan Takhrij.

### Format `syarah/NN/kitab.json` (satu per bab)

```json
{
  "kn": 0,
  "id": "Muqaddimah: Ushul Fiqih, Hukum, dan Ilmu",
  "intro": "<p>…kedudukan bab ini dalam kitab…</p><h4>Yang akan dipelajari</h4><ul class=\"tujuan\"><li>…</li></ul><div class=\"peta\"><div><b>…</b><small>…</small></div>…</div>",
  "bg": "<figure class=\"viz\"><svg …>…</svg><figcaption>…</figcaption></figure>",
  "ks": "<ol class=\"ksl\"><li>…</li></ol>",
  "ms": "<section class=\"nb nb-k\"><h5>Rekap miskonsepsi bab ini</h5><div class=\"kr\">…</div>…</section>",
  "lt": "<details class=\"lt\"><summary>Soal kasus …?</summary><div><p>Jawaban dan alasannya …</p></div></details>",
  "catatan": ""
}
```

- `intro` (Pengantar dan Tujuan) ≥ 800 huruf, memuat `<ul class="tujuan">` dan diakhiri `<div class="peta">` (peta bahasan bab: satu `<div>` per bahasan).
- `bg` (Bagan Bab): satu SVG ilustratif atau tabel yang memetakan seluruh isi bab.
- `ks`, `ms`, `lt` tampil di halaman penutup bab "Ringkasan & Latihan", wajib saat bab lengkap: `ks` `<ol class="ksl">`; `ms` ≥ 3 `.kr`; `lt` ≥ 4 soal (`<details class="lt"><summary>soal</summary><div>jawaban</div></details>`), utamakan soal kasus yang menuntut penerapan kaidah, lengkap dengan alasan di jawabannya.

## 5. Takhrij

- Hadits/atsar yang dikutip al-Mahalli (di dalam `<span class="h">`) diberi `<sup class="fn">n</sup>` dan butir `fn` {n, h, dk}. Ayat tidak diberi `fn`.
- Rujukan: kitab induk (Shahihain, Sunan, Muwaththa', Musnad asy-Syafi'i, Musnad Ahmad, al-Mustadrak) dan penilaian huffazh yang dikenal (at-Tirmidzi, al-Hakim/adz-Dzahabi, Ibnu Hajar *at-Talkhish al-Habir* dan *Muwafaqat al-Khubr al-Khabar*, az-Zarkasyi *al-Mu'tabar*, as-Suyuthi, al-Albani sebagai pembanding modern).
- **Jangan mengarang nomor hadits atau penilaian.** Tidak yakin nomornya → sebut kitab dan bab. Tidak yakin derajatnya → `tq`.
- Kode `dk`: `sh` shahih · `hs` hasan · `df` dha'if · `mw` maudhu' · `la` tidak ditemukan asalnya · `mq` mauquf · `rj` merujuk takhrij sebelumnya · `tq` sumber saja. Ada `df`/`mw`/`la` → `tk` wajib (contoh: hadits *ashhabi kan-nujum* di bab Ijma').

## 6. Kedalaman (`AMBANG` di `cek_mutu.py`, BELUM DIKUNCI)

L = jumlah huruf Arab gundul bahasan (`ambil.py`). Bahasan al-Waraqat pendek (±230–820 huruf) tetapi padat, jadi penjelasan dihitung dengan batas bawah yang tinggi:

| | tarif | taqsim | masalah |
|---|---|---|---|
| `ex` prosa minimal | max(3500, 6×L) | max(3500, 5,5×L) | max(3500, 6×L) |
| `<h4>` bernomor | 3 + L/300 | 3 + L/300 | 3 + L/300 |
| SVG ilustratif | wajib | wajib | wajib |
| tabel `.tbl` | bila L ≥ 600 | wajib | bila L ≥ 600 |
| kaidah | 1 + L/500 | 1 + L/500 | 1 + L/500 |
| dalil | ≥ 1 | ≥ 1 | ≥ 2 |
| contoh (`.kasus`) | 4 + L/250 | 5 + L/250 | 5 + L/250 |
| miskonsepsi `.kr` | ≥ 2 | ≥ 2 | ≥ 2 |

Juga: terjemah ≥ 1,15×L huruf, `mtr` ≥ 1,1× huruf matan, mufradat ≥ max(6, L/60) baris (keterangan rata-rata ≥ 70 huruf), tiap contoh ≥ 280 huruf dengan `.tp` dan nomor `.kn`.

## 7. Rujukan penjelasan

- Syarah dan hasyiyah Waraqat: *Hasyiyah ad-Dimyathi 'ala Syarh al-Waraqat*, *Qurrat al-'Ain* (al-Hatthab), *al-Anjum az-Zahirat* (al-Mardini), *Syarh al-Waraqat* (Ibnu al-Firkah), *Ghayat al-Ma'mul* (Syihabuddin ar-Ramli), *Lathaif al-Isyarat* (Abdul Hamid Quds, syarah Nazhm al-'Imrithi).
- Ushul Syafi'iyyah: *al-Burhan* (al-Juwaini sendiri), *al-Luma'* (asy-Syirazi), *al-Mustashfa* (al-Ghazali), *Jam' al-Jawami'* + *al-Badr ath-Thali'* (al-Mahalli) + *Hasyiyah al-Banani*/*al-'Aththar*, *Nihayat as-Sul* (al-Isnawi), *al-Bahr al-Muhith* (az-Zarkasyi), *Lubb al-Ushul* + *Ghayat al-Wushul* (Zakariya al-Anshari).
- Contoh fiqih: *Fath al-Qarib*, *Minhaj ath-Thalibin*, *Tuhfat al-Muhtaj*, *Nihayat al-Muhtaj*, *Fath al-Mu'in*, *al-Asybah wa an-Nazha'ir* (as-Suyuthi).
- Semua rujukan di luar `sumber/` → **parafrase Indonesia dengan atribusi**, tanpa kutipan Arab karangan sendiri dan tanpa nomor halaman. Jangan mengarang nukilan.

## 8. Gaya bahasa

- Bahasa Indonesia baku yang hangat dan jelas untuk santri/siswa MA dan pembaca umum; istilah ushul dijelaskan saat pertama muncul di bahasan itu.
- Transliterasi miring `<em>`; Arab di tengah prosa `<span lang="ar">…</span>`; ﷺ untuk Nabi; *radhiyallahu 'anhu* ditulis lengkap; eja **taubat**.
- Teks pembaca tidak memakai kata "unit", "halaman", atau kode internal; pakai "bahasan", "pembahasan", "uraian".
- Nada: hormat kepada Imam al-Haramain dan al-Mahalli, adil kepada mazhab lain.

## 9. Katalog komponen dan aturan SVG

Komponen siap pakai di `style.css`:

- `.viz` (bingkai figur) + `<svg>` + `<figcaption>`; `.flow` (`.st`, `.st.a/.g/.r/.y`, `.ar`, `.fork`) untuk alur; `.ladder` (`<ol class="ladder"><li><b>…</b><small>…</small></li>`) untuk tingkatan.
- `.tbl` (`<div class="tbl"><table>…</table></div>`), `.tbl cmp` untuk perbandingan.
- `.faidah` (`<div class="faidah"><b>Faidah</b><p>…</p></div>`), `.cards` (`<div class="cards"><div><b>…</b><p>…</p></div>…</div>`), `.pill`.
- `.irab` (catatan nahwu: `<div class="irab"><span class="ib k1"><span class="w">لفظ</span><span class="r">i'rab</span></span>…</div>`) untuk lafaz yang i'rabnya menentukan makna.
- Khusus Waraqat: `.kaidah`, `.dalil-i`, `.kasus` (+ `.kn`, `.tp`), `.lt`, `ul.tujuan`, `.peta`, `.ksl`, `.nb nb-k` + `.kr` (`.k-x`, `.k-b`, `.tag`).
- Kelas SVG: `sv-box`, `sv-acc`, `sv-q`, `sv-bad`, `sv-gold`, `sv-ln`; teks `sv-t`, `sv-s`, `sv-n`, `sv-ar` (+ warna `sv-acc-t`, `sv-bad-t`, `sv-q-t`, `sv-gold-t`). **Hanya kelas `sv-*`, tanpa `#hex`.**

### SVG: kreatif, bukan kotak-kotak

- Tiap bahasan wajib ≥ 1 `<svg>` ilustratif. `cek_mutu` menolak SVG yang `rect`-nya lebih banyak dari bentuk organik (`circle`, `ellipse`, `path`) atau bentuk organiknya < 3 (`SVG KOTAK`).
- SVG harus **bercerita lewat bentuk**. Metafora yang cocok untuk ushul fiqih: pohon berakar (ashl dan far'), lampu lalu lintas atau timbangan pahala-dosa (hukum taklifi), skala keyakinan 0–100% (ilmu, zhann, syakk, wahm), payung yang menaungi (lafaz 'amm), gunting atau saringan (takhshish), kunci dan gembok (mujmal dan bayan), kacamata/lensa (zhahir dan ta'wil), estafet atau rantai (sanad, mutawatir), jembatan dari ashl ke far' lewat 'illah (qiyas), persimpangan jalan (ta'arud), tangga (tartib al-adillah), kompas atau lentera (ijtihad), timeline (naskh).
- Variasikan antar-bahasan; jangan memakai metafora yang sama berturut-turut. Teks tidak keluar bingkai; cek tampilan mode gelap.

## 10. Alur satu sesi

1. Baca `PANDUAN.md`, `AGENTS.md`, `PROGRES.md`.
2. `python3 ambil.py N` → peta bab; `python3 ambil.py NN-UUU --html` → matan rujukan, teks sumber, HTML bawaan.
3. Tulis `syarah/NN/NN-UUU.json` (tandai matan manual, §3.2); sekali per bab `syarah/NN/kitab.json`.
4. `python3 cek_mutu.py NN-UUU` → `TOTAL ISSUES: 0`. Saat bab selesai: `python3 cek_mutu.py N --lengkap` → 0.
5. `python3 build.py` → `dist/Syarh-al-Waraqat.html`.
6. Perbarui `PROGRES.md`, lapor singkat ke Udox.
