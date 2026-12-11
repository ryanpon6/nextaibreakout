"""What's Your AI Level? quiz: /ai-level (indexable) plus 31 static result pages /ai-level/r/0..30.

Spec: /workspace/shared/cos/score-tools/qc/build-plan.FIXED1.md (Tool 1) with Ryan's Dec 10 decisions
(rank names, share text, no email capture). Everything is static HTML and vanilla JS. Answers never leave
the browser; the site's existing GA tag counts four anonymous events (start, finish with score, share, CTA).
Share cards are pre-made PNGs from brand/render_ai_level_cards.py (static/ai-level/cards/N.png).
"""
import json, os
import build as B
e = B.e; SITE = B.SITE; BRAND = B.BRAND

PATH = "/ai-level"
NAME = "What's Your AI Level?"
TITLE = "What's Your AI Level? Free 60-Second AI Quiz"          # 44 chars; "| NextAiBreakout" would push it past 60
DESC = ("Ten quick questions about how you actually use AI. Get your rank, from Rookie to Legend, plus one tip "
        "to level up. Free, no sign-up, answers stay in your browser.")
MODIFIED = "2026-12-10"   # sitemap lastmod only (machine-readable, never shown)
CONTRACTOR_URL = "https://theryanpon.com/ai-for-contractors"
HONEST = "Self-reported quiz, not a test. It shows how you use AI today."

# (low, high, name, one-line meaning). Bands are Ryan's Dec 10 pick (Option B ranks).
RANKS = [
    (0, 5, "Rookie", "You're just getting started. A couple of small habits will move you up fast."),
    (6, 10, "Prompter", "You use AI now and then, and you're learning to give it more to work with."),
    (11, 15, "Power User", "AI is part of your week, and you push back when it gets something wrong."),
    (16, 21, "Specialist", "You've set AI up for how you work: instructions, files and checks."),
    (22, 26, "Architect", "You build with AI: routines, tools and a go-to AI for each job."),
    (27, 30, "Legend", "AI runs real parts of your day, and you still check its work."),
]

def rank(score):
    for lo, hi, name, _ in RANKS:
        if lo <= score <= hi:
            return name
    raise ValueError(score)

def meaning(score):
    return next(m for lo, hi, _, m in RANKS if lo <= score <= hi)

