#!/usr/bin/env python3
"""Step 1 (no AI): verify, dedupe and pick today's news story.

Input  candidates-YYYY-MM-DD.json in $NAB_NEWS_STATE, written by the routine's agent from Grok Bot's public X
       read tools (namespace "x": search_news, search_posts_all, get_posts_by_ids). Format: see README.md.
Work   verifies every post from the routine agent's saved X reads (get_posts_by_ids -> verified-DATE.json,
       --verified-json; Ryan 2026-12-21, the embed endpoint returns HTTP 403 since Dec 19), or, when no such
       file is given or present, re-reads it from X's public embed endpoint. Keeps posts it could
       verify, drops anything already in trend-log.md or an existing site post, applies the 24h window and a
       notability bar, and ranks Grok Bot stories above Claude stories.
Output story-YYYY-MM-DD.json with the picked story and the verified post text the gate checks quotes against.
       If the X scan is quiet, or a queue item has priority:true, a qc-PASS item from news/lessons/ is
       written as both story-DATE.json and spec-DATE.json (topic "lesson") and this exits 0. A priority
       lesson is posted ahead of an X story; the X story is not logged as covered, so the next run can pick it if it is still inside the 24h window. Still one nab-news-DATE slot.
Exit   0 = a story was picked (X or lesson) · 10 = quiet day (no X story and no qc-PASS lesson) · 2 = bad input.
Cost   every run starts a fresh run record (news/metrics-DATE.json) with the agent's X read count
       (--x-reads N, or "x_reads" in the candidates file) and this script's embed fetches. A quiet day or bad
       input also appends its row to autopost-cost.jsonl here (dry runs: news/dryrun/).
Usage  fetch.py [--date YYYY-MM-DD] [--candidates PATH] [--log-trends] [--x-reads N] [--dry-run]
                [--verified-json PATH] [--list-ids]
       --list-ids: print every candidate post id (comma separated, for 1 or 2 get_posts_by_ids calls) and exit.
       --verified-json PATH: posts fetched by the agent with the X read tools (raw get_posts_by_ids JSON, a list
       of such responses, {"responses": [...]}, or {"posts": [...]}). Default when omitted: STATE/verified-DATE.json
       if it exists. The normalised copy goes to STATE/xverified-DATE.json (dry runs: STATE/dryrun/), which
       gate.py's G7 re-fetch reads too."""
import argparse, datetime as dt, glob, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nc, lessons

TEAM = {"elonmusk", "xai", "grok", "bot", "samsokolin", "mattyp", "poteto", "romanugarte_"}  # Elon + Grok Bot team accounts seen in real posts
if os.getenv("NAB_DRYRUN") == "1" and os.getenv("NAB_NEWS_TEAM"):   # selftests only; live runs always use the list above
    TEAM = {u.strip().lower() for u in os.environ["NAB_NEWS_TEAM"].split(",") if u.strip()}
MIN_LIKES = 500          # biggest verified post in the story must clear this, unless a team account posted it
MIN_TEAM_LIKES = 200
WINDOW_H = 24
TOPIC_RANK = {"grokbot": 0, "claude": 1}

def seen_ids():
    ids, keys = set(), set()
    if os.path.exists(nc.TREND_LOG):
        ids |= set(re.findall(r"/status/(\d+)", open(nc.TREND_LOG, encoding="utf-8").read()))
    for p in glob.glob(os.path.join(nc.POSTS, "*.md")):
        s = open(p, encoding="utf-8").read()
        ids |= set(re.findall(r"/status/(\d+)", s))
        m = re.search(r"^story_key:\s*\"?([\w-]+)", s, re.M)
        if m: keys.add(m.group(1))
    return ids, keys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=nc.today()); ap.add_argument("--candidates")
    ap.add_argument("--log-trends", action="store_true", help="append today's scan to trend-log.md")
    ap.add_argument("--x-reads", type=int, help="X tool reads the routine agent made (else candidates 'x_reads')")
    ap.add_argument("--dry-run", action="store_true", help="cost row and run record go to news/dryrun/")
    ap.add_argument("--verified-json", help="posts saved from the X read tools (default STATE/verified-DATE.json if present)")
    ap.add_argument("--list-ids", action="store_true", help="print the candidate post ids, comma separated, and exit")
    a = ap.parse_args()
    if a.dry_run: os.environ["NAB_DRYRUN"] = "1"
    if a.list_ids:
        try:
            c = nc.load(a.candidates or nc.path("candidates", a.date))
            ids = list(dict.fromkeys(str(i) for s in c["stories"] for i in s.get("post_ids", []) if str(i).isdigit()))
        except Exception as e:
            print(f"BAD INPUT: {e.__class__.__name__}"); return 2
        print(",".join(ids)); print(f"{len(ids)} unique post ids", file=sys.stderr); return 0
    rc = run(a); return rc

def load_verified(a):
    """Returns (source path or None, error or None). Writes the normalised cache nc.syndication() reads."""
    src = a.verified_json or nc.path("verified", a.date)
    cache = os.path.join(nc.drydir(), f"xverified-{a.date}.json") if a.dry_run else nc.xverified_path(a.date)
    if not os.path.exists(src):
        if a.verified_json: return src, "file not found"
        return None, None
    try:
        posts = nc.normalize_xreads(nc.load(src))
    except Exception as e:
        return src, f"unreadable ({e.__class__.__name__})"
    if not posts: return src, "no posts with an author found"
    if a.dry_run: os.makedirs(nc.drydir(), exist_ok=True)
    nc.save(cache, {"date": a.date, "source": src, "saved_at": nc.now().isoformat(timespec="seconds"), "posts": posts})
    os.environ["NAB_VERIFIED_CACHE"] = cache
    return src, None

