# تانية بكالوريا English — «التقييمات ونماذج الامتحانات»: standalone section (hub + 5 interactive model exams).
# Runs inside build.py after british_courses.py (uses its helpers) and before zz_social.py. Content: british/bac_exams/exams.py
# PDFs: british/bac_exams/make_pdf.py  ->  files/Baccalaureate-Year-2-English-Model-Exams*.pdf
import random as _zr
_zx = {}
exec(open(_bo.path.join(_BR_ROOT, "bac_exams", "exams.py"), encoding="utf-8").read(), _zx)
_ZE, _ZM = _zx["EXAMS"], _zx["MARKS"]
_ZBOOK = "https://egyptianbaccalaureate.blob.core.windows.net/egyptianbaccalaureate/EB-Assessments/Eng-L1-EB-Assessments-1.pdf"
_ZDRIVE = "1Cg5tWLgplT7c2t9oQmVrLHLDFA_jGeD-"

def _zmc(q, opts, why, skill, seed, slot):
    # first option is the key; put it at a spread position (slot) and shuffle the rest deterministically
    r = _zr.Random(seed); o = list(opts[1:]); r.shuffle(o); o.insert(slot, opts[0])
    if _bre.search("[\u0600-\u06ff]", why): why = "\u200f" + why  # Arabic explanation: always right-to-left
    return {"q": q, "c": o, "a": slot, "e": why, "s": skill}

def _zslots(n, seed):
    r = _zr.Random(seed); o = []
    while len(o) < n:
        b = [0, 1, 2, 3]; r.shuffle(b); o += b
    return o[:n]

def zexam(e):
    k = f"bacx{e['n']}"; sl = _zslots(11, k); it = iter(sl)
    A = [_zmc("Choose the correct translation:\n" + q, o, w, "Translation", f"{k}t{i}", next(it)) for i, (q, o, w) in enumerate(e["tr"])]
    A += [_zmc(q, o, w, "Vocabulary & critical thinking", f"{k}m{i}", next(it)) for i, (q, o, w) in enumerate(e["mcq"])]
    B = [{"t": "text", "p": e["text"], "q": "Find the word or phrase in the text that means: " + q, "ans": a, "e": "In the text: " + a[0], "s": "Vocabulary in context", "m": 1} for q, a in e["find"]]
    B += [{"t": "text", "q": "Write the correct form of the word in brackets: " + q, "ans": a, "e": w, "s": "Word formation", "m": 1, "loose": False} for q, a, w in e["form"]]
    B += [{"t": "open", "p": p, "q": "Statement: " + s + "\nTrue or False? Justify your answer with evidence.", "ms": f"{v} (1 mark). Justification (1 mark): {j}", "s": "True / False + justification", "m": _ZM["tf"]} for p, s, v, j in e["tf"]]
    C = [_zmc("Only one sentence is grammatically correct. Choose it.", o, w, "Grammar", f"{k}g{i}", next(it)) for i, (o, w) in enumerate(e["gram"])]
    C += [{"t": "text", "q": e["verbh"] + "\n" + q, "ans": a, "e": w, "s": "Verb forms", "m": 1, "loose": False} for q, a, w in e["verb"]]
    D = [{"t": "open", "q": q, "ms": "Model answer: " + a, "s": "Story", "m": _ZM["story"]} for q, a in e["story"]]
    D += [{"t": "open", "q": "JRE — Justify, Reasoning & Evidence\n" + e["jre"][0], "ms": "Model answer: " + e["jre"][1], "s": "JRE", "m": _ZM["jre"]}]
    F = [{"t": "open", "q": "Write 150–180 words.\n" + e["write"][0], "ms": "Check: ideas and clear position (2) · examples and organization (2) · grammar (2) · vocabulary, spelling and punctuation (2).\n\nModel essay:\n" + "\n\n".join(e["write"][1]), "s": "Writing", "m": _ZM["write"]}]
    return [{"name": n, "minutes": 0, "questions": q} for n, q in (("Part 1 · Translation & Vocabulary", A), ("Part 2 · Text & Word Forms", B), ("Part 3 · Grammar", C), ("Part 4 · The Lost World", D), ("Part 5 · Writing", F))]

