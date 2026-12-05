#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gerbang mutu Syarh al-Waraqat. Wajib lulus (TOTAL ISSUES: 0) sebelum build.py.

  python3 cek_mutu.py 04-002              -> satu bahasan
  python3 cek_mutu.py 04-002..04-005      -> rentang bahasan
  python3 cek_mutu.py 4                   -> semua file bahasan yang ADA di bab 4 + kitab.json
  python3 cek_mutu.py 4 --lengkap         -> sama, dan semua bahasan bab 4 wajib ada + ringkasan/miskonsepsi/latihan bab

Memeriksa:
  1. UTUH: kerangka huruf mt (tanpa harakat/tanda baca) sama kata demi kata dengan teks syarah sumber.
     Salah ketik sumber hanya boleh dibetulkan lewat "kor".
  2. MATAN: lafaz <span class="m"> dibandingkan dengan MATAN RUJUKAN bahasan (ambil.py). Kemiripan harus >= MATAN_MIN.
     Perbedaan naskah (riwayat matan versi al-Mahalli) atau batas rujukan yang meleset dijelaskan di "mkor".
  3. Harakat penuh, terjemah utuh dan berpasangan 1-ke-1 per <p>, terjemah matan (mtr).
  4. Kedalaman: ex (prosa di luar <svg>), <h4> bernomor, SVG ilustratif, tabel; kd (kaidah), dl (dalil),
     ct (contoh dan terapan, banyak), nt (miskonsepsi), mf (mufradat dan istilah).
  5. Takhrij: setiap <sup class="fn">n</sup> punya butir fn {n, h, dk}; tk wajib bila ada df/mw/la.
  6. SVG aman mode gelap, kebersihan HTML/ejaan, anti-boilerplate.
