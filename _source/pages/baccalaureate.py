# تانية بكالوريا English — skills map (runs inside build.py and replaces the first version of baccalaureate.html)
# Built from the Ministry textbook (Part 1: Units 1–5, Part 2: Units 6–10). Topics are titles only for now.

BAC_CSS = """<style>
.skillnav{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:22px}
.skillnav a{text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-weight:600;color:var(--navy)}
.skillnav a:hover{border-color:var(--gold);color:var(--gold-2)}
.howto{background:#fbf1dc;border-radius:14px;padding:14px 18px;margin-bottom:26px}
.howto p{margin:0}
.skill{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);box-shadow:var(--shadow);padding:24px;margin-bottom:20px;scroll-margin-top:90px}
.skhead{display:flex;align-items:center;gap:16px;margin-bottom:14px}
.skhead h2{margin:0;font-family:Fraunces,serif}
.skhead p{margin:2px 0 0;color:var(--muted)}
.skhead .num{flex:none;width:44px;height:44px;border-radius:12px;background:var(--navy);color:var(--gold);display:grid;place-items:center;font-weight:800;font-size:1.2rem}
.skhead .count{margin-inline-start:auto;font-size:.85rem;color:var(--gold-2);background:#fbf1dc;border-radius:999px;padding:4px 12px;white-space:nowrap}
.topics{list-style:none;padding:0;margin:0 0 14px;display:grid;grid-template-columns:repeat(2,1fr);gap:8px}
.topics li{display:flex;justify-content:space-between;gap:12px;align-items:center;border:1px solid var(--line);border-radius:10px;padding:10px 14px;background:var(--paper);font-family:Inter,sans-serif}
.topics li.ready{padding:0}
.topics li.ready a{display:flex;justify-content:space-between;gap:12px;align-items:center;width:100%;padding:10px 14px;text-decoration:none;color:var(--navy)}
.topics li.ready{border-color:var(--gold);background:#fffaf0}
.topics li.ready:hover{box-shadow:0 2px 8px rgba(0,0,0,.08)}
.topics li.ready .tt::after{content:' ← الشرح';color:var(--gold-2);font-weight:700;font-size:.85rem;font-family:Cairo,sans-serif}
.topics .u{flex:none;font-size:.78rem;color:var(--muted);background:#fff;border:1px solid var(--line);border-radius:999px;padding:2px 8px}
.official ul{margin:6px 0;padding-right:20px}
.official a{color:var(--navy);font-weight:600}
.unit .sec{margin:12px 0 4px}
.unit ul{margin:0 0 6px;padding-left:20px;color:var(--muted)}
.unit .rv{color:#a3342b;font-weight:600;margin:8px 0 0}
.ltiles{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ltiles a,.ltiles .soonl{display:flex;flex-direction:column;justify-content:center;min-height:96px;height:100%;box-sizing:border-box;border:2px solid #e6e0d4;border-radius:16px;padding:14px 16px;background:#fff;text-decoration:none;color:var(--navy);font-family:Inter,sans-serif;transition:transform .15s,border-color .15s}
.ltiles a:hover{transform:translateY(-2px);border-color:var(--gold)}
.ltiles .ln{display:block;color:#7f5c1c;font-weight:700;font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;margin-bottom:.3rem}
.ltiles b{font-size:1.05rem;line-height:1.3}
.ltiles .soonl{opacity:.6}.ltiles .soonl i{font-style:normal;font-size:.8rem;color:var(--muted);margin-top:4px;font-family:Cairo,sans-serif}
@media (max-width:760px){.topics{grid-template-columns:1fr}.skhead{flex-wrap:wrap}.ltiles{grid-template-columns:repeat(2,1fr);gap:10px}.ltiles a{min-height:88px;padding:12px}.ltiles b{font-size:.95rem}}
</style>"""