_ZCSS = _BR_CSS + """<style>
.zx .ptest,.zx .pt-stage{direction:ltr;text-align:left;font-family:Inter,Cairo,sans-serif}
.zx .pt-qt,.zx .pt-c div,.zx .pt-pass,.zx .pt-rev li,.zx .pt-rev p{unicode-bidi:plaintext;text-align:start}
.zx .ptest ul,.zx .ptest ol{padding-right:0;padding-left:1.3rem}
.zx .viewer{border:2px solid #e6e0d4;border-radius:16px;overflow:hidden;background:#fff;margin:1rem 0}
.zx .viewer iframe{display:block;width:100%;height:78vh;min-height:460px;border:0}
.zx .zbtn{display:flex;flex-wrap:wrap;gap:10px;margin:1rem 0}
.zx .btn.alt{background:#fff;color:#0f1b33;border:2px solid #d4a24c}
.zx .stile b,.zx .stile span{text-align:right}
.zx .stile .en{direction:ltr;text-align:right;font-family:Inter,sans-serif}
.zx td:last-child{white-space:nowrap}
</style>"""
_ZENG = _beng(False).replace("not an official Cambridge, College Board or ACT score", "not an official Ministry of Education score")
assert "not an official Ministry" in _ZENG
_ZCR = '<p class="crumb"><a href="egyptian-baccalaureate.html">البكالوريا المصرية</a> › <a href="baccalaureate.html">تانية بكالوريا English</a>'
_ZHUB = "bac-assessments.html"
_ZPDF = [("files/Baccalaureate-Year-2-English-Model-Exams.pdf", "نزّل النماذج الخمسة PDF"), ("files/Baccalaureate-Year-2-English-Model-Exams-Answers.pdf", "نزّل نماذج الإجابة PDF")]
_ZMAP = [("Unit 1: Living Well in a Complex World", "3 – 12"), ("Story · Chapter 1", "13 – 16"), ("Unit 2: Leisure Time", "17 – 26"), ("Story · Chapter 2", "27 – 30"),
         ("**Review 1 (Units 1 & 2)**", "31 – 35"), ("Unit 3: Echoes of the Past", "36 – 45"), ("Story · Chapter 3", "46 – 49"), ("Unit 4: The Power of Choice", "50 – 60"),
         ("Story · Chapter 4", "61 – 64"), ("**Review 2 (Units 3 & 4)**", "65 – 68"), ("Unit 5: The Greenhouse Effect", "69 – 78"), ("Story · Chapter 5", "79 – 82"), ("**Final Review (Units 1–5)**", "83 – 87")]