Ambang di AMBANG: BELUM DIKUNCI (dikunci setelah sampel disetujui Udox).
"""
import json, math, pathlib, re, sys, difflib, xml.etree.ElementTree as ET
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

ROOT = pathlib.Path(__file__).resolve().parent
SY = ROOT / "syarah"

# ------------------------------------------------------------------ AMBANG (BELUM DIKUNCI)
AMBANG = {
    #         ex: rasio x L, min, cap | h4: dasar + L/per | svg bila L>= | tbl bila L>= | kaidah | dalil | contoh: dasar + L/per | .kr miskonsepsi
    "tarif":   dict(ex_r=6.0, ex_min=3500, ex_cap=9500, h4_base=3, h4_per=300, viz_L=250, tbl_L=600,  kd=1, dl=1, ct_base=4, ct_per=250, kr_nt=2),
    "taqsim":  dict(ex_r=5.5, ex_min=3500, ex_cap=9500, h4_base=3, h4_per=300, viz_L=250, tbl_L=0,    kd=1, dl=1, ct_base=5, ct_per=250, kr_nt=2),
    "masalah": dict(ex_r=6.0, ex_min=3500, ex_cap=9500, h4_base=3, h4_per=300, viz_L=250, tbl_L=600,  kd=1, dl=2, ct_base=5, ct_per=250, kr_nt=2),
}
KD_PER = 500         # +1 kaidah tiap 500 huruf
TR_RATIO = 1.15      # huruf terjemah >= 1.15 x huruf Arab (gundul): terjemah utuh, bukan ringkasan
HARAKAT_MIN = 0.62   # tanda harakat per huruf Arab di mt (harakat penuh)
MATAN_MIN = 0.90     # kemiripan lafaz <span class="m"> dengan matan rujukan (tanpa mkor)
MATAN_MIN_MKOR = 0.70
MF_ROWS = lambda L: max(6, min(14, round(L / 60)))
CT_MIN = 280         # huruf minimal satu contoh (.kasus)
TK_MIN = 250

# ------------------------------------------------------------------ data
J = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
KIT = J["KITAB"]
U = {u["id"]: (k, u) for k in KIT for u in k["u"]}
ORDER = [u["id"] for k in KIT for u in k["u"]]
CSS = (ROOT / "style.css").read_text(encoding="utf-8")
VALID_SV = set(re.findall(r"\.(sv-[a-zA-Z0-9_-]+)", CSS))
TEXT_FILL_OK = {"sv-t", "sv-s", "sv-n", "sv-ar", "sv-acc-t", "sv-bad-t", "sv-q-t", "sv-gold-t"}
VOID = {'br', 'img', 'hr', 'rect', 'path', 'circle', 'line', 'ellipse', 'polygon', 'polyline', 'use', 'stop'}
FN = re.compile(r'<sup class="fn">(\d+)</sup>')

DIAC = re.compile(r'[ً-ٰٟـ]')
def nw(w):
    w = DIAC.sub('', w)
    w = re.sub('[أإآٱ]', 'ا', w)
    w = w.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    return re.sub(r'[^ء-ي]', '', w)
WORD = re.compile(r'[ء-يً-ٰٟـ]+')

def tag_balance(h):
    st, errs = [], []
    for m in re.finditer(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>', h):
        close, name, selfc = m.group(1), m.group(2).lower(), m.group(3)
        if name in VOID or selfc: continue
        if not close: st.append(name)
        elif st and st[-1] == name: st.pop()
        else:
            errs.append('</%s>' % name)
            if name in st:
                while st and st[-1] != name: errs.append('<%s>' % st.pop())
                st.pop()
    return errs + ['<%s>' % t for t in st]

def text_len(h):
    return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip())

# ------------------------------------------------------------------ SVG (dari proyek Riyadh)
def svg_text_box(text, cls, el, tx, ty, anchor):
    t = re.sub(r"<[^>]+>", "", text or "")
    st_low = (el.attrib.get("style", "") or "").lower()
    m_fs = re.search(r"font-size\s*:\s*([\d.]+)\s*px", st_low)
    c = (cls or "").split()
    if m_fs: fs = float(m_fs.group(1))
    elif "sv-ar" in c: fs = 22.0
    elif "sv-t" in c: fs = 15.5
    elif "sv-s" in c or "sv-cn" in c: fs = 13.0
    elif "sv-n" in c: fs = 12.0
    else: fs = 13.0
    is_ar = "sv-ar" in c
    is_bold = ("sv-t" in c) or (el.attrib.get("font-weight", "") in ("600", "700", "bold"))
    extra_ls = (0.0 if re.search(r"letter-spacing\s*:\s*0", st_low) else 0.06 * fs) if "sv-n" in c else 0.0
    base = DIAC.sub("", t)
    w = 0.0
    if is_ar:
        for ch in base:
            if ch == " ": w += fs * 0.28
            elif ch in "اأإآرذدزوةء": w += fs * 0.38
            elif ch in "سشصض": w += fs * 0.70
            elif "؀" <= ch <= "ۿ": w += fs * 0.50
            else: w += fs * 0.55
    else:
        sc = 0.57 * (1.06 if is_bold else 1.0)
        for ch in base:
            if ch in " ilI1.,:;!'|()[]·-–": w += fs * sc * 0.52 + extra_ls
            elif ch in "MWm@—": w += fs * sc * 1.42 + extra_ls
            elif ch == "ﷺ": w += fs * 1.15
            elif "؀" <= ch <= "ۿ": w += fs * 0.52
            else: w += fs * sc + extra_ls
    if anchor == "middle": x0, x1 = tx - w / 2.0, tx + w / 2.0
    elif anchor == "end": x0, x1 = tx - w, tx
    else: x0, x1 = tx, tx + w
    asc = fs * (0.72 if is_ar else 0.76); desc = fs * (0.30 if is_ar else 0.24)
    return x0, x1, ty - asc, ty + desc, w

def check_svg(raw, where):
    out = []
    if re.search(r"#[0-9a-fA-F]{3,6}\b", raw): out.append("[HEX COLOR] %s" % where)
    try: root = ET.fromstring(raw)
    except Exception as e: return out + ["[SVG XML ERR] %s: %s" % (where, e)]
    vb = [float(x) for x in root.attrib.get("viewBox", "0 0 540 200").split()]
    vx, vy, vw, vh = vb
    shapes, texts = [], []
    def walk(el, dx=0.0, dy=0.0):
        m_tr = re.search(r"translate\(\s*([-\d.]+)\s*[,\s]\s*([-\d.]+)\s*\)", el.attrib.get("transform", ""))
        if m_tr: dx += float(m_tr.group(1)); dy += float(m_tr.group(2))
        tag = el.tag.split("}")[-1]; cs = el.attrib.get("class", "").split()
        for c in cs:
            if c not in VALID_SV: out.append("[UNKNOWN SVG CLS] %s: <%s class='%s'>" % (where, tag, c))
        if tag in ("rect", "circle", "ellipse", "path", "polygon", "line", "polyline"):
            if "sv-ar" in cs: out.append("[SHAPE SV-AR] %s" % where)
            if not cs and not ({"fill", "stroke", "style"} & set(el.attrib)): out.append("[SHAPE NO STYLE] %s <%s>" % (where, tag))
        if tag == "rect":
            rw, rh = float(el.attrib.get("width", 0)), float(el.attrib.get("height", 0))
            if rw >= 16 and rh >= 12 and not (rw >= vw * 0.96 and rh >= vh * 0.90):
                shapes.append(("rect", rw * rh, (float(el.attrib.get("x", 0)) + dx, float(el.attrib.get("y", 0)) + dy, rw, rh)))
        elif tag == "circle":
            r = float(el.attrib.get("r", 0))
            if r >= 12: shapes.append(("circle", math.pi * r * r, (float(el.attrib.get("cx", 0)) + dx, float(el.attrib.get("cy", 0)) + dy, r)))
        elif tag == "ellipse":
            rx, ry = float(el.attrib.get("rx", 0)), float(el.attrib.get("ry", 0))
            if rx >= 16 and ry >= 10: shapes.append(("ellipse", math.pi * rx * ry, (float(el.attrib.get("cx", 0)) + dx, float(el.attrib.get("cy", 0)) + dy, rx, ry)))
        elif tag == "text":
            if not (set(cs) & TEXT_FILL_OK) and not ({"fill", "style"} & set(el.attrib)): out.append("[TEXT NO FILL] %s" % where)
            s = "".join(el.itertext()).strip()
            if s: texts.append((s, el.attrib.get("class", ""), el, float(el.attrib.get("x", 0)) + dx, float(el.attrib.get("y", 0)) + dy, el.attrib.get("text-anchor", "start")))
        for ch in el: walk(ch, dx, dy)
    walk(root)
    boxes = []
    for s, cls, el, tx, ty, an in texts:
        x0, x1, y0, y1, ew = svg_text_box(s, cls, el, tx, ty, an)
        boxes.append((s, x0, x1, y0, y1))
        if x0 < vx + 1 or x1 > vx + vw - 1 or y0 < vy - 2 or y1 > vy + vh + 2:
            out.append("[TEXT OOB] %s: '%s'" % (where, s[:30]))
        enc = []
        for kind, area, p in shapes:
            if kind == "rect" and p[0] <= tx <= p[0] + p[2] and p[1] <= ty <= p[1] + p[3]: enc.append((area, kind, p))
            elif kind == "circle" and (tx - p[0]) ** 2 + (ty - p[1]) ** 2 <= p[2] ** 2: enc.append((area, kind, p))
            elif kind == "ellipse" and ((tx - p[0]) / p[2]) ** 2 + ((ty - p[1]) / p[3]) ** 2 <= 1: enc.append((area, kind, p))
        if enc:
            enc.sort(key=lambda z: z[0]); _, kind, p = enc[0]; ym = (y0 + y1) / 2
            if kind == "rect" and (x0 < p[0] + 3 or x1 > p[0] + p[2] - 3):
                out.append("[RECT OVERFLOW] %s: '%s'" % (where, s[:30]))
            elif kind == "circle" and max(math.hypot(x - p[0], y - p[1]) for x in (x0, x1) for y in (y0, ym, y1)) > p[2] - 2:
                out.append("[CIRCLE OVERFLOW] %s: '%s'" % (where, s[:30]))
            elif kind == "ellipse" and max(((x - p[0]) / p[2]) ** 2 + ((y - p[1]) / p[3]) ** 2 for x in (x0, x1) for y in (y0, ym, y1)) > 0.96:
                out.append("[ELLIPSE OVERFLOW] %s: '%s'" % (where, s[:30]))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if min(a[2], b[2]) - max(a[1], b[1]) > 3 and min(a[4], b[4]) - max(a[3], b[3]) > 3:
                out.append("[TEXT OVERLAP] %s: '%s' x '%s'" % (where, a[0][:20], b[0][:20]))
    return out


def words(h):
    """Kerangka kata Arab dari HTML/teks: buang tag, nomor takhrij, penanda halaman lama, harakat."""
    h = re.sub(r'<sup class="fn">\d+</sup>', ' ', h or '')
    h = re.sub(r'<[^>]+>', ' ', h)
    h = re.sub(r'[<‹]\s*ص\s*\d+\s*[>›]', ' ', h)
    return [x for x in (nw(m) for m in WORD.findall(h)) if x]

def matan_words(h, src=False):
    """Kata-kata yang ditandai sebagai lafaz matan: isi ( … ) di sumber, isi <span class="m"> di mt."""
    if src:
        segs, d, cur = [], 0, []
        for ch in h:
            if ch == '(':
                d += 1
                if d == 1: cur = []; continue
            if ch == ')' and d:
                d -= 1
                if d == 0: segs.append(''.join(cur)); continue
            if d: cur.append(ch)
        return words(' '.join(segs))
    out = []
    for m in re.finditer(r'<span class="m">', h):
        i, d = m.end(), 1
        for t in re.finditer(r'<(/?)span\b[^>]*>', h[i:]):
            d += -1 if t.group(1) else 1
            if d == 0:
                out.append(h[i:i + t.start()]); break
    return words(' '.join(out))

def apply_kor(ws, kor):
    K = {nw(a): [x for x in (nw(y) for y in b.split()) if x] for a, b in (kor or {}).items()}
    out = []
    for w in ws:
        out.extend(K.get(w, [w]))
    return out

def diff_words(a, b, n=4):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': continue
        out.append('%s sumber[%s] -> mt[%s]' % (op, ' '.join(a[i1:i2])[:60], ' '.join(b[j1:j2])[:60]))
        if len(out) >= n: break
    return out

SEEN = {}

def blocks(h, cls):
    """Isi tiap <div class="cls"> (sederhana: sampai </div> penutup yang seimbang)."""
    out = []
    for m in re.finditer(r'<div class="%s"[^>]*>' % cls, h or ''):
        i, d = m.end(), 1
        for tg in re.finditer(r'<(/?)div\b[^>]*>', h[i:]):
            d += -1 if tg.group(1) else 1
            if d == 0:
                out.append(h[i:i + tg.start()]); break
    return out

def check_unit(uid, S):
    k, u = U[uid]
    iss = []
    def bad(code, msg=''): iss.append('[%s] %s%s' % (code, uid, (': ' + msg) if msg else ''))
    raw = json.dumps(S, ensure_ascii=False)
    L = u['len']
    jn = S.get('jn') or u['jn']
    A = AMBANG.get(jn)
    if not A: bad('JN ERR', jn); return iss, {}
    for f in ('title', 'mt', 'mtr', 'tr', 'mf', 'mfn', 'ex', 'kd', 'dl', 'ct', 'nt'):
        if not S.get(f): bad('FIELD MISSING', f)
    for f in ('mt', 'mtr', 'tr', 'mf', 'ex', 'kd', 'dl', 'ct', 'nt', 'kr', 'tk'):
        if isinstance(S.get(f), str):
            tb = tag_balance(S[f])
            if tb: bad('HTML ERR', '%s %s' % (f, tb[:4]))
    if '<a href="#' in raw: bad('LINK ERR', 'jangan pakai <a href="#...">')
    if re.search(r'\btobat\b', raw, re.I): bad('EJAAN', "pakai 'taubat'")
    if re.search(r'\b(unit|halaman ini)\b', ' '.join(str(S.get(f, '')) for f in ('ex', 'ct', 'nt', 'kr', 'kd', 'dl')), re.I):
        bad('KATA TERLARANG', 'jangan menulis "unit"/"halaman ini" di teks pembaca; pakai "bahasan ini"')
    if 'ﷺ' in S.get('mt', ''): bad('MT SAW', 'jangan ganti lafaz shalawat dengan ﷺ di mt (harus seperti kitab)')
    if S.get('title') and not (2 <= len(S['title'].split()) <= 9): bad('TITLE', '2–9 kata')
    mt = S.get('mt', '')
    # 1. UTUH + 2. MATAN
    if mt:
        src = ' '.join(u['src'])
        a, b = apply_kor(words(src), S.get('kor')), words(mt)
        if a != b:
            bad('TIDAK UTUH', 'kerangka kata mt berbeda dari sumber (%d vs %d kata): %s' % (len(a), len(b), ' | '.join(diff_words(a, b))))
        ref, got = words(u.get('mr', '')), matan_words(mt)
        r = difflib.SequenceMatcher(None, ref, got, autojunk=False).ratio() if ref or got else 1.0
        lim = MATAN_MIN_MKOR if S.get('mkor') else MATAN_MIN
        if r < lim:
            bad('MATAN MARK', 'kemiripan lafaz matan %.2f < %.2f: %s' % (r, lim, ' | '.join(diff_words(ref, got, 4))))
        if S.get('mkor') and text_len(S['mkor']) < 40: bad('MKOR SHORT', 'jelaskan perbedaan matan dengan jelas')
        if not re.search(r'<span class="m">', mt): bad('MATAN NONE', 'tidak ada lafaz matan yang ditandai')
        letters = len(re.findall(r'[ء-ي]', re.sub(r'<[^>]+>', ' ', mt)))
        har = len(re.findall(r'[ً-ْ]', mt))
        if letters and har / letters < HARAKAT_MIN: bad('HARAKAT', 'rasio %.2f < %.2f (harakat penuh)' % (har / letters, HARAKAT_MIN))
    # 3. terjemah
    tr = S.get('tr', '')
    if tr:
        tl = text_len(re.sub(r'<sup[^>]*>.*?</sup>', '', tr))
        if tl < TR_RATIO * L: bad('TR SHORT', 'terjemah %d huruf < %.2f x %d (harus utuh)' % (tl, TR_RATIO, L))
        mt_ps = re.findall(r'<p\b[^>]*>.*?</p>', mt, re.S)
        tr_ps = re.findall(r'<p\b[^>]*>.*?</p>', tr, re.S)
        if len(mt_ps) != len(tr_ps): bad('PAIR COUNT', 'jumlah <p> tr (%d) != mt (%d)' % (len(tr_ps), len(mt_ps)))
        if tr.count('class="m"') < 1 and mt.count('class="m"'): bad('TR MATAN', 'tandai terjemah lafaz matan dengan <b class="m">')
    mtr = S.get('mtr', '')
    if mtr and mt:
        ml = len(re.findall(r'[ء-ي]', ' '.join(re.findall(r'<span class="m">(.*?)</span>', mt, re.S))))
        if text_len(mtr) < 1.1 * ml: bad('MTR SHORT', 'terjemah matan %d huruf < 1.1 x %d' % (text_len(mtr), ml))
        if FN.search(mtr): bad('MTR FN', 'jangan pasang nomor takhrij di mtr')
    # 5. takhrij
    fn = S.get('fn') or []
    nums = sorted(set(FN.findall(mt)), key=int)
    if [str(x.get('n')) for x in fn] != nums: bad('FN ERR', 'fn %s tidak sama dengan penanda mt %s' % ([x.get('n') for x in fn], nums))
    for x in fn:
        if text_len(x.get('h', '')) < 60: bad('FN SHORT', 'takhrij #%s terlalu pendek' % x.get('n'))
    if any(x.get('dk') in ('df', 'mw', 'la') for x in fn) and text_len(S.get('tk', '')) < TK_MIN:
        bad('TK SHORT', 'ada riwayat lemah/palsu: catatan takhrij >= %d huruf' % TK_MIN)
    if FN.findall(tr) and sorted(set(FN.findall(tr)), key=int) != nums: bad('TR FN', 'penanda takhrij di tr harus %s' % nums)
    hadits = len(re.findall(r'<span class="h">', mt))
    # 4. kedalaman
    ex = S.get('ex', '')
    prose = text_len(re.sub(r'<svg\b.*?</svg>', '', ex, flags=re.S))
    need = min(A['ex_cap'], max(A['ex_min'], int(A['ex_r'] * L)))
    if ex and prose < need: bad('EX SHORT', 'prosa %d < %d (jenis %s, L=%d)' % (prose, need, jn, L))
    h4 = re.findall(r'<h4>(\d+)\.\s', ex)
    need_h4 = A['h4_base'] + L // A['h4_per']
    if ex and len(h4) < need_h4: bad('H4 LOW', '%d subjudul bernomor < %d' % (len(h4), need_h4))
    if h4 and [int(x) for x in h4] != list(range(1, len(h4) + 1)): bad('H4 NUM', 'nomor <h4> harus 1, 2, 3, …')
    allh = ex + S.get('ct', '') + S.get('kr', '') + S.get('nt', '')
    if ex and L >= A['viz_L'] and allh.count('<svg') < 1: bad('NO SVG', 'L=%d >= %d: wajib minimal satu SVG ilustratif' % (L, A['viz_L']))
    for sv in re.findall(r'<svg\b.*?</svg>', allh, re.S):
        n_rect = len(re.findall(r'<rect\b', sv))
        n_org = len(re.findall(r'<(?:circle|ellipse|path)\b', sv))
        if n_org < 3 or n_rect > n_org:
            bad('SVG KOTAK', 'SVG harus ilustratif (lingkaran/elips/path/kurva/ikon), bukan deretan kotak: rect=%d, bentuk organik=%d' % (n_rect, n_org))
    if ex and L >= A['tbl_L'] and allh.count('class="tbl') < 1: bad('NO TBL', 'L=%d >= %d: wajib minimal satu tabel .tbl' % (L, A['tbl_L']))
    # kaidah
    kd = S.get('kd', '')
    kds = blocks(kd, 'kaidah')
    need_kd = A['kd'] + L // KD_PER
    if kd and len(kds) < need_kd: bad('KD LOW', '%d kaidah < %d' % (len(kds), need_kd))
    for i, b in enumerate(kds, 1):
        if 'class="kd-ar"' not in b or 'class="kd-id"' not in b: bad('KD FORMAT', 'kaidah %d butuh <p class="kd-ar" lang="ar"> dan <p class="kd-id">' % i)
        elif 'lang="ar"' not in b: bad('KD LANG', 'kaidah %d: kd-ar wajib lang="ar"' % i)
    # dalil
    dl = S.get('dl', '')
    dls = blocks(dl, 'dalil-i')
    if dl and len(dls) < A['dl']: bad('DL LOW', '%d dalil < %d' % (len(dls), A['dl']))
    for i, b in enumerate(dls, 1):
        for c in ('dl-ar', 'dl-tr', 'dl-ref', 'dl-wj'):
            if 'class="%s"' % c not in b: bad('DL FORMAT', 'dalil %d tanpa .%s' % (i, c))
    # contoh dan terapan
    ct = S.get('ct', '')
    cts = blocks(ct, 'kasus')
    need_ct = A['ct_base'] + L // A['ct_per']
    if ct and len(cts) < need_ct: bad('CT LOW', '%d contoh < %d (contoh harus banyak)' % (len(cts), need_ct))
    for i, b in enumerate(cts, 1):
        if text_len(b) < CT_MIN: bad('CT SHORT', 'contoh %d: %d huruf < %d' % (i, text_len(b), CT_MIN))
        if 'class="tp"' not in b: bad('CT TERAPAN', 'contoh %d tanpa <p class="tp"> (penerapan kaidah)' % i)
        if 'class="kn"' not in b: bad('CT NO', 'contoh %d tanpa nomor <span class="kn">' % i)
    nt = S.get('nt', '')
    if 'class="nb nb-k"' not in nt or nt.count('class="kr"') < A['kr_nt']:
        bad('NT WEAK', 'butuh <section class="nb nb-k"> dengan >= %d .kr' % A['kr_nt'])
    # kosakata
    mf = S.get('mf', '')
    if mf:
        if '<thead' in mf or '<tbody' in mf: bad('MF THEAD')
        if not mf.startswith('<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>'): bad('MF HDR', 'header harus Lafaz|Arti|Keterangan')
        trs = [x for x in re.findall(r'<tr[^>]*>(.*?)</tr>', mf, re.S) if '<td' in x]
        if S.get('mfn') != len(trs): bad('MFN ERR', 'mfn=%s baris=%d' % (S.get('mfn'), len(trs)))
        if len(trs) < MF_ROWS(L): bad('MF DEPTH', '%d baris < %d' % (len(trs), MF_ROWS(L)))
        ket = []
        for i, x in enumerate(trs, 1):
            tds = re.findall(r'<td[^>]*>(.*?)</td>', x, re.S)
            if len(tds) != 3: bad('MF COL', 'baris %d: %d kolom' % (i, len(tds))); continue
            if 'class="lf"' not in tds[0]: bad('MF LF', 'baris %d tanpa <span class="lf">' % i)
            kl = text_len(tds[2]); ket.append(kl)
            if kl < 40: bad('MF KET SHORT', 'baris %d: %d huruf' % (i, kl))
        if ket and sum(ket) / len(ket) < 70: bad('MF KET AVG', 'rata-rata %d < 70' % (sum(ket) / len(ket)))
    for f, h in S.items():
        if isinstance(h, str):
            for sm in re.finditer(r'<svg\b.*?</svg>', h, re.S):
                iss += check_svg(sm.group(0), '%s.%s' % (uid, f))
    for p in re.findall(r'<p>(.*?)</p>', ex + ct + nt + S.get('kr', ''), re.S):
        x = re.sub(r'\s+', ' ', p).strip()
        if len(x) > 130:
            if x in SEEN and SEEN[x] != uid: bad('BOILERPLATE', 'sama dengan %s: %s' % (SEEN[x], x[:60]))
            else: SEEN[x] = uid
    return iss, {'jn': jn, 'L': L, 'ex': prose, 'need': need, 'ct': len(cts), 'ct_need': need_ct}

def check_kitab(kn, lengkap):
    iss = []
    f = SY / ('%02d' % kn) / 'kitab.json'
    k = KIT[kn]
    if not f.exists():
        return ['[KITAB MISSING] %02d/kitab.json' % kn]
    S = json.loads(f.read_text(encoding='utf-8'))
    if S.get('kn') != kn: iss.append('[KITAB KN] %02d' % kn)
    if not S.get('id') or len(S['id']) < 4: iss.append('[KITAB ID] %02d: judul Indonesia bab' % kn)
    intro = S.get('intro', '')
    if not re.search(r'<div class="peta">(.*?)</div>\s*$', intro, re.S): iss.append('[PETA ERR] %02d: intro harus ditutup <div class="peta">' % kn)
    if '<ul class="tujuan">' not in intro: iss.append('[TUJUAN] %02d: intro wajib memuat <ul class="tujuan"> (yang akan dipelajari)' % kn)
    if text_len(intro) < 800: iss.append('[INTRO SHORT] %02d: %d < 800' % (kn, text_len(intro)))
    bg = S.get('bg', '')
    if '<svg' not in bg and 'class="tbl' not in bg: iss.append('[BG ERR] %02d: bagan bab wajib berisi <svg> atau .tbl' % kn)
    for sm in re.finditer(r'<svg\b.*?</svg>', bg, re.S):
        iss += check_svg(sm.group(0), '%02d.bg' % kn)
    if lengkap:
        if not S.get('ks', '').startswith('<ol class="ksl">'): iss.append('[KS ERR] %02d: ks diawali <ol class="ksl">' % kn)
        ms = S.get('ms', '')
        if 'class="nb nb-k"' not in ms or ms.count('class="kr"') < 3: iss.append('[MS ERR] %02d: rekap miskonsepsi >= 3 .kr' % kn)
        lt = S.get('lt', '')
        n_lt = len(re.findall(r'<details class="lt">\s*<summary>.+?</summary>\s*<div>', lt, re.S))
        if n_lt < 4: iss.append('[LT ERR] %02d: latihan >= 4 soal <details class="lt"><summary>soal</summary><div>jawaban</div></details> (ada %d)' % (kn, n_lt))
    for fk in ('intro', 'bg', 'ks', 'ms', 'lt'):
        tb = tag_balance(S.get(fk, ''))
        if tb: iss.append('[HTML ERR] %02d/kitab.json %s: %s' % (kn, fk, tb[:4]))
    if lengkap:
        have = {p.stem for p in (SY / ('%02d' % kn)).glob('[0-9][0-9]-[0-9][0-9][0-9].json')}
        miss = [u['id'] for u in k['u'] if u['id'] not in have]
        if miss: iss.append('[UNIT MISSING] %02d: %d bahasan belum ada: %s' % (kn, len(miss), ', '.join(miss[:15])))
    return iss

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args: print(__doc__); sys.exit(0)
    a = args[0]
    uids, kitabs = [], []
    if re.fullmatch(r'\d{1,2}', a):
        kn = int(a); kitabs = [kn]
        uids = [p.stem for p in sorted((SY / ('%02d' % kn)).glob('[0-9][0-9]-[0-9][0-9][0-9].json'))]
    else:
        m = re.fullmatch(r'(\d\d-\d\d\d)(?:\.\.(\d\d-\d\d\d))?', a)
        if not m or m.group(1) not in U: print('Argumen tidak dikenal:', a); sys.exit(2)
        i0 = ORDER.index(m.group(1)); i1 = ORDER.index(m.group(2)) if m.group(2) else i0
        uids = ORDER[i0:i1 + 1]
    total = 0
    for kn in kitabs:
        for x in check_kitab(kn, '--lengkap' in sys.argv):
            print('  ' + x); total += 1
    for uid in uids:
        f = SY / uid[:2] / (uid + '.json')
        if not f.exists():
            print('  [MISSING FILE] syarah/%s/%s.json' % (uid[:2], uid)); total += 1; continue
        try:
            S = json.loads(f.read_text(encoding='utf-8'))
        except Exception as e:
            print('  [JSON ERR] %s: %s' % (uid, e)); total += 1; continue
        if S.get('id') != uid:
            print('  [ID ERR] %s' % uid); total += 1; continue
        iss, info = check_unit(uid, S)
        for x in iss: print('  ' + x)
        total += len(iss)
        if info:
            print('%s: %-8s L=%5d ex=%5d/%5d contoh=%d/%d | %d issues' % (uid, info['jn'], info['L'], info['ex'], info['need'], info['ct'], info['ct_need'], len(iss)))
    print('\nSUMMARY %s (%d bahasan): TOTAL ISSUES: %d' % (a, len(uids), total))
    sys.exit(1 if total else 0)

if __name__ == '__main__':
    main()