BAC_SKILLS = [
 ("grammar", "Grammar", "القواعد اللي في الكتابين، بترتيب الوحدات.", [
  ("Participial Phrases (-ing / -ed)", "U1"), ("Relative Clauses (who, which, that)", "U1"),
  ("Conditionals (If… will / would / would have) + hedging", "U1"),
  ("Gerunds and Infinitives", "U2"), ("Narrative Tenses", "U2"),
  ("Prepositional Phrases of Place and Time", "U3"), ("Concession Clauses", "U3"), ("The Passive Voice for Formal Reporting", "U3"),
  ("The Present Perfect (since, for, just, already, yet, ever, never)", "U4"), ("Fronting for Emphasis", "U4"),
  ("Cause-and-Effect Structures", "U5"), ("Modal Verbs (could, should, may, must)", "U5"), ("Adverbials of Degree and Frequency", "U5"),
  ("Reported Speech", "U6"), ("Used to / Would (Past Habits)", "U7"), ("The Present Continuous", "U8"),
  ("Linking Words and Logical Connectors", "U4 · U8"),
  ("The Causative: have / get something done", "U9"), ("So… that / Such… that", "U9"),
  ("Stative Verbs vs Action Verbs", "U10"), ("Quantifiers (too much / too many, a large amount of, few / little)", "U10"),
 ]),
 ("language", "Vocabulary &amp; Language", "كلمات كل Unit، والـ Language اللي بيتقيّم عليها الطالب في القراية والكتابة.", [
  ("Well-being and Mental Health", "U1"), ("Leisure, Screen Time, Arts and Sport", "U2"), ("History, Heritage and Museums", "U3"),
  ("Brands, Food Waste and Sales Culture", "U4"), ("Climate Change and Renewable Energy", "U5"), ("Global Responsibility and Advocacy", "U6"),
  ("Passion, Hobbies and Community", "U7"), ("Vocational Education and Careers", "U8"), ("Belonging and Inclusion", "U9"),
  ("Hidden Costs and Fast Fashion", "U10"),
  ("Persuasive and Biased Language: intensifiers, rhetorical questions, absolute language", "U1"),
  ("Hedging and Neutral Language", "U1"), ("Tone, Evaluative Language and Selective Framing", "U3 · U6 · U9"),
  ("Concession Language", "U3 · U6 · U7"), ("Media Literacy: fact, opinion, bias and greenwashing", "U1 · U3 · U10"),
 ]),
 ("reading", "Reading", "مهارات القراية وأنواع النصوص اللي في الكتابين.", [
  ("Reading for Gist and Key Detail", "All units"), ("True / False / Not Given with justification", "All units"),
  ("Fact, Opinion and Biased Claims", "U1 · U2 · U4"), ("Identifying Bias in Media Texts", "U1"),
  ("Rhetorical Devices and Their Effects", "U1"), ("The Writer's Viewpoint and Tone", "U3 · U6"),
  ("Main Argument and Supporting Points", "U1 · U4"), ("Cause and Effect in Informational Texts", "U4 · U5"),
  ("Text Types: reports, articles, opinion articles, narratives and profiles", "All units"),
  ("Vocabulary in Context", "All units"), ("Evaluating the Reliability of Online Content", "U3 · U6 · U7 · U9"),
 ]),
 ("listening", "Listening", "أنواع التسجيلات والمهارات المطلوبة.", [
  ("Broadcasts, Podcasts, Radio Programmes and Media Reports", "All units"),
  ("Listening for Main Ideas and Specific Information", "U2 · U4 · U5"),
  ("Stated vs Unstated Information", "U3 · U6 · U7 · U8 · U9 · U10"),
  ("The Speaker's Perspective", "U1 · U5"), ("Technical Terms in Context", "U1 · U5"),
 ]),
 ("speaking", "Speaking", "كل مهام الـ Speaking والـ Presentations.", [
  ("Giving and Justifying an Opinion (JRE)", "All units"), ("Acknowledging an Opposing Viewpoint", "U2 · U3 · U6–U10"),
  ("Structured Presentations (3–5 minutes)", "U3 · U4 · U6–U10"), ("Pair and Group Discussions", "All units"),
  ("Debates", "U4 · U5 · U10"), ("Role-plays and Pitches", "U8 · U10"), ("Reporting Other People's Views", "U5 · U6"),
 ]),
 ("writing", "Writing", "كل أنواع الـ Writing اللي في الكتابين — أغلبها 150–180 كلمة.", [
  ("The JRE Analytical Paragraph", "U1"), ("Reflective Writing", "U1"), ("Opinion Paragraph", "U2 · U4"),
  ("Diary Entry", "U2 · U10"), ("Discursive Paragraph", "U3"), ("Opinion Article", "U4"), ("Review", "U4"),
  ("Argumentative Paragraph", "U5"), ("Informational Leaflet", "U5"), ("Formal Email", "U6"), ("Persuasive Email", "U6"),
  ("Proposal", "U7"), ("Discursive Essay", "U7 · U9 · U10"), ("Blog Post", "U8"), ("Recommendation Report", "U8"),
  ("Personal Development Plan", "U8"), ("Personal Narrative", "U9"), ("Problem-Solution Paragraph", "U10"),
 ]),
 ("literature", "Literature", "القصة المقررة والنصوص الأدبية اللي في الوحدات.", [
  ("The Lost World — the set novel", "Novel"),
  ("The Lost World · Chapter 1: A Dream of Adventure", "Novel"),
  ("The Lost World · Chapter 2: Professor Challenger's Secret", "Novel"),
  ("The Lost World · Chapter 3: The Expedition Is Chosen", "Novel"),
  ("The Lost World · Chapter 4: Into the Unknown", "Novel"),
  ("The Lost World · Chapter 5: Trapped in the Lost World", "Novel"),
  ("The Lost World · Chapter 6: Malone's Night Adventure", "Novel"),
  ("The Lost World · Chapter 7: Prisoners of the Ape-Men", "Novel"),
  ("The Lost World · Chapter 8: The Battle for the Plateau", "Novel"),
  ("The Lost World · Chapter 9: The Hidden Way Home", "Novel"),
  ("The Lost World · Chapter 10: Proof Before the World", "Novel"), ("Literary Extract: “Not Exactly a Relaxing Day”", "U2"),
  ("Narrative Techniques: simile, contrast and personal voice", "U2"), ("Mood, Tone and the Narrator's Shifting Feelings", "U2"),
  ("Characters, Themes and Key Events", "Novel"),
 ]),
]