# 10 scored questions. Answers are listed in point order: 0, 1, 2, 3.
# tip = the level-up tip shown when this is the lowest-scoring question; link = an existing NAB page (checked at build).
QUESTIONS = [
    {"q": "How often do you use AI?", "a": ["Never", "Weekly", "Daily", "All day, every day"],
     "tip": "Use AI once a day on one real task you'd normally do by hand. Daily use is how the habits stick.",
     "link": "/blog/elon-musk-give-grok-bot-your-hardest-jobs/", "label": "What people hand their bots"},
    {"q": "How do you start a chat?", "a": ["One line", "A few lines", "Context plus the goal", "Saved instructions or a project"],
     "tip": "Start with the goal, what done looks like, and anything it must not do. Three lines up front save a lot of retries.",
     "link": "/tips/goal-block-in-bot-profiles/", "label": "A goal block in each bot's profile"},
    {"q": "When it gets something wrong, what do you do?", "a": ["Give up", "Retry the same thing", "Explain what's off", "Give it examples"],
     "tip": "Don't resend the same prompt. Say exactly what's off, then paste one example of what good looks like.",
     "link": None, "label": None},
    {"q": "Do you check the facts it gives you?", "a": ["Never", "Sometimes", "When it matters", "Always, with sources"],
     "tip": "Ask for sources on anything that matters, then open at least one and check it says what the AI says.",
     "link": "/tips/quality-checker-before-it-reaches-you/", "label": "Quality Checker before it reaches you"},
    {"q": "Have you set custom instructions, memory or projects?", "a": ["No", "Tried it", "For a few things", "For everything"],
     "tip": "Set custom instructions once, so every chat starts with them. Say who you are, how you like answers, and the rules it should always follow.",
     "link": "/blog/make-your-ai-keep-your-rules/", "label": "Make your AI keep your rules"},
    {"q": "Have you used it on files, photos or screenshots?", "a": ["No", "Once", "Often", "It's routine"],
     "tip": "Next time you'd retype what's on a screen, a receipt or a document, send a screenshot or the file instead.",
     "link": None, "label": None},
    {"q": "Do you use voice, or talk to it on the go?", "a": ["No", "Tried it", "Weekly", "Daily"],
     "tip": "Try voice once: talk through a plan out loud, then ask it for a short summary of what you said.",
     "link": None, "label": None},
    {"q": "Have you automated anything, like a routine, scheduled task or bot?", "a": ["No", "Tried it", "One running", "Several running"],
     "tip": "Automate one small repeat job, like a morning summary. Start with something that only reads and reports back.",
     "link": "/blog/lauren-tan-automate-anything-grok-bot/", "label": "Lauren Tan's guide to automating with Grok Bot"},
    {"q": "Have you used more than one AI for different jobs?", "a": ["No", "Tried it", "Yes, on purpose", "I have a go-to for each"],
     "tip": "Give a second AI the same task and compare the answers. Keep whichever does each kind of job best.",
     "link": None, "label": None},
    {"q": "Have you built something with AI, like a site, tool or script?", "a": ["No", "Tried", "One", "Several live"],
     "tip": "Build one small thing, like a one-page site or a script that saves you a few clicks. Ask the AI to walk you through it step by step.",
     "link": "/tips/blabara-in-one-day/", "label": "We built Blabara in one day"},
]
# Unscored last step. Only "trade" changes the result (a link to the contractor page on theryanpon.com).
ABOUT_Q = {"q": "Last one, not scored: which fits you best?",
           "a": [["me", "I use AI for myself"], ["work", "I use it at work"], ["trade", "I run a trade business"], ["learn", "I'm a student or learning"]]}

def card_path(n): return f"{PATH}/cards/{n}.png"
def result_path(n): return f"{PATH}/r/{n}"
def share_text(n): return f"My AI rank: {rank(n)} ({n}/30). What's yours? 60-second quiz by {B.X_HANDLE}"
def card_alt(n): return f"{rank(n).upper()}, {n} / 30. My AI rank: {rank(n)}. What's yours? {B.X_HANDLE}, nextaibreakout.com/ai-level"

