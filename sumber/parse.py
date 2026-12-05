#!/usr/bin/env python3
"""Bangun ../data.json dari teks OpenITI:
  sumber/mahalli-openiti.txt  = Syarh al-Waraqat al-Mahalli (Shamela 21547, tahqiq Husamuddin 'Afanah; catatan kaki
                                 dan paratext sudah dibuang OpenITI). Yang dipakai HANYA teks syarah (karya al-Mahalli).
  sumber/waraqat-openiti.txt  = matan al-Waraqat (Shamela 6297), dipakai sebagai matan rujukan.

Langkah: (1) bersihkan teks syarah (nomor catatan kaki, penanda naskah ms.., kurung siku tambahan muhaqqiq dibuang
tetapi isinya dipertahankan, kutipan hadits/atsar ( ) -> { }); (2) cocokkan kata matan ke dalam syarah (LCS +
pencocokan longgar) untuk TEBAKAN awal batas matan, ditulis dalam ( ); (3) potong menjadi bagian/bahasan menurut
KITAB (nomor judul tahqiq, lihat --judul).
Jalankan ulang hanya bila sumber/pembagian berubah:  python3 sumber/parse.py   (lihat daftar judul: --judul)
PERINGATAN: menjalankan ulang setelah ada bahasan yang disyarah bisa menggeser teks; jangan tanpa izin Udox.
"""
import json, os, re, sys, html, array
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S_SRC = os.path.join(ROOT, 'sumber', 'mahalli-openiti.txt')
M_SRC = os.path.join(ROOT, 'sumber', 'waraqat-openiti.txt')

# kn, judul Arab, judul Indonesia, bahasan = daftar nomor judul tahqiq (lihat --judul)
KITAB = [
    (0, 'الْمُقَدِّمَةُ', 'Muqaddimah: Ushul Fiqih, Hukum, dan Ilmu', [
        [0, 1, 2, 3], [4], [5, 6, 7], [8, 9, 10], [11, 12], [13, 14, 15], [16, 17, 18, 19, 20, 21, 22], [23]]),
    (1, 'أَبْوَابُ أُصُوْلِ الْفِقْهِ وَأَقْسَامُ الْكَلَامِ', 'Bab-bab Ushul Fiqih dan Pembagian Kalam', [
        [24, 25], [26, 27, 28, 29], [30, 31]]),
    (2, 'الْأَمْرُ', 'Amr (Perintah)', [[32], [33, 34], [35, 36, 37], [38, 39, 40]]),
    (3, 'النَّهْيُ', 'Nahy (Larangan)', [[41, 42, 43]]),
    (4, 'الْعَامُّ وَالْخَاصُّ', "'Amm dan Khash", [[44, 45], [46], [47, 48, 49, 50, 51, 52], [53, 54, 55], [56, 57, 58, 59, 60]]),
    (5, 'الْمُجْمَلُ وَالْمُبَيَّنُ وَالنَّصُّ وَالظَّاهِرُ وَالْمُؤَوَّلُ', 'Mujmal, Mubayyan, Nash, Zhahir, dan Mu\'awwal', [[61, 62], [63]]),
    (6, 'الْأَفْعَالُ', 'Perbuatan dan Iqrar Nabi ﷺ', [[64, 65, 66], [67]]),
    (7, 'النَّسْخُ', 'Naskh', [[68, 69, 70], [71], [72]]),
    (8, 'التَّعَارُضُ', "Ta'arud al-Adillah", [[73, 74, 75], [76], [77]]),
    (9, 'الْإِجْمَاعُ', "Ijma'", [[78], [79, 80, 81]]),
    (10, 'الْأَخْبَارُ', 'Akhbar (Riwayat Hadits)', [[82, 83, 84], [85, 86, 87], [88, 89]]),
    (11, 'الْقِيَاسُ', 'Qiyas', [[90, 91, 92, 93, 94], [95, 96], [97]]),
    (12, 'الْحَظْرُ وَالْإِبَاحَةُ وَالِاسْتِصْحَابُ', 'Hazhr, Ibahah, dan Istishhab', [[98], [99]]),
    (13, 'تَرْتِيْبُ الْأَدِلَّةِ', 'Tartib al-Adillah', [[100]]),
    (14, 'الْمُفْتِيْ وَالْمُسْتَفْتِيْ وَالتَّقْلِيْدُ', 'Mufti, Mustafti, dan Taqlid', [[101], [102, 103]]),
    (15, 'الِاجْتِهَادُ', 'Ijtihad', [[104, 105], [106]]),
]
# paragraf yang sebenarnya lanjutan judul tahqiq yang terpotong baris (dibuang)
LANJUT_JUDUL = {'من الجنس وغيره'}