BAC_UNITS = [
 ("الكتاب الأول", [
  (1, "Living Well in a Complex World", "Well-being", ("Social Reflection", ["Social Media and Self-Image", "Exploring Modern Lifestyles"]), ("Shared Responsibility", ["Whose Responsibility Is It?", "Understanding Mental Health"]), None),
  (2, "Leisure Time", "Experiences", ("Leisure in a Digital World", ["Screen Time and Young People", "Creative Arts as Leisure Activities"]), ("Lifelong Activity", ["Sport and Physical Activity as Leisure", "Not Exactly a Relaxing Day"]), "A"),
  (3, "Echoes of the Past", "Identity", ("Historical Landscape", ["Sites of Memory", "The Museum as a Storyteller"]), ("Documenting History", ["The Viral Past", "Social Media and Historical Events"]), None),
  (4, "The Power of Choice", "Consumption and Choice", ("Food Awareness", ["Food Waste", "Beyond the Brand"]), ("Online Consumption", ["Digital Consumption", "Black Friday and Sales Culture"]), "B"),
  (5, "The Greenhouse Effect", "Sharing the Planet", ("Climate Change", ["The Climate Crisis", "Renewable Energy – Powering a Sustainable Future"]), ("Egypt's Green Change Makers", ["Greening Projects in Egypt", "Individual and Collective Actions"]), None),
 ]),
 ("الكتاب التاني", [
  (6, "The Space We Share", "A World for All", ("Global Responsibility", ["A World We Borrow", "When Needs Compete"]), ("Speaking Up for Others", ["Voices for the Voiceless", "Global Citizens, Local Actions"]), "C"),
  (7, "Discovering Your Passion", "Passion &amp; Purpose", ("Where Passion Begins", ["From Hobby to Opportunity", "Building a Community Around Your Passion"]), ("What Passion Leaves Behind", ["Leaving Your Mark", "Time Well Spent: Balancing Passion and Priorities"]), None),
  (8, "Pathways to Progress", "Identity Across Time", ("Bridging Skills and Future Careers", ["Vocational Education in Egypt", "International Vocational Voices Online"]), ("Building Future Professionals", ["The Egyptian-Japanese Schools (EJS)", "The Skills Employers Really Want"]), "D"),
  (9, "Circles of Belonging", "Belonging &amp; Well-being", ("A Sense of Belonging", ["Finding My Place", "Relationships That Help Us Grow"]), ("Inclusion and Community Action", ["No One Left Out", "Community That Cares"]), None),
  (10, "Behind the Buy", "Invisible Consumption", ("What We Don't See", ["Hidden Cost of a Click", "Chasing Validation"]), ("The Price We Don't Count", ["True Price of Fast Fashion", "Rethinking What We Buy: A Community Response"]), "E"),
 ]),
]

