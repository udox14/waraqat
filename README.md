# Syarh al-Waraqat — buku digital

Syarh al-Waraqat fi Ushul al-Fiqh karya Jalaluddin al-Mahalli (w. 864 H) atas al-Waraqat Imam al-Haramain al-Juwaini (w. 478 H): syarah utuh berharakat dengan matan ditandai, matan tersendiri, terjemah, mufradat dan istilah, penjelasan, kaidah, dalil, contoh dan terapan, miskonsepsi, catatan khilaf, serta ringkasan dan latihan per bab. Untuk pembaca Maktabah/Kitabuna.

Mulai dari `PANDUAN.md`, `AGENTS.md`, `PROGRES.md`. Perintah untuk Gemini: `PROMPT-GEMINI.md`.

```
python3 ambil.py --daftar         # 16 bab
python3 ambil.py 0                # peta bab 0
python3 ambil.py 00-003 --html    # matan rujukan + teks syarah + HTML bawaan
python3 cek_mutu.py 00-003        # harus TOTAL ISSUES: 0
python3 build.py                  # -> dist/Syarh-al-Waraqat.html
```

Sumber teks: korpus OpenITI (al-Maktabah asy-Syamilah no. 21547 untuk syarah, no. 6297 untuk matan). Yang dimuat hanya teks al-Mahalli; catatan dan kajian muhaqqiq tidak disalin.