DIAC = re.compile(r'[ً-ٰٟـ]')
def nw(w):
    w = DIAC.sub('', w); w = re.sub('[أإآٱ]', 'ا', w)
    w = w.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    return re.sub(r'[^ء-ي]', '', w)

def baca_syarah():
    src = open(S_SRC, encoding='utf-8').read().split('\n')
    body = src[src.index('#META#Header#End#') + 1:]
    out, page, cur = [], 65, None
    for l in body:
        if not l.strip(): continue
        if l.startswith('### |'):
            if cur: out.append(['p', cur[0], cur[1]]); cur = None
            out.append(['h', re.sub(r'\bms\d+\s*', '', l[5:].strip().strip('[]').strip()), page]); continue
        if l.startswith('# '):
            if cur: out.append(['p', cur[0], cur[1]])
            cur = [l[2:], page]
        else:
            cur[0] += ' ' + (l[2:] if l.startswith('~~') else l)
        m = re.findall(r'PageV01P(\d+)', l)
        if m: page = int(m[-1]) + 1     # penanda menutup halaman
    if cur: out.append(['p', cur[0], cur[1]])
    res = []
    for k, t, p in out:
        if k == 'h': res.append({'h': t, 'pg': p}); continue
        t = re.sub(r'PageV\d+P\d+', ' ', t)
        t = re.sub(r'\bms\d+\b', ' ', t)
        t = re.sub(r'\(\s*\d+\s*\)', ' ', t)
        t = t.replace('**', ' ').replace('*', ' ').replace('...', ' ').replace('[', '').replace(']', '')
        t = re.sub(r'\s+', ' ', t).strip()
        t = re.sub(r'\s+([،.:؛])', r'\1', t)
        t = t.replace('(', '{').replace(')', '}')
        if t and t not in LANJUT_JUDUL: res.append({'p': t, 'pg': p})
    return res

def baca_matan():
    t = open(M_SRC, encoding='utf-8').read()
    b = t[t.index('#META#Header#End#') + 17:]
    b = re.sub(r'PageV\d+P\d+', ' ', b); b = re.sub(r'^### \|.*$', ' ', b, flags=re.M)
    b = re.sub(r'^(# |~~)', '', b, flags=re.M); b = re.sub(r'\bms\d+\b|\d+', ' ', b)
    ws = [w for w in b.split() if nw(w)]
    return ws