CSS = """<style>
.al{max-width:820px;padding-top:8px;padding-bottom:72px}
.al .lead{font-size:20px;line-height:1.5;margin:0 0 22px;max-width:640px}
.al-panel{background:var(--paper);border:var(--line);border-radius:22px;box-shadow:var(--shadow);padding:26px 24px;margin:0 0 28px}
.al-facts{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:0 0 22px}
.al-facts li{margin:0;padding:6px 14px;border:var(--line);border-radius:999px;background:var(--bg);font-weight:700;font-size:15px}
.al-honest{font-size:15px;color:var(--mut);margin:16px 0 0}
.al-prog{display:flex;justify-content:space-between;align-items:center;gap:12px;font-weight:700;font-size:15px;color:var(--mut);margin:0 0 10px}
.al-bar{height:12px;border:var(--line);border-radius:999px;background:var(--bg);overflow:hidden;margin:0 0 22px}
.al-bar i{display:block;height:100%;width:0;background:var(--blue);transition:width .2s}
.al-q{font-size:clamp(26px,4.6vw,38px);line-height:1.08;letter-spacing:-.03em;margin:0 0 20px;outline:none}
.al-opts{display:grid;gap:12px;margin:0 0 18px}
.al-opt{display:block;width:100%;text-align:left;min-height:56px;padding:14px 18px;border:var(--line);border-radius:16px;background:var(--paper);color:var(--ink);font:600 18px/1.3 var(--f);cursor:pointer;box-shadow:4px 4px 0 var(--ink);transition:transform .12s,box-shadow .12s}
.al-opt:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--ink)}
.al-opt[aria-pressed=true]{background:var(--sky)}
.al-link{background:none;border:0;padding:8px 0;min-height:44px;font:700 16px var(--f);color:var(--red-ink);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.al-rank{font-size:clamp(28px,7.4vw,84px);overflow-wrap:normal;word-break:keep-all;line-height:.95;letter-spacing:-.04em;margin:4px 0 6px;outline:none;text-transform:uppercase}
.al-score{font:800 clamp(26px,4vw,36px)/1 var(--fd);margin:0 0 14px}
.al-card{display:block;width:100%;height:auto;border:var(--line);border-radius:18px;box-shadow:var(--shadow);background:var(--bg);margin:22px 0 26px}
.al-tip{background:var(--bg);border:var(--line);border-radius:18px;padding:18px 20px;margin:0 0 22px}
.al-tip h3{font-size:24px;letter-spacing:-.02em;margin:0 0 8px}
.al-tip p{margin:0 0 6px}
.al .btns{margin:0 0 18px}
.al-trade{border:var(--line);border-radius:18px;padding:16px 20px;background:var(--och);margin:0 0 22px}
.al-trade a{color:var(--ink)}
.al-steps{counter-reset:s}
.al table{width:100%;border-collapse:collapse;margin:12px 0 18px;font-size:17px}
.al th,.al td{text-align:left;padding:8px 10px;border-bottom:2px solid var(--rule)}
.al th{font-family:var(--fd);font-weight:800}
.al .note{font-size:24px}
</style>"""

def _ga_js():
    return "function ev(n,p){try{if(typeof gtag==='function')gtag('event',n,p||{})}catch(_){}}"

