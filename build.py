#!/usr/bin/env python3
"""Gabungkan kerangka (data.json) + syarah (syarah/NN/*.json) menjadi HTML pembaca Syarh al-Waraqat.

Pakai:
  python3 build.py            -> validasi + tulis semua jilid ke dist/ + perbarui ringkasan PROGRES.md
  python3 build.py 1          -> hanya jilid yang memuat Kitab 1 (lebih cepat saat menggarap satu kitab)
  python3 build.py --cek      -> validasi saja, tidak menulis apa pun

Susunan syarah:
  syarah/01/kitab.json        -> isian tingkat bab: kn, id, intro, bg, ks, ms, lt, catatan
  syarah/01/01-002.json       -> isian satu bahasan (lihat PANDUAN §4)
Jilid: jilid.json = [{"nama": "...", "file": "....html", "dari": 0, "sampai": 5}] (nomor bagian). Satu jilid saja.
"""
import json, os, re, sys, glob, datetime, copy

ROOT = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, *a)

UNIT_FIELDS = {'id', 'title', 'jn', 'mt', 'mtr', 'tr', 'mf', 'mfn', 'ex', 'kd', 'dl', 'ct', 'nt', 'kr', 'fn', 'tk', 'kor', 'mkor', 'catatan'}
KITAB_FIELDS = {'kn', 'id', 'intro', 'bg', 'ks', 'ms', 'lt', 'catatan'}
HTML_FIELDS = {'mt', 'mtr', 'tr', 'mf', 'ex', 'kd', 'dl', 'ct', 'nt', 'kr', 'tk', 'intro', 'bg', 'ks', 'ms', 'lt'}
JENIS = {'tarif', 'taqsim', 'masalah'}
DERAJAT = {'sh', 'hs', 'df', 'mw', 'la', 'mq', 'rj', 'tq'}
VOID = {'br', 'img', 'hr', 'rect', 'path', 'circle', 'line', 'ellipse', 'polygon', 'polyline', 'use', 'stop'}
FN = re.compile(r'<sup class="fn">(\d+)</sup>')