def tandai(D, MW):
    M = [nw(w) for w in MW]
    toks, P = [], []
    for i, r in enumerate(D):
        if 'p' not in r: continue
        ws = r['p'].split(' '); P.append((i, ws)); q = 0
        for j, w in enumerate(ws):
            if '{' in w: q += w.count('{')
            n = nw(w)
            if n: toks.append((i, j, n, q > 0))
            q -= w.count('}')
    S = [t[2] for t in toks]
    def lev1(a,b):
        if abs(len(a)-len(b))>1: return False
        if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))<=1
        if len(a)>len(b): a,b=b,a
        for i in range(len(b)):
            if b[:i]+b[i+1:]==a: return True
        return False
    def eq(a,b):
        if a==b: return True
        for p in ('و','ف'):
            if a==p+b or b==p+a: return len(min(a,b,key=len))>=2
        return len(a)>=4 and len(b)>=4 and lev1(a,b)
    # reverse both so that backtracking yields EARLIEST matches
    S=S[::-1]; M=M[::-1]; toks=toks[::-1]
    n, m = len(S), len(M)
    # LCS DP with banding by proportional position (band +-1200 syarah words)
    import array
    prev = array.array('i', [0]*(m+1))
    back = []
    for a in range(1, n+1):
        cur = array.array('i', [0]*(m+1))
        sa = S[a-1]
        row = bytearray(m+1)
        for b in range(1, m+1):
            if not toks[a-1][3] and eq(sa, M[b-1]):
                cur[b] = prev[b-1] + 1; row[b] = 1
            elif prev[b] >= cur[b-1]:
                cur[b] = prev[b]; row[b] = 2
            else:
                cur[b] = cur[b-1]; row[b] = 3
        back.append(row); prev = cur
    a, b = n, m; match = {}
    while a > 0 and b > 0:
        d = back[a-1][b]
        if d == 1: match[a-1] = b-1; a -= 1; b -= 1
        elif d == 2: a -= 1
        else: b -= 1
    # undo reversal
    n_,m_=n,m
    match={n_-1-a_:m_-1-b_ for a_,b_ in match.items()}
    S=S[::-1]; M=M[::-1]; toks=toks[::-1]
    # runs: consecutive syarah idx with consecutive matan idx
    keep = set()
    idx = sorted(match)
    runs, curr = [], []
    for x in idx:
        if curr and x == curr[-1] + 1 and match[x] == match[curr[-1]] + 1: curr.append(x)
        else:
            if curr: runs.append(curr)
            curr = [x]
    if curr: runs.append(curr)
    for r in runs:
        if len(r) >= 2: keep.update(r)
    # singles: keep if neighbour runs within 3 syarah words on both/either side and matan gap small
    kept_runs = [r for r in runs if len(r) >= 2]
    for r in runs:
        if len(r) == 1:
            x = r[0]
            near = [y for y in keep if abs(y - x) <= 5 and abs(match[y] - match[x]) <= 2]
            if near and len(S[x]) >= 2: keep.add(x)
    # grow: pull in neighbouring matan words that sit just before/after a kept word
    changed = True
    while changed:
        changed = False
        used = {match[x] for x in keep}
        for x in sorted(keep):
            k = match[x]
            for dk, rng in ((-1, range(x-1, max(-1, x-7), -1)), (1, range(x+1, min(len(S), x+7)))):
                kk = k + dk
                if kk < 0 or kk >= len(M) or kk in used: continue
                for y in rng:
                    if toks[y][0] != toks[x][0] or toks[y][3]: break
                    if y in keep: break
                    if eq(S[y], M[kk]):
                        keep.add(y); match[y] = kk; used.add(kk); changed = True; break
    mark = {}
    for x in keep:
        i, j = toks[x][0], toks[x][1]
        mark.setdefault(i, set()).add(j)
    cov = len({match[x] for x in keep}) / m

    missing = [w for k, w in enumerate(M) if k not in {match[x] for x in keep}]


    return toks, match, keep, P