_BAC_AR = {"grammar": "القواعد", "language": "الكلمات واللغة", "reading": "القراءة", "listening": "الاستماع", "speaking": "الكلام", "writing": "الكتابة", "literature": "الأدب والقصة"}
def _skill_nav():
    t = "".join(f'<a class="stile" href="#{k}" data-s="{k}"><b dir="ltr">{t}</b><span class="sar">{_BAC_AR.get(k, "")}</span><span dir="ltr">{len(tp)} topics</span></a>' for k, t, _, tp in BAC_SKILLS)
    return ('<style>.stiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin:.4rem 0 1.4rem}'
            '.stile{display:flex;flex-direction:column;justify-content:center;min-height:120px;background:var(--card);border:2px solid var(--line);border-radius:18px;padding:16px 18px;text-decoration:none;color:var(--navy);box-shadow:var(--shadow);transition:transform .15s,border-color .15s}'
            '.stile:hover{transform:translateY(-2px);border-color:var(--gold)}.stile.on{border-color:var(--gold);background:#fbf1dc}'
            '.stile b{font-family:Fraunces,serif;font-size:1.35rem;text-align:right}.stile span[dir]{text-align:right}.stile .sar{font-weight:800;font-size:1.05rem;margin-top:2px}.stile span[dir]{color:#7f5c1c;font-weight:700;font-size:.85rem;margin-top:6px}</style>'
            '<style>.zban{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;background:var(--navy);color:#fff;border-radius:18px;padding:20px 24px;margin:0 0 26px;text-decoration:none}.zban b{display:block;font-size:1.3rem;color:#fff}.zban span{color:#dfe5f0}.zban i{font-style:normal;font-weight:800;background:var(--gold);color:var(--navy);border-radius:999px;padding:9px 18px;white-space:nowrap}</style>'
            '<a class="zban" href="bac-assessments.html"><div><b>جديد: التقييمات ونماذج الامتحانات</b><span>كتاب التقييمات الرسمي (88 صفحة) و5 نماذج امتحانات بالإجابات</span></div><i>ادخل القسم ←</i></a><p style="margin:-12px 0 24px"><a href="#downloads" style="font-weight:700;color:var(--navy)">↓ حمّل الكتب والقصة والتقييمات والنماذج PDF</a></p>'
            '<h2 style="margin:0 0 .3rem">اختار المهارة:</h2><div class="stiles">' + t + '</div><p id="sall" hidden><a href="#">← كل المهارات</a></p>')
_BAC_JS = """<script>(function(){var t=document.querySelectorAll('.stile'),b=document.querySelectorAll('section.skill'),a=document.getElementById('sall');
function show(){var h=location.hash.slice(1),ok=false;b.forEach(function(x){if(x.id===h)ok=true});b.forEach(function(x){x.hidden=x.id!==h});
t.forEach(function(x){x.classList.toggle('on',x.dataset.s===h)});if(a)a.hidden=!ok;if(ok){var e=document.getElementById(h);if(e)e.scrollIntoView({behavior:'smooth',block:'start'})}}
window.addEventListener('hashchange',show);show();})();</script>"""

import json as _bacj, os as _baco
_BAC_DIR = _baco.path.join(_baco.path.dirname(PAGES_DIR), "british", "bac")
_BAC_SLUG = {}
try:
    for _s, _v in _bacj.load(open(_baco.path.join(_BAC_DIR, "TOPICS.json"), encoding="utf-8")).items():
        if _baco.path.exists(_baco.path.join(_BAC_DIR, _s + ".json")) and not (_baco.environ.get("BRITISH_SKIP") and __import__("re").search(_baco.environ["BRITISH_SKIP"], _s)):
            _BAC_SLUG[(_v["skill"], _v["title"])] = _s