def tag_balance(h):
    st, errs = [], []
    for m in re.finditer(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>', h):
        close, name, selfc = m.group(1), m.group(2).lower(), m.group(3)
        if name in VOID or selfc:
            continue
        if not close:
            st.append(name)
        elif st and st[-1] == name:
            st.pop()
        else:
            errs.append('</%s> tak berpasangan' % name)
            if name in st:
                while st and st[-1] != name:
                    errs.append('<%s> tak ditutup' % st.pop())
                st.pop()
    errs += ['<%s> tak ditutup' % t for t in st]
    return errs[:5]

def load():
    J = json.load(open(P('data.json'), encoding='utf-8'))
    K = J['KITAB']
    U = {u['id']: (k, u) for k in K for u in k['u']}
    return J, K, U

def merge(J, K, U):
    errors, warns, done_units, done_kitab = [], [], [], []
    for d in sorted(glob.glob(P('syarah', '[0-9][0-9]'))):
        kn = int(os.path.basename(d))
        if kn >= len(K):
            errors.append('syarah/%s: kitab tidak ada' % os.path.basename(d)); continue
        k = K[kn]
        kf = os.path.join(d, 'kitab.json')
        if os.path.exists(kf):
            try:
                S = json.load(open(kf, encoding='utf-8'))
            except Exception as e:
                errors.append('%02d/kitab.json: JSON rusak (%s)' % (kn, e)); S = None
            if S is not None:
                if S.get('kn') != kn:
                    errors.append('%02d/kitab.json: "kn" harus %d' % (kn, kn))
                for f in S:
                    if f not in KITAB_FIELDS:
                        errors.append('%02d/kitab.json: isian tidak dikenal "%s"' % (kn, f))
                for f in ('intro', 'bg', 'ks', 'ms', 'lt'):
                    if S.get(f):
                        e = tag_balance(S[f])
                        if e: errors.append('%02d/kitab.json %s: %s' % (kn, f, '; '.join(e)))
                        k[f] = S[f]
                if S.get('id'):
                    k['id'] = S['id']
                done_kitab.append(kn)
        for f in sorted(glob.glob(os.path.join(d, '[0-9][0-9]-[0-9][0-9][0-9].json'))):
            name = '%02d/%s' % (kn, os.path.basename(f))
            uid = os.path.basename(f)[:-5]
            try:
                S = json.load(open(f, encoding='utf-8'))
            except Exception as e:
                errors.append('%s: JSON rusak (%s)' % (name, e)); continue
            if uid not in U or U[uid][0] is not k:
                errors.append('%s: unit %s tidak ada di kitab %d' % (name, uid, kn)); continue
            if S.get('id') != uid:
                errors.append('%s: "id" harus "%s"' % (name, uid)); continue
            u = U[uid][1]
            bad = False
            for fk, v in S.items():
                if fk not in UNIT_FIELDS:
                    errors.append('%s: isian tidak dikenal "%s"' % (name, fk)); bad = True; continue
                if fk in HTML_FIELDS and isinstance(v, str):
                    e = tag_balance(v)
                    if e: errors.append('%s %s: %s' % (name, fk, '; '.join(e))); bad = True
            if bad: continue
            if not S.get('mt'):
                errors.append('%s: mt (matan berharakat dengan penanda takhrij) wajib ada' % name); continue
            nums = FN.findall(S['mt'])
            fn = S.get('fn') or []
            fnn = [str(x.get('n')) for x in fn]
            if sorted(set(nums), key=int) != sorted(fnn, key=int) or len(fnn) != len(set(fnn)):
                errors.append('%s fn: penanda di mt %s tidak sama dengan daftar fn %s' % (name, sorted(set(nums), key=int), fnn)); continue
            badfn = [x for x in fn if x.get('dk') not in DERAJAT or not x.get('h')]
            if badfn:
                errors.append('%s fn: tiap butir wajib {"n","h","dk"} dengan dk salah satu %s' % (name, '/'.join(sorted(DERAJAT)))); continue
            if S.get('tr') and nums and sorted(set(FN.findall(S['tr'])), key=int) != sorted(set(nums), key=int):
                errors.append('%s tr: penanda <sup class="fn">n</sup> di terjemah harus sama dengan matan %s, sekarang %s' % (
                    name, sorted(set(nums), key=int), FN.findall(S['tr']))); continue
            if S.get('jn') and S['jn'] not in JENIS:
                errors.append('%s jn: harus salah satu %s' % (name, sorted(JENIS))); continue
            for fk, v in S.items():
                if fk in ('id', 'catatan', 'kor', 'mkor'): continue
                u[fk] = v
            if not S.get('tr'):
                warns.append('%s: belum ada terjemah (tr)' % name)
            done_units.append(uid)
    return errors, warns, done_units, done_kitab

_DIAC = re.compile(r'[ً-ٰـ]')

def _matan_spans(h):
    out = []
    for m in re.finditer(r'<span class="m">', h or ''):
        i, d = m.end(), 1
        for t in re.finditer(r'<(/?)span\b[^>]*>', h[i:]):
            d += -1 if t.group(1) else 1
            if d == 0:
                out.append(h[i:i + t.start()]); break
    return out

def _bersih(s):
    s = re.sub(r'<sup class="fn">\d+</sup>', '', s)
    s = re.sub(r'^\s*\(|\)\s*$', '', s)
    s = re.sub(r'\)\s+\(', ' ', s)
    s = s.replace('(', '').replace(')', '')
    return re.sub(r'\s+', ' ', s).strip()

def matan_only(h):
    """Ambil lafaz matan al-Waraqat saja (isi <span class="m">) dari mt, tanpa kurung dan nomor takhrij.
    Paragraf matan baru dimulai bila sebuah <p> di mt dibuka langsung dengan <span class="m">; selain itu disambung."""
    paras = []
    for p in re.findall(r'<p\b[^>]*>(.*?)</p>', h or '', re.S) or [h or '']:
        spans = _matan_spans(p)
        if not spans: continue
        teks = _bersih(' '.join(spans))
        if not teks: continue
        baru = p.lstrip().startswith('<span class="m">')
        if paras and not baru:
            paras[-1] += ' ' + teks
        else:
            paras.append(teks)
    return ''.join('<p>%s</p>' % s for s in paras)

def stats(K):
    A = [u for k in K for u in k['u']]
    return {
        'unit': len(A),
        'terjemah': sum(1 for u in A if u.get('tr')),
        'syarah': sum(1 for u in A if u.get('ex')),
        'takhrij': sum(len(u['fn']) for u in A),
        'kitab_bersyarah': sorted({int(u['id'][:2]) for u in A if u.get('ex')}),
    }

def js(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

def slim(k):
    k = copy.deepcopy(k)
    for u in k['u']:
        for f in ('len', 'src', 'mr', 'jt'): u.pop(f, None)
    return k

def render(J, sub, title=None):
    tpl = open(P('template.html'), encoding='utf-8').read()
    style = open(P('style.css'), encoding='utf-8').read()
    out = tpl.replace('{{STYLE}}', style).replace('{{RUBU}}', js(J['RUBU'])).replace('{{KITAB}}', js([slim(k) for k in sub]))
    return out

def update_progres(st, done_units):
    f = P('PROGRES.md')
    if not os.path.exists(f):
        return
    t = open(f, encoding='utf-8').read()
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime('%Y-%m-%d %H:%M WIB')
    per = {}
    for uid in done_units:
        per.setdefault(uid[:2], []).append(uid)
    lines = ', '.join('B%s: %d bahasan' % (k, len(v)) for k, v in sorted(per.items())) or '(belum ada)'
    block = ('<!-- OTOMATIS:MULAI -->\n'
             '_Diperbarui build.py, %s_\n\n'
             '- Bahasan berterjemah: **%d / %d** · bersyarah: **%d**\n'
             '- Takhrij tercatat: %d\n'
             '- File syarah bahasan: %s\n'
             '<!-- OTOMATIS:SELESAI -->') % (now, st['terjemah'], st['unit'], st['syarah'], st['takhrij'], lines)
    t = re.sub(r'<!-- OTOMATIS:MULAI -->.*?<!-- OTOMATIS:SELESAI -->', block, t, flags=re.S)
    open(f, 'w', encoding='utf-8').write(t)

def main():
    cek = '--cek' in sys.argv
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    J, K, U = load()
    errors, warns, done_units, done_kitab = merge(J, K, U)
    for k in K:
        for u in k['u']:
            u['mm'] = matan_only(u['mt'])
    st = stats(K)
    for w in warns[:20]:
        print('PERINGATAN', w)
    if len(warns) > 20:
        print('PERINGATAN … dan %d lainnya' % (len(warns) - 20))
    for e in errors:
        print('GALAT', e)
    print('Ringkasan:', json.dumps(st, ensure_ascii=False))
    if errors:
        print('Build dibatalkan: perbaiki galat di atas.'); sys.exit(1)
    if cek:
        print('Cek OK.'); return
    os.makedirs(P('dist'), exist_ok=True)
    jil = json.load(open(P('jilid.json'), encoding='utf-8'))
    for j in jil:
        if only and not any(j['dari'] <= n <= j['sampai'] for n in only):
            continue
        sub = [k for k in K if j['dari'] <= k['kn'] <= j['sampai']]
        html = render(J, sub, j['nama'])
        open(P('dist', j['file']), 'w', encoding='utf-8').write(html)
        mb = len(html.encode('utf-8')) / 1e6
        print('Tulis dist/%s  %.2f MB%s' % (j['file'], mb, '  <-- MENDEKATI 10 MB (batas Kitabuna), pecah jilid ini di jilid.json' if mb > 9 else ''))
    update_progres(st, done_units)

if __name__ == '__main__':
    main()
