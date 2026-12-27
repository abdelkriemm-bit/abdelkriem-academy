# Printable model exams + answers. Usage: python3 make_pdf.py <output folder>
import html, os, sys, importlib.util, subprocess, re
H=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1]
from exams import EXAMS, MARKS
import random
def slots(n,seed):
    r=random.Random(seed);o=[]
    while len(o)<n:
        b=[0,1,2,3];r.shuffle(b);o+=b
    return o[:n]
def shuf(opts,seed,slot):
    r=random.Random(seed);o=list(opts[1:]);r.shuffle(o);o.insert(slot,opts[0]);return o
E=html.escape; AR=re.compile('[\u0600-\u06ff]')
def t(s,tag='span',c=''):
    if c=="w" and AR.search(s): return f'<{tag} class="w ar" dir="rtl">{E(s)}</{tag}>'
    return f'<{tag} class="{c}{" ar" if AR.search(s) and not re.match("[A-Za-z]",s) else ""}" dir="auto">{E(s)}</{tag}>'
def blank(s): return E(s).replace('............','<i class="bl"></i>')
def lines(n): return '<div class="ln"></div>'*n
FONT=os.environ.get('CAIRO_DIR','')
CSS=(f'@font-face{{font-family:CairoAr;src:url(file://{FONT}/cairo-arabic-400-normal.woff2);unicode-range:U+0600-06FF,U+200F,U+FE70-FEFF}}' if FONT else '')+'''@page{size:A4;margin:11mm 13mm 11mm}*{box-sizing:border-box}body{font:10.3pt/1.38 Inter,CairoAr,Cairo,"Noto Naskh Arabic",sans-serif;color:#1b2433;margin:0}
.ex{page-break-before:always}.ex:first-child{page-break-before:auto}.hd{background:#0f1b33;color:#fff;border-radius:8px;padding:9px 14px;display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.hd b{font-size:15pt;display:block}.hd small{color:#e8c98d;font-size:9.5pt}.hd .r{text-align:right;font-size:9pt;color:#dfe5f0}
.nm{display:flex;gap:18px;font-size:10pt;margin:4px 0 8px}.nm span{flex:1;border-bottom:1px solid #999}.nm span:last-child{flex:.5}
h3{font-size:11.4pt;color:#7a5512;border-bottom:1.6px solid #d4a24c;margin:11px 0 5px;padding-bottom:2px;display:flex;justify-content:space-between;break-after:avoid}h3 em{font-style:normal;white-space:nowrap;padding-left:10px;color:#555;font-size:9.5pt}
.q{margin:0 0 7px;break-inside:avoid}.q>b.n{color:#0f1b33}.o{display:grid;grid-template-columns:1fr 1fr;gap:1px 16px;padding-left:18px;margin-top:2px}.o.one{grid-template-columns:1fr}.o div{display:flex;gap:6px}
.o div>span:last-child{flex:1}.ar{direction:rtl;text-align:right;font-family:Inter,CairoAr,Cairo,sans-serif;font-size:10.8pt;line-height:1.5}.arq{display:block}
.tx{background:#f6f3ea;border-left:4px solid #d4a24c;padding:7px 11px;border-radius:4px;margin:3px 0 7px;break-inside:avoid}.bl{display:inline-block;width:26mm;border-bottom:1px solid #444}.ln{border-bottom:1px dotted #777;height:6.7mm}
.k{color:#1c6b34;font-weight:700}.w{color:#4b5566;font-size:9.8pt}.w.ar{display:block;font-size:10pt}.a{margin:0 0 6px;break-inside:avoid}.es p{margin:0 0 5px}.ft{font-size:8.6pt;color:#666;border-top:1px solid #ccc;margin-top:10px;padding-top:4px}'''
def head(e,ans): return f'<div class="hd"><div><b>{E(e["title"])}{" — Answers" if ans else ""}</b><small>{E(e["scope"])}</small></div><div class="r">English · Egyptian Baccalaureate · 2nd Year<br>Mohamed Abdelkriem · abdelkriemacademy.com<br>Total: 60 marks</div></div>'
def h3(n,s,m): return f'<h3><span>{n}. {s}</span><em>[{m}]</em></h3>'
def paper(e):
    k=f"bacx{e['n']}"; it=iter(slots(11,k)); L='abcd'; P=[];A=[]
    P.append(head(e,0)+'<div class="nm"><span>Name:</span><span>Mark: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; / 60</span></div>'); A.append(head(e,1))
    def mc(i,q,o,w,seed,one=None,rich=None):
        s=next(it);c=shuf(o,seed,s)
        one=max(map(len,c))>44 if one is None else one
        P.append(f'<div class="q"><b class="n">{i}.</b> {rich or ""}{('<div class="ar" dir="rtl">'+E(q)+'</div>' if AR.search(q) else E(q)) if q and not rich else ""}<div class="o{" one" if one else ""}">'+''.join(f'<div><span>{L[j]}.</span>{t(x)}</div>' for j,x in enumerate(c))+'</div></div>')
        A.append(f'<div class="a"><b>{i}.</b> <span class="k">{L[s]}</span> — {t(o[0])}<br>{t(w,"span","w")}</div>')
    def sec(n,s,m): P.append(h3(n,s,m)); A.append(h3(n,s,m))
    sec(1,'Choose the correct translation from a, b, c, or d.',3)
    for i,(q,o,w) in enumerate(e['tr'],1): mc(i,q,o,w,f"{k}t{i-1}",True)
    sec(2,'Choose the correct answer from a, b, c, or d.',5)
    for i,(q,o,w) in enumerate(e['mcq'],1): mc(i,q,o,w,f"{k}m{i-1}",None,blank(q))
    sec(3,'Find the word or phrase in the text that matches each meaning.',5); P.append(f'<div class="tx">{E(e["text"])}</div>')
    for i,(q,a) in enumerate(e['find'],1): P.append(f'<div class="q"><b class="n">{i}.</b> {E(q)} <i class="bl" style="width:46mm"></i></div>'); A.append(f'<div class="a"><b>{i}.</b> <span class="k">{E(a[0])}</span></div>')
    sec(4,'Complete the sentences using the correct form of the word in brackets.',5)
    for i,(q,a,w) in enumerate(e['form'],1): P.append(f'<div class="q"><b class="n">{i}.</b> {blank(q)}</div>'); A.append(f'<div class="a"><b>{i}.</b> <span class="k">{E(a[0])}</span> — {t(w,"span","w")}</div>')
    sec(5,'Read the information, then decide: True (T) or False (F). Justify your answer with evidence.','3 × 2 = 6')
    for i,(p,s,v,j) in enumerate(e['tf'],1): P.append(f'<div class="q"><b class="n">{i}.</b> {E(p)}<br><b>Statement:</b> {E(s)}<br>True: ____ &nbsp; False: ____ &nbsp; Justification:{lines(2)}</div>'); A.append(f'<div class="a"><b>{i}.</b> <span class="k">{v}</span> — {E(j)}</div>')
    sec(6,'Only one sentence in each group is grammatically correct. Choose it.',3)
    for i,(o,w) in enumerate(e['gram'],1): mc(i,'',o,w,f"{k}g{i-1}",True)
    sec(7,E(e['verbh']),5)
    for i,(q,a,w) in enumerate(e['verb'],1): P.append(f'<div class="q"><b class="n">{i}.</b> {blank(q)}</div>'); A.append(f'<div class="a"><b>{i}.</b> <span class="k">{E(" / ".join(a))}</span> — {t(w,"span","w")}</div>')
    sec(8,'Write 150–180 words.',8); P.append(f'<div class="q">{E(e["write"][0])}</div>'+lines(14))
    A.append('<div class="w">Marks: ideas and clear position (2) · examples and organization (2) · grammar (2) · vocabulary, spelling and punctuation (2)</div><div class="es"><b>Model essay</b>'+''.join(f'<p>{E(p)}</p>' for p in e['write'][1])+'</div>')
    sec(9,'Story — The Lost World. Answer in complete sentences and use evidence from the story.','5 × 3 = 15')
    for i,(q,a) in enumerate(e['story'],1): P.append(f'<div class="q"><b class="n">{i}.</b> {E(q)}{lines(3)}</div>'); A.append(f'<div class="a"><b>{i}.</b> {E(a)}</div>')
    sec(10,'JRE — Justify, Reasoning & Evidence'.replace('&','&amp;'),5); P.append(f'<div class="q">{E(e["jre"][0])}{lines(5)}</div>'); A.append(f'<div class="a">{E(e["jre"][1])}</div>')
    f='<div class="ft">Practice exam written in the style of the Ministry’s assessments book. It is not an official Ministry paper, and the marks are for practice only.</div>'
    return ''.join(P)+f,''.join(A)+f
R=[paper(e) for e in EXAMS]
for i,name,ti in ((0,'Baccalaureate-Year-2-English-Model-Exams','Model Exams'),(1,'Baccalaureate-Year-2-English-Model-Exams-Answers','Model Exams – Answers')):
    h=f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Baccalaureate Year 2 English – {ti} – Mohamed Abdelkriem</title><style>{CSS}</style>'+''.join(f'<div class="ex">{r[i]}</div>' for r in R)
    p=f'/tmp/{name}.html';open(p,'w').write(h)
    subprocess.run(['google-chrome','--headless','--no-sandbox','--no-pdf-header-footer',f'--print-to-pdf={OUT}/{name}.pdf','file://'+p],check=True,capture_output=True)