def landing(year):
    qs = [{"q": q["q"], "a": q["a"], "tip": q["tip"], "link": q["link"], "label": q["label"]} for q in QUESTIONS]
    data = {"qs": qs, "about": ABOUT_Q, "ranks": [[lo, hi, n, m] for lo, hi, n, m in RANKS], "site": SITE,
            "handle": B.X_HANDLE, "contractor": CONTRACTOR_URL}
    data_js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    url = SITE + PATH
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": NAME, "url": url, "description": DESC,
         "applicationCategory": "EducationalApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
         "isAccessibleForFree": True, "inLanguage": "en", "image": SITE + card_path("start"),
         "publisher": {"@type": "Organization", "name": BRAND, "url": SITE + "/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": NAME, "item": url}]}]}
    rows = "".join(f"<tr><td>{lo} to {hi}</td><td>{e(n)}</td></tr>" for lo, hi, n, _ in RANKS)
    qlist = "".join(f"<li>{e(q['q'])} <span class=\"dim\">({', '.join(f'{e(a)} = {i}' for i, a in enumerate(q['a']))})</span></li>" for q in QUESTIONS)
    main = f"""<main class="al">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span aria-current="page">AI Level quiz</span></nav>
<section id="al-start" aria-labelledby="al-h1">
{B.peek_h1('<span id="al-h1">What\'s Your ' + B.circ("AI Level?") + '</span>', B.LEAD_BOT)}
<p class="lead">Ten quick questions about what you actually do with AI, not what you know. Get your rank and one tip to level up.</p>
<ul class="al-facts"><li>10 questions</li><li>About 60 seconds</li><li>No sign-up</li><li>Answers stay in your browser</li></ul>
<div class="btns"><button class="btn pri" type="button" id="al-go" hidden>Start the quiz</button></div>
<noscript><p class="al-panel">The quiz needs JavaScript. You can still read exactly <a href="#how">how we score it</a>.</p></noscript>
<p class="al-honest">{e(HONEST)} <a href="#how">How we score this</a></p>
</section>
<section id="al-quiz" class="al-panel" hidden aria-live="polite">
<div class="al-prog"><span id="al-count">Question 1 of 10</span><button class="al-link" type="button" id="al-back">Back</button></div>
<div class="al-bar" aria-hidden="true"><i id="al-fill"></i></div>
<h2 class="al-q" id="al-qtext" tabindex="-1"></h2>
<div class="al-opts" id="al-opts"></div>
<button class="al-link" type="button" id="al-skip" hidden>Skip</button>
</section>
<section id="al-result" class="al-panel" hidden>
<p class="note">Your AI rank</p>
<h2 class="al-rank" id="al-rank" tabindex="-1"></h2>
<p class="al-score" id="al-score"></p>
<p id="al-meaning"></p>
<img class="al-card" id="al-card" width="1200" height="630" alt="" decoding="async">
<div class="btns"><a class="btn pri" id="al-x" href="#" target="_blank" rel="noopener">Post to X</a><button class="btn" type="button" id="al-copy">Copy link</button><a class="btn" id="al-save" href="#" download>Save card</a></div>
<p class="dim" id="al-copied" role="status"></p>
<div class="al-tip" id="al-tipbox"><h3>Your level-up tip</h3><p id="al-tip"></p><p id="al-tiplink"></p></div>
<div class="al-trade" id="al-trade" hidden><p><strong>Run a trade business?</strong> See how contractors use AI to get hours back: <a id="al-trade-a" href="{CONTRACTOR_URL}" rel="noopener" data-cta="contractor">AI for contractors on theryanpon.com</a></p></div>
<div class="btns"><a class="btn" href="{B.X_URL}" rel="me noopener" target="_blank" data-cta="follow_x">Follow {B.X_HANDLE} for a tip a day</a><a class="btn" href="/tips/" data-cta="more_tips">More tips on nextaibreakout.com</a></div>
<p class="al-honest">{e(HONEST)} <a href="#how">How we score this</a></p>
<button class="al-link" type="button" id="al-again">Take it again</button>
</section>
<section id="how" class="prose" style="padding:0;max-width:none">
<h2>How we score this</h2>
<p>Every question has four answers worth 0, 1, 2 and 3 points, in the order they're shown. Your score is the total of all 10 questions, so it runs from 0 to 30. There's no weighting and no hidden math.</p>
<table><thead><tr><th>Score</th><th>Rank</th></tr></thead><tbody>{rows}</tbody></table>
<p>Your level-up tip comes from the question where you scored lowest. If a few questions tie, it's the first of them. The last question (which fits you best) isn't scored. It only decides whether we show a link for trade businesses.</p>
<ol>{qlist}</ol>
<p>{e(HONEST)} Your answers stay in this browser tab and are never sent to a server. The site's Google Analytics counts four anonymous events: quiz started, quiz finished (with your score and rank), a share button tapped, and a link or button on the page tapped. There are no "% of people" numbers here, because we don't have real ones.</p>
</section>
</main>"""
    js = """<script>(function(){var D=%s;%s
var $=function(i){return document.getElementById(i)};var A=[],step=0,about=null,N=D.qs.length;
function rk(s){for(var i=0;i<D.ranks.length;i++){var r=D.ranks[i];if(s>=r[0]&&s<=r[1])return r}}
function top(id){var r=$(id).getBoundingClientRect();if(r.top<0||r.top>innerHeight*.5)scrollTo({top:scrollY+r.top-16,behavior:'instant'})}
function show(id){['al-start','al-quiz','al-result'].forEach(function(x){$(x).hidden=(x!==id)})}
function draw(){var last=step===N,q=last?D.about:D.qs[step];$('al-count').textContent=last?'Last step':'Question '+(step+1)+' of '+N;
$('al-fill').style.width=(100*step/N)+'%%';$('al-qtext').textContent=q.q;$('al-back').hidden=step===0;$('al-skip').hidden=!last;
var o=$('al-opts');o.innerHTML='';q.a.forEach(function(a,i){var b=document.createElement('button');b.type='button';b.className='al-opt';
var lab=last?a[1]:a,sel=last?about===a[0]:A[step]===i;b.textContent=lab;b.setAttribute('aria-pressed',sel?'true':'false');
b.addEventListener('click',function(){if(last){about=a[0];finish()}else{A[step]=i;step++;draw()}});o.appendChild(b)});top('al-quiz');$('al-qtext').focus({preventScroll:true})}
function finish(){var s=0,lo=0;for(var i=0;i<N;i++){s+=A[i];if(A[i]<A[lo])lo=i}var r=rk(s),url=D.site+'/ai-level/r/'+s;
$('al-rank').textContent=r[2];$('al-score').textContent=s+' / 30';$('al-meaning').textContent=r[3];
var c=$('al-card');c.src='/ai-level/cards/'+s+'.png';c.alt=r[2].toUpperCase()+', '+s+' / 30. My AI rank: '+r[2]+". What's yours? "+D.handle+', nextaibreakout.com/ai-level';
var t="My AI rank: "+r[2]+" ("+s+"/30). What's yours? 60-second quiz by "+D.handle;
$('al-x').href='https://x.com/intent/post?text='+encodeURIComponent(t)+'&url='+encodeURIComponent(url);
$('al-save').href='/ai-level/cards/'+s+'.png';$('al-save').setAttribute('download','ai-level-'+s+'-'+r[2].toLowerCase().replace(/ /g,'-')+'.png');
$('al-copy').setAttribute('data-url',url);$('al-copied').textContent='';
var tb=$('al-tipbox'),tl=$('al-tiplink');tl.innerHTML='';
if(A[lo]>=3){$('al-tip').textContent='You scored 3 on every question, so there is no tip left to give. Share your card and see who matches you.'}
else{var q=D.qs[lo];$('al-tip').textContent=q.tip;if(q.link){var a=document.createElement('a');a.href=q.link;a.textContent=q.label;a.setAttribute('data-cta','tip');tl.appendChild(document.createTextNode('Read: '));tl.appendChild(a)}}
$('al-trade').hidden=about!=='trade';show('al-result');top('al-result');$('al-rank').focus({preventScroll:true});ev('ai_level_finish',{score:s,rank:r[2]})}
$('al-go').hidden=false;
$('al-go').addEventListener('click',function(){A=[];step=0;about=null;show('al-quiz');draw();ev('ai_level_start')});
$('al-back').addEventListener('click',function(){if(step>0){step--;draw()}});
$('al-skip').addEventListener('click',function(){about=null;finish()});
$('al-again').addEventListener('click',function(){show('al-start');$('al-go').focus()});
$('al-x').addEventListener('click',function(){ev('ai_level_share',{method:'x'})});
$('al-save').addEventListener('click',function(){ev('ai_level_share',{method:'save_card'})});
$('al-copy').addEventListener('click',function(){var u=this.getAttribute('data-url'),m=$('al-copied');ev('ai_level_share',{method:'copy_link'});
function ok(){m.textContent='Link copied: '+u}function no(){m.textContent='Copy this link: '+u}
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(ok,no)}else{no()}});
document.addEventListener('click',function(x){var a=x.target.closest&&x.target.closest('[data-cta]');if(a)ev('ai_level_cta',{cta:a.getAttribute('data-cta')})});
})();</script>""" % (data_js, _ga_js())
    h = B.head(TITLE, DESC, PATH, "/", CSS + B.ld(graph))
    h = _og(h, card_path("start"), f"{NAME} A 60-second quiz by {B.X_HANDLE} on nextaibreakout.com/ai-level")
    return h + main + B.foot(year, "/") + js + "</body></html>"

