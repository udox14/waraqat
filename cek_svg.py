"""Cek tabrakan SVG di lebar ponsel (390px): teks keluar bingkai, teks bertumpuk, garis melintasi teks, teks terpotong tepi bentuk.
Butuh: pip install playwright && playwright install chromium.   Pakai: python3 cek_svg.py [filter nama, mis. 08-003]"""
import json,glob,re,asyncio,sys
from playwright.async_api import async_playwright
import os
REPO=os.path.dirname(os.path.abspath(__file__))
css=open(REPO+'/style.css').read()
its=[]
for f in sorted(glob.glob(REPO+'/syarah/*/*.json')):
    d=json.load(open(f)); nm=f.split('/')[-2]+'_'+f.split('/')[-1][:-5]
    for k,v in d.items():
        if isinstance(v,str):
            for i,m in enumerate(re.finditer(r'<svg\b.*?</svg>',v,re.S)): its.append((nm+'_'+k+str(i),m.group(0)))
JS='''(id)=>{const s=document.querySelector('[id="'+id+'"] svg');const vb=s.viewBox.baseVal;const out=[];
const T=[...s.querySelectorAll('text')].map(t=>{const b=t.getBBox();return {t:t.textContent,x:b.x,y:b.y,w:b.width,h:b.height}});
for(const a of T){if(a.x<-1||a.y<-1||a.x+a.w>vb.width+1||a.y+a.h>vb.height+1)out.push('KELUAR: '+a.t)}
for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],b=T[j];const ox=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x),oy=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);if(ox>2&&oy>3)out.push('TUMPANG: '+a.t+' | '+b.t)}

const G=[...s.querySelectorAll('circle,ellipse,rect,polygon,path,line,polyline')];
const all=[...s.querySelectorAll('*')];
const filled=G.filter(g=>!(g.classList.contains('sv-ln')||getComputedStyle(g).fill==='none'));
const covered=(g,p)=>{const gi=all.indexOf(g);return filled.some(f=>all.indexOf(f)>gi&&f.isPointInFill(p))};
for(const g of G){const isLine=g.classList.contains('sv-ln')||getComputedStyle(g).fill==='none';
 if(isLine){const L=g.getTotalLength();for(const a of T){if(!a.t.trim())continue;let hit=0;for(let d=0;d<L;d+=2){const q=g.getPointAtLength(d);if(q.x>a.x+1&&q.x<a.x+a.w-1&&q.y>a.y+2&&q.y<a.y+a.h-2){const p=s.createSVGPoint();p.x=q.x;p.y=q.y;if(!covered(g,p))hit++}}if(hit>1)out.push('GARIS LEWAT: '+a.t)}}
 else{for(const a of T){if(!a.t.trim())continue;const pts=[[a.x+1,a.y+3],[a.x+a.w-1,a.y+3],[a.x+1,a.y+a.h-3],[a.x+a.w-1,a.y+a.h-3]];const ins=pts.map(([x,y])=>{const p=s.createSVGPoint();p.x=x;p.y=y;return g.isPointInFill(p)});const n=ins.filter(Boolean).length;if(n>0&&n<4&&!pts.every(([x,y])=>{const p=s.createSVGPoint();p.x=x;p.y=y;return covered(g,p)}))out.push('POTONG BENTUK('+g.tagName+'): '+a.t)}}}
return [...new Set(out)]}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':800})
        body=''.join(f'<div id="{n}" style="width:370px"><figure class="viz">{h}</figure></div>' for n,h in its)
        await pg.set_content(f'<html><head><style>{css}</style></head><body>{body}</body></html>'); await pg.wait_for_timeout(500)
        tot=0
        for n,_ in its:
            if len(sys.argv)>1 and not any(a in n for a in sys.argv[1:]): continue
            r=await pg.evaluate(JS,n)
            if r: tot+=1; print(n); [print('   ',x) for x in r]
        print('SVG bermasalah:',tot,'/',len(its))
        await b.close()
asyncio.run(main())
