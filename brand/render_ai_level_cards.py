#!/usr/bin/env python3
"""Render the 31 "What's Your AI Level?" share cards (1200x630) plus the quiz's own share image.

Built on brand/render_cutouts.py (same fonts, tokens, shapes, robots, Chrome screenshot). NAB light style only:
bg #E9EEF2, white panel, 3px navy #0F1B3D outline, hard offset shadow, Syne 800 heading, DM Sans, and the red
Gochi Hand "NextAiBreakout" script in #FF4B2B. The script sits on the white panel, never on the pale ground
(DESIGN.md: #FF4B2B text only where it is large and on white; 3.3:1 on #fff).
Each card is checked by the shared light-style guard when it is on the box; a failing card is deleted.

Usage: python3 brand/render_ai_level_cards.py            # all 32 into static/ai-level/cards/
       python3 brand/render_ai_level_cards.py 3 18 24    # just those scores
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]
import render_cutouts as rc
import ailevel as AL

OUT = os.path.join(ROOT, "static", "ai-level", "cards")
GUARD = "/workspace/shared/nab-relaunch/cards/guard_card.py"
W, H = 1200, 630

FIT_JS = """<script>document.fonts.ready.then(function(){var h=document.getElementById('rk'),max=h.parentNode.clientWidth,s=parseFloat(getComputedStyle(h).fontSize);
while(h.scrollWidth>max&&s>40){s-=2;h.style.fontSize=s+'px'}});</script>"""

def ladder(n):
    cells = []
    for lo, hi, name, _ in AL.RANKS:
        on = lo <= n <= hi
        cells.append(f'<div style="flex:1;height:18px;border:3px solid var(--ink);border-radius:999px;background:{"var(--blue)" if on else "var(--bg)"}"></div>')
    return f'<div style="display:flex;gap:8px;margin-top:auto;width:100%">{"".join(cells)}</div>'

def body(n):
    e = rc.e
    if n == "start":
        head, score, line = "WHAT'S YOUR<br>AI LEVEL?", "Rookie to Legend", "10 questions. About 60 seconds."
        lad = '<div style="display:flex;gap:8px;margin-top:auto;width:100%">' + "".join(
            '<div style="flex:1;height:18px;border:3px solid var(--ink);border-radius:999px;background:var(--bg)"></div>' for _ in AL.RANKS) + "</div>"
        hsize = 64
    else:
        r = AL.rank(n)
        head, score, line, lad, hsize = e(r.upper()), f"{n} / 30", f"My AI rank: {r}. What's yours?", ladder(n), 104
    return rc.shapes() + f"""
<div class="paper" style="position:absolute;left:64px;top:56px;width:690px;height:384px;border-radius:28px;padding:30px 40px 36px;overflow:hidden;display:flex;flex-direction:column;align-items:flex-start">
  <p class="note" style="font-size:44px;line-height:1;color:var(--red);transform:rotate(-2deg);display:inline-block">NextAiBreakout</p>
  <div style="width:100%"><p id="rk" style="margin-top:14px;font-family:Syne,sans-serif;font-weight:800;font-size:{hsize}px;line-height:1;letter-spacing:-.035em;white-space:nowrap;color:var(--ink)">{head}</p></div>
  <p style="margin-top:12px;font-family:Syne,sans-serif;font-weight:800;font-size:{56 if n != "start" else 40}px;line-height:1;letter-spacing:-.03em;color:var(--ink)">{e(score)}</p>
  {lad}
</div>
<div style="position:absolute;right:120px;top:150px">{rc.bot(size="78px")}</div>
<p style="position:absolute;left:64px;right:64px;top:476px;font-weight:700;font-size:38px;line-height:1.15;letter-spacing:-.02em;color:var(--ink)">{e(line)}</p>
<p style="position:absolute;left:64px;top:548px;font-weight:500;font-size:26px;color:var(--mut)">@ryanpon &nbsp;·&nbsp; nextaibreakout.com/ai-level</p>
""" + FIT_JS

def render(n):
    dest = os.path.join(OUT, f"{n}.png")
    os.makedirs(OUT, exist_ok=True)
    rc.screenshot(rc.wrap_page(W, H, body(n)), dest, W, H)
    if os.path.isfile(GUARD):
        r = subprocess.run([sys.executable, GUARD, dest], capture_output=True, text=True)
        if r.returncode:
            os.unlink(dest); raise SystemExit(f"guard FAILED for {dest}:\n{r.stdout}")
    print("wrote", os.path.relpath(dest, ROOT))

if __name__ == "__main__":
    picks = sys.argv[1:] or [str(i) for i in range(31)] + ["start"]
    for p in picks:
        render(p if p == "start" else int(p))