def _og(h, img, alt):
    h = h.replace(f'content="{SITE}{B.OG_DEFAULT}"', f'content="{SITE}{img}"')
    h = h.replace(f'<meta property="og:image:alt" content="{e(B.OG_ALT)}">',
                  f'<meta property="og:image:alt" content="{e(alt)}"><meta name="twitter:image:alt" content="{e(alt)}">', 1)
    return h

def result_page(n, year):
    r = rank(n); path = result_path(n)
    title = f"AI rank: {r} ({n}/30) | {NAME}"
    desc = f"This result is {r}, {n} out of 30, on {NAME} Take the free 60-second quiz by {B.X_HANDLE} and get your own AI rank."
    h = B.head(title, desc, path, "/", CSS)
    # one canonical: the quiz itself. Result pages exist for share previews, so they stay out of the index.
    h = h.replace(f'<link rel="canonical" href="{SITE}{path}">',
                  f'<link rel="canonical" href="{SITE}{PATH}"><meta name="robots" content="noindex,follow">', 1)
    h = _og(h, card_path(n), card_alt(n))
    main = f"""<main class="al">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="{PATH}">AI Level quiz</a> / <span aria-current="page">Result</span></nav>
<section class="al-panel">
<p class="note">Someone's AI rank</p>
<h1 class="al-rank">{e(r)}</h1>
<p class="al-score">{n} / 30</p>
<p>{e(meaning(n))}</p>
<img class="al-card" src="{card_path(n)}" width="1200" height="630" alt="{e(card_alt(n))}" fetchpriority="high">
<div class="btns"><a class="btn pri" href="{PATH}" data-cta="take_quiz">What's yours? Take the quiz</a></div>
<p class="al-honest">{e(HONEST)} <a href="{PATH}#how">How we score this</a></p>
</section>
<div class="btns"><a class="btn" href="{B.X_URL}" rel="me noopener" target="_blank" data-cta="follow_x">Follow {B.X_HANDLE} for a tip a day</a><a class="btn" href="/tips/" data-cta="more_tips">More tips on nextaibreakout.com</a></div>
</main>"""
    js = ("<script>(function(){" + _ga_js() + "document.addEventListener('click',function(x){var a=x.target.closest&&x.target.closest('[data-cta]');"
          "if(a)ev('ai_level_cta',{cta:a.getAttribute('data-cta'),from:'result_page'})})})();</script>")
    return h + main + B.foot(year, "/") + js + "</body></html>"