_ztiles = "".join(f'<a class="stile" href="bac-model-exam-{e["n"]}.html"><b class="en">{_bE(e["title"])}</b><span>{_bE(e["ar"])}</span><span class="en">36 questions · 60 marks</span></a>' for e in _ZE)
_zmaprows = "".join(f'<tr><td dir="ltr" style="text-align:left">{_bE(a)}</td><td dir="ltr">{b}</td></tr>' for a, b in _ZMAP)
_zb = _ZCSS + pagehead("تانية بكالوريا English", "التقييمات ونماذج الامتحانات", "كتاب التقييمات الرسمي بتاع الوزارة (88 صفحة)، ومعاه 5 نماذج امتحانات كاملة بالإجابات على نفس أسلوبه.") + f'''
<section class="block"><div class="wrap"><div class="bc zx" dir="rtl" lang="ar">
{_ZCR}</p>
<div class="stiles"><a class="stile" href="#book"><b>كتاب التقييمات</b><span>الكتاب الرسمي من الوزارة · 88 صفحة</span></a><a class="stile" href="#exams"><b>نماذج الامتحانات</b><span>5 نماذج تتحل أونلاين أو تتطبع</span></a></div>
<h2 id="book">1. كتاب التقييمات (الجزء الأول)</h2>
<p>ده كتاب <b dir="ltr">Performance Tasks and Assessments – Part 1</b> اللي نازل على موقع الوزارة لتانية بكالوريا. بيغطي الوحدات من 1 لـ 5 والفصول من 1 لـ 5 من <b dir="ltr">The Lost World</b>.</p>
<div class="zbtn"><a class="btn" href="{_ZBOOK}" target="_blank" rel="noopener">افتح الكتاب من موقع الوزارة</a><a class="btn alt" href="https://drive.google.com/uc?export=download&amp;id={_ZDRIVE}">حمّل الكتاب PDF</a><a class="btn alt" href="baccalaureate.html#downloads">حمّل باقي الكتب والقصة</a></div>
<div class="viewer"><iframe src="https://drive.google.com/file/d/{_ZDRIVE}/preview" title="كتاب التقييمات - تانية بكالوريا English" loading="lazy" allow="fullscreen"></iframe></div>
<h2>إيه اللي في كل صفحة؟</h2>
<div class="tw"><table><thead><tr><th>الجزء</th><th>الصفحات</th></tr></thead><tbody>{_zmaprows}</tbody></table></div>
<div class="bx tip"><b class="t">تذاكر من الكتاب إزاي؟</b><ul><li>خلّص درس الوحدة، وبعدها حل صفحات الوحدة دي في الكتاب.</li><li>بعد كل وحدتين حل الـ Review من غير ما تبص في الكتاب، وبعدها حل النموذج اللي عليهم من تحت.</li><li>في أسئلة <b dir="ltr">True / False</b> لازم تكتب الدليل من النص، مش كلمة صح أو غلط بس.</li></ul></div>
<h2 id="exams">2. نماذج الامتحانات (5 نماذج بالإجابات)</h2>
<p>كل نموذج فيه نفس أنواع أسئلة الـ Final Review: ترجمة، واختيار من متعدد، وكلمات من النص، وتصريف كلمات، و<span dir="ltr">True / False</span> بالدليل، وجرامر، وأسئلة على القصة، وسؤال <span dir="ltr">JRE</span>، ومقال.</p>
<div class="stiles">{_ztiles}</div>
<div class="zbtn">{"".join(f'<a class="btn{" alt" if i else ""}" href="{h}" target="_blank" rel="noopener">{t}</a>' for i, (h, t) in enumerate(_ZPDF))}</div>
<div class="bx exam"><b class="t">مهم تعرف</b><ul><li>النماذج دي <b>من تأليفنا</b> للتدريب على أسلوب كتاب التقييمات، ومش صادرة من الوزارة.</li><li>لحد 28 ديسمبر 2026 مالقيناش نماذج استرشادية رسمية لإنجليزي تانية بكالوريا على موقع الوزارة. توزيع الدرجات هنا للتدريب بس.</li></ul></div>
</div></div></section>'''
page(_ZHUB, "تقييمات ونماذج امتحانات تانية بكالوريا English بالإجابات | Abdelkriem Academy", "كتاب التقييمات الرسمي لتانية بكالوريا English (88 صفحة) و5 نماذج امتحانات بالإجابات على نفس الأسلوب، أونلاين وPDF.", _zb, "egyptian-baccalaureate.html", rtl=True)
EXTRA_PAGES.append(_ZHUB)
for _i, _e in enumerate(_ZE):
    _T = {"type": "test", "id": f"bac-model-exam-{_e['n']}", "title": f"{_e['title']} · {_e['scope']}", "timed": False,
          "intro": "Answer every part, then finish the test to see your result and the model answers. You mark the written answers yourself.", "sections": zexam(_e)}
    _p, _n = (_ZE[_i-1] if _i else None), (_ZE[_i+1] if _i + 1 < len(_ZE) else None)
    _nav = '<nav class="pnav" aria-label="Pages">' + (f'<a href="bac-model-exam-{_p["n"]}.html"><small>→ النموذج اللي فات</small><span dir="ltr">{_bE(_p["title"])}</span></a>' if _p else "") + (f'<a href="bac-model-exam-{_n["n"]}.html" style="text-align:end;margin-inline-start:auto"><small>النموذج اللي بعده ←</small><span dir="ltr">{_bE(_n["title"])}</span></a>' if _n else f'<a href="{_ZHUB}" style="text-align:end;margin-inline-start:auto"><small>خلصت!</small>كل النماذج</a>') + "</nav>"
    _b = _ZCSS + pagehead("تانية بكالوريا English · نماذج الامتحانات", f'<span dir="ltr">{_bE(_e["title"])}</span>', f'{_bE(_e["ar"])} · 36 سؤال من 60 درجة، بالإجابات النموذجية.') + f'''
<section class="block"><div class="wrap"><div class="bc zx" dir="rtl" lang="ar">
{_ZCR} › <a href="{_ZHUB}">التقييمات ونماذج الامتحانات</a></p>
<div class="bx tip"><b class="t">قبل ما تبدأ</b><ul><li>النموذج ده على: <b dir="ltr">{_bE(_e["scope"])}</b></li><li>الاختيارات والكلمات بتتصحح لوحدها. الأسئلة المقالية بتكتبها، وفي الآخر تقارنها بالإجابة النموذجية وتدي نفسك الدرجة.</li><li>النموذج من تأليفنا للتدريب، ومش امتحان رسمي من الوزارة.</li></ul></div>
{_bblock(_T)}
<div class="zbtn">{"".join(f'<a class="btn alt" href="{h}" target="_blank" rel="noopener">{t}</a>' for h, t in _ZPDF)}</div>
{_nav}</div></div></section>''' + _ZENG
    page(f"bac-model-exam-{_e['n']}.html", f"{_e['title']} — نموذج امتحان تانية بكالوريا English بالإجابات | Abdelkriem Academy", f"نموذج امتحان إنجليزي تانية بكالوريا {_e['ar']} بالإجابات النموذجية: {_e['scope']}.", _b, "egyptian-baccalaureate.html", rtl=True)
    EXTRA_PAGES.append(f"bac-model-exam-{_e['n']}.html")