def run(a):
    t0 = time.time()
    def done(rc, outcome=None, note=None):
        reads = a.x_reads if a.x_reads is not None else xr
        nc.metrics_update(a.date, x_reads_agent=reads, syndication_fetches=nc.SYND_CALLS)
        if outcome: nc.cost_row(a.date, outcome, wall_seconds=round(time.time() - t0, 1), note=note)
        return rc
    xr = None
    nc.metrics_update(a.date, reset=True, start_ts=t0, x_reads_agent=a.x_reads, syndication_fetches=0)
    vsrc, verr = load_verified(a)
    if verr:
        print(f"BAD INPUT verified posts {vsrc}: {verr}"); return done(2, "failed:fetch", f"bad verified json {verr}")
    via = f"X reads ({os.path.basename(vsrc)})" if vsrc else "public embed endpoint"
    print(f"VERIFY via {via}")
    src = a.candidates or nc.path("candidates", a.date)
    try:
        c = nc.load(src); stories = c["stories"]; assert isinstance(stories, list)
        xr = c.get("x_reads") if isinstance(c.get("x_reads"), int) else None
    except Exception as e:
        print(f"BAD INPUT {src}: {e.__class__.__name__}"); return done(2, "failed:fetch", f"bad input {e.__class__.__name__}")
    if nc.in_ledger(a.date):
        print(f"QUIET: slot {nc.slot(a.date)} already posted"); return done(nc.QUIET, "quiet", "slot already posted")
    ids, keys = seen_ids()
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=WINDOW_H)
    picked, log = [], []
    for s in stories:
        key = re.sub(r"[^a-z0-9-]", "", str(s.get("key", "")).lower())[:60]
        topic = s.get("topic") if s.get("topic") in TOPIC_RANK else None
        if not key or not topic: log.append(f"skip story with bad key/topic: {s.get('key')!r}"); continue
        posts = []
        for pid in dict.fromkeys(str(i) for i in s.get("post_ids", [])):
            if not pid.isdigit(): continue
            v = nc.syndication(pid)
            if not v or not v["user"]: log.append(f"{key}: {pid} not verifiable via {via}, dropped"); continue
            v["url"] = f"https://x.com/{v['user']}/status/{v['id']}"
            v["team"] = v["user"].lower() in TEAM
            posts.append(v)
        if not posts: log.append(f"{key}: no verified posts"); continue
        posts.sort(key=lambda p: (-p["team"], -p["likes"]))
        newest = max(dt.datetime.fromisoformat(p["created_at"].replace("Z", "+00:00")) for p in posts)
        top = max(posts, key=lambda p: p["likes"])
        dup = key in keys or top["id"] in ids or posts[0]["id"] in ids
        team_likes = max([p["likes"] for p in posts if p["team"]] or [0])
        notable = top["likes"] >= MIN_LIKES or team_likes >= MIN_TEAM_LIKES
        why = ("already covered (trend-log or site post)" if dup else "older than 24h" if newest < cutoff
               else f"not notable (top {top['likes']} likes)" if not notable else "")
        log.append(f"{key} [{topic}]: {len(posts)} verified, top @{top['user']} {top['likes']} likes" + (f" -> skip: {why}" if why else " -> eligible"))
        if why: continue
        picked.append({"key": key, "topic": topic, "headline": str(s.get("headline", ""))[:200], "sensitive": bool(s.get("sensitive")),
                       "news_url": s.get("news_url") if str(s.get("news_url", "")).startswith("https://x.com/") else None,
                       "score": sum(p["likes"] for p in posts), "posts": posts})
    for ln in log: print("  " + ln)
    qlog = []
    queue = lessons.load_queue(qlog)
    for ln in qlog: print("  " + ln)
    choice, item = lessons.choose(picked, queue)
    if a.log_trends:   # a story deferred by a priority lesson is logged without its post URLs, so tomorrow can still pick it
        append_trends(a.date, log + [f"deferred for a priority lesson (not covered): {s['key']}" for s in picked] if choice == "lesson" else log,
                      [] if choice == "lesson" else picked)
    if choice == "quiet":
        print("QUIET: no new notable Grok Bot or Claude story in the last 24h, and no qc-PASS lesson in the queue"); return done(nc.QUIET, "quiet")
    if choice == "lesson":
        path, obj = item
        story_p, spec_p = lessons.emit(a.date, path, obj)
        why = "priority lesson, X story deferred" if obj.get("priority") and picked else "quiet X scan, oldest qc-PASS lesson"
        print(f"LESSON {obj.get('slug')} ({why}) -> {story_p}")
        print(f"SPEC already written from the queue (do not rewrite): {spec_p}")
        return done(0)
    picked.sort(key=lambda s: (TOPIC_RANK[s["topic"]], -s["score"]))
    best = picked[0]; best.update(date=a.date, picked_at=nc.now().isoformat(), candidates_file=src)
    out = nc.path("story", a.date); nc.save(out, best)
    print(f"STORY {best['key']} ({best['topic']}, {len(best['posts'])} verified posts) -> {out}")
    return done(0)

def append_trends(date, log, picked):
    with open(nc.TREND_LOG, "a", encoding="utf-8") as f:
        f.write(f"\n## {date} — news scan {nc.now():%-I:%M %p} MT (tools/news/fetch.py)\n")
        for s in picked:
            for p in s["posts"][:3]: f.write(f"- {s['key']}: @{p['user']} {p['url']} ({p['likes']} likes)\n")
        for ln in log:
            if "skip" in ln: f.write(f"- seen, not used: {ln}\n")
            elif ln.startswith("deferred"): f.write(f"- {ln}\n")

if __name__ == "__main__":
    sys.exit(main())