def apply(DIST, t):
    year = t.year
    cards = os.path.join(DIST, "ai-level", "cards")
    missing = [n for n in list(range(31)) + ["start"] if not os.path.isfile(os.path.join(cards, f"{n}.png"))]
    if missing:
        raise SystemExit(f"[ai-level] missing share cards in static/ai-level/cards: {missing} (run brand/render_ai_level_cards.py)")
    for q in QUESTIONS:  # every tip link must be a page this build emits
        if q["link"] and not os.path.isfile(os.path.join(DIST, q["link"].strip("/"), "index.html")):
            raise SystemExit(f"[ai-level] tip link not in build: {q['link']}")
    open(os.path.join(DIST, "ai-level.html"), "w", encoding="utf-8").write(landing(year))
    os.makedirs(os.path.join(DIST, "ai-level", "r"), exist_ok=True)
    for n in range(31):
        open(os.path.join(DIST, "ai-level", "r", f"{n}.html"), "w", encoding="utf-8").write(result_page(n, year))
    sp = os.path.join(DIST, "sitemap.xml"); s = open(sp).read()
    s = s.replace("</urlset>", f"<url><loc>{SITE}{PATH}</loc><lastmod>{MODIFIED}</lastmod><changefreq>monthly</changefreq></url></urlset>", 1)
    open(sp, "w").write(s)
    open(os.path.join(DIST, "llms.txt"), "a").write(
        f"\n## Tools\n- [{NAME}]({SITE}{PATH}): a free 10-question, 60-second self-reported quiz about how you use AI. "
        "Scores 0 to 30 map to six ranks (Rookie, Prompter, Power User, Specialist, Architect, Legend). The page shows the exact scoring.\n")
    print("[ai-level] /ai-level + 31 result pages")