except FileNotFoundError:
    pass

import re as _bacre
def _short(t):
    t = t.replace("The Lost World · ", "")
    if t.startswith("The Lost World — "): t = "The Lost World"
    t = _bacre.split(r"\s+\(|:\s+(?!A |Pro|The |Into|Trap|Mal|Pris|Bat|Proof)| — | \+ | with justification", t)[0] if not t.startswith("Chapter") and not t.startswith("Literary") else t
    if t.startswith("Literary Extract"): t = "Literary Extract"
    return t.strip()

def _topic_li(key, t, u, n):
    s = _BAC_SLUG.get((key, t.replace("&amp;", "&")))
    inner = f'<small class="ln">Lesson {n}</small><b>{_short(t)}</b>'
    return f'<li><a href="{s}.html">{inner}</a></li>' if s else f'<li><span class="soonl">{inner}<i>قريبًا</i></span></li>'

def _skills():
    out = ""
    for i, (key, title, sub, topics) in enumerate(BAC_SKILLS, 1):
        items = "".join(_topic_li(key, t, u, n) for n, (t, u) in enumerate(topics, 1))
        out += f'''<section id="{key}" class="skill"><div class="skhead"><span class="num">{i}</span><div><h2 dir="ltr">{title}</h2><p>{sub}</p></div><span class="count" dir="ltr">{len(topics)} lessons</span></div>
<ul class="ltiles" dir="ltr">{items}</ul></section>'''
    return out

def _units():
    out = ""
    for book, units in BAC_UNITS:
        out += f'<h3 class="bk">{book}</h3><div class="grid2">'
        for n, name, concept, a, b, review in units:
            sec = "".join(f'<p class="sec" dir="ltr"><b>Section {s}: {t}</b></p><ul dir="ltr">' + "".join(f"<li>{l}</li>" for l in ls) + "</ul>" for s, (t, ls) in zip("AB", (a, b)))
            rv = f'<p class="rv" dir="ltr">+ Consolidation Review {review}</p>' if review else ""
            out += f'<details class="unit"><summary><b dir="ltr">Unit {n} · {name}</b><span dir="ltr">Concept: {concept}</span></summary>{sec}{rv}</details>'
        out += '</div>'
    return out