def main():
    D = baca_syarah()
    if '--judul' in sys.argv:
        hi = -1
        for r in D:
            if 'h' in r: hi += 1; print('%3d  hlm.%-4d %s' % (hi, r['pg'], r['h']))
        return
    MW = baca_matan()
    toks, match, keep, P = tandai(D, MW)
    mark = {}
    for x in keep: mark.setdefault(toks[x][0], set()).add(toks[x][1])
    for i, ws in P:
        s = mark.get(i, set()); out = []; inm = False
        for j, w in enumerate(ws):
            if j in s and not inm: out.append('(' + w); inm = True
            elif j in s: out.append(w)
            else:
                if inm: out[-1] += ')'; inm = False
                out.append(w)
        if inm: out[-1] += ')'
        D[i]['p'] = re.sub(r'([،.:؛,]+)\)', r')\1', ' '.join(out))
    # paragraf -> nomor judul
    hi, sec = -1, {}
    para_mi = {}
    for x in keep: para_mi.setdefault(toks[x][0], []).append(match[x])
    for i, r in enumerate(D):
        if 'h' in r: hi += 1; sec.setdefault(hi, {'h': r['h'], 'ps': [], 'pg': r['pg']}); continue
        sec.setdefault(hi, {'h': '', 'ps': [], 'pg': r['pg']})['ps'].append(i)
    used = set(); K = []; starts = []
    for kn, ar, idn, groups in KITAB:
        k = {'kn': kn, 'rb': 0, 'ar': ar, 'id': idn, 'heads': [], 'u': []}
        for ui, g in enumerate(groups, 1):
            used.update(g)
            idx = [i for h in g for i in sec[h]['ps']]
            ps = []
            for i in idx:   # gabungkan baris yang terpotong (paragraf sebelumnya tidak berakhir tanda titik)
                t = D[i]['p']
                if ps and not re.search(r'[.:؟!]\)?$', ps[-1]): ps[-1] += ' ' + t
                else: ps.append(t)
            pgs = sorted({D[i]['pg'] for i in idx} | {sec[h]['pg'] for h in g})
            plain = ' '.join(ps)
            letters = len(re.findall(r'[ء-ي]', plain))
            heads = [sec[h]['h'] for h in g]
            hj = ' '.join(heads)
            jn = 'tarif' if 'تعريف' in hj and not re.search(r'هل |حجي|مسائل|أنواع|أقسام', hj) else ('taqsim' if re.search(r'أقسام|أنواع|صيغ|أبواب|ألفاظ', hj) else 'masalah')
            mi = sorted(m for i in idx for m in para_mi.get(i, []))
            starts.append(mi[0] if mi else None)
            k['u'].append({'id': '%02d-%03d' % (kn, ui), 'hp': None,
                           'pg': str(pgs[0]) if pgs[0] == pgs[-1] else '%d–%d' % (pgs[0], pgs[-1]),
                           'mt': ''.join('<p>%s</p>' % to_html(p) for p in ps), 'src': ps, 'len': letters,
                           'jn': jn, 'jt': heads, 'tar': re.sub(r'[(){}]', '', plain)[:70].strip(), 'fn': []})
        K.append(k)
    # matan rujukan per bahasan: dari awal cocokan bahasan ini sampai awal bahasan berikutnya
    A = [u for k in K for u in k['u']]
    st = []
    last = 0
    for s in starts:
        s = last if s is None or s < last else s
        st.append(s); last = s
    st[0] = 0
    for n, u in enumerate(A):
        e = st[n + 1] if n + 1 < len(st) else len(MW)
        u['mr'] = ' '.join(MW[st[n]:e])
    lost = [h for h in sec if h not in used]
    if lost: print('PERINGATAN: judul tahqiq tidak masuk bahasan mana pun:', lost)
    J = {'meta': {'sumber': 'Syarh al-Waraqat, al-Mahalli; teks Shamela 21547 lewat korpus OpenITI (0875AH), matan rujukan Shamela 6297 (OpenITI 0500AH)',
                  'judul': 'Syarh al-Waraqat fi Ushul al-Fiqh', 'pengarang': "Jalaluddin al-Mahalli (w. 864 H) atas al-Waraqat Imam al-Haramain al-Juwaini (w. 478 H)"},
         'RUBU': [], 'KITAB': K}
    json.dump(J, open(os.path.join(ROOT, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cov = len({match[x] for x in keep}) / len(MW)
    print('data.json: %d bagian, %d bahasan, %d huruf Arab; cakupan tebakan matan %.1f%%' % (
        len(K), len(A), sum(u['len'] for u in A), cov * 100))
    for k in K:
        print('  %2d %-46s %2d bahasan  %6d huruf' % (k['kn'], k['id'], len(k['u']), sum(u['len'] for u in k['u'])))

def to_html(t):
    """( … ) = lafaz matan al-Waraqat (tebakan awal), { … } = kutipan ayat/hadits/atsar."""
    e = html.escape(re.sub(r'\s+', ' ', t).strip(), quote=False)
    out, dm, dh = [], 0, 0
    for ch in e:
        if ch == '(':
            if dm == 0: out.append('<span class="m">')
            dm += 1; out.append(ch)
        elif ch == ')' and dm:
            out.append(ch); dm -= 1
            if dm == 0: out.append('</span>')
        elif ch == '{' and dh == 0 and dm == 0:
            out.append('<span class="h">{'); dh = 1
        elif ch == '}' and dh:
            out.append('}</span>'); dh = 0
        else:
            out.append(ch)
    return ''.join(out) + '</span>' * dm + ('</span>' if dh else '')

if __name__ == '__main__':
    main()