bac2 = BAC_CSS + '''<section class="phead"><div class="wrap"><p class="kicker">القسم التاني</p><h1>تانية بكالوريا مصرية English</h1>
<p class="lead">المنهج كتابين فيهم 10 Units، وكل Unit فيها Section A وSection B وأربع دروس. قسّمنا لك المنهج كله على 7 مهارات، وكل مهارة فيها التوبكس اللي محتاج تذاكرها.</p></div></section>''' + f'''
<section class="block"><div class="wrap">
{_skill_nav()}
<div class="howto"><p><b>إزاي تذاكر:</b> اختار المهارة، وبعدين ادخل على الدروس بالترتيب: Lesson 1 ثم Lesson 2 وهكذا. جوه كل درس هتلاقي الشرح بالعربي والإنجليزي والتدريبات.</p></div>
<div class="howto dlbox" id="downloads"><style>.dlbox h3{{margin:14px 0 8px;font-size:1.05rem;color:var(--navy)}}.dlbox ul{{list-style:none;margin:0;padding:0;display:grid;gap:8px}}.dlbox li{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 16px}}.dlbox li b{{display:block;color:var(--navy)}}.dlbox li span{{display:block;color:var(--muted);font-size:.9rem;text-align:right}}.dlbox li p{{display:flex;gap:10px;align-items:center}}.dlbox li a{{font-weight:700;color:var(--navy)}}.dlbox li a.dl{{background:var(--navy);color:#fff;border-radius:999px;padding:8px 18px;text-decoration:none}}</style>
<p><b>حمّل كل ملفات تانية بكالوريا English</b></p>
<h3>كتب الوزارة الرسمية</h3>
<ul>
<li><div><b>كتاب الطالب – الجزء الأول</b><span dir="ltr">English Student’s Book · Part 1 (Units 1–5) · 34 MB</span></div><p><a class="dl" href="https://drive.google.com/uc?export=download&amp;id=18GwAkrjUJ5rz5dVLekNlJwJyWoayZjZt">تحميل PDF</a><a href="https://egyptianbaccalaureate.blob.core.windows.net/egyptianbaccalaureate/Eng-L1-EB-Part1.pdf" target="_blank" rel="noopener">اقراه أونلاين</a></p></li>
<li><div><b>كتاب الطالب – الجزء التاني</b><span dir="ltr">English Student’s Book · Part 2 (Units 6–10) · 32 MB</span></div><p><a class="dl" href="https://drive.google.com/uc?export=download&amp;id=1Jaw_57JFPfGEExiwoj4vLku0D2zh-Wy_">تحميل PDF</a><a href="https://egyptianbaccalaureate.blob.core.windows.net/egyptianbaccalaureate/Eng-L1-EB-Part2.pdf" target="_blank" rel="noopener">اقراه أونلاين</a></p></li>
<li><div><b>القصة</b><span dir="ltr">The Lost World · Adapted for Grade 11 · 3 MB</span></div><p><a class="dl" href="https://drive.google.com/uc?export=download&amp;id=1-8_egt24hVS4djC2phQSIUZA6XuDvIB3">تحميل PDF</a><a href="https://egyptianbaccalaureate.blob.core.windows.net/egyptianbaccalaureate/Story-En-EB-L1.pdf" target="_blank" rel="noopener">اقراه أونلاين</a></p></li>
<li><div><b>كتاب التقييمات – الجزء الأول</b><span dir="ltr">Performance Tasks and Assessments · Part 1 · 3 MB</span></div><p><a class="dl" href="https://drive.google.com/uc?export=download&amp;id=1Cg5tWLgplT7c2t9oQmVrLHLDFA_jGeD-">تحميل PDF</a><a href="bac-assessments.html#book">اقراه أونلاين</a></p></li>
</ul>
<h3>نماذج امتحانات من تأليفنا (مش من الوزارة)</h3>
<ul>
<li><div><b>5 نماذج امتحانات</b><span dir="ltr">Model Exams 1–5 · 0.5 MB</span></div><p><a class="dl" href="files/Baccalaureate-Year-2-English-Model-Exams.pdf" download>تحميل PDF</a><a href="bac-assessments.html#exams">اقراه أونلاين</a></p></li>
<li><div><b>إجابات النماذج</b><span dir="ltr">Model Exams 1–5 · Answers · 0.4 MB</span></div><p><a class="dl" href="files/Baccalaureate-Year-2-English-Model-Exams-Answers.pdf" download>تحميل PDF</a><a href="bac-assessments.html#exams">اقراه أونلاين</a></p></li>
</ul>
<p style="margin-top:14px">كتب الوزارة ملك وزارة التربية والتعليم والتعليم الفني، ومتاحة على موقعها الرسمي.</p>
<p>أسئلة التدريب في الدروس معمولة بنفس شكل أسئلة الـ Consolidation Reviews اللي في كتاب الوزارة.</p></div>
{_skills()}
</div></section>{_BAC_JS}

<section class="block alt"><div class="wrap">
<h2>خريطة الكتابين</h2><p class="sub">كل Unit ودروسها زي ما هي في كتاب الوزارة.</p>
{_units()}
<p class="note">كل Unit بتعتمد على طريقة JRE: Justify – Reason – Evidence (+ Reflect and Act).</p>
</div></section>

<section class="block"><div class="wrap split"><div><h2>فيديوهات تانية بكالوريا</h2><p>المنهج، نصايح الامتحان، وشرح الدروس على قناة اليوتيوب.</p></div>{yt(PL["bac"],"تانية بكالوريا English")}</div></section>'''

page("baccalaureate.html", "تانية بكالوريا English — المنهج متقسم على 7 مهارات | Abdelkriem Academy",
     "منهج English تانية بكالوريا مصرية متقسم على 7 مهارات: Grammar وVocabulary وReading وListening وSpeaking وWriting وLiterature، مع خريطة الـ 10 Units.",
     bac2, "egyptian-baccalaureate.html", rtl=True)
