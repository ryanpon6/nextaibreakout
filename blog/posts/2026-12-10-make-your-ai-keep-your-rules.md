---
title: "Your AI didn't forget your rule. It saved it too small."
description: "If your AI keeps breaking a rule you already gave it, the rule is probably saved too narrowly. Here's the 4-step check I run now, plus a copy-paste prompt."
date: "2026-12-10"
status: "published"
slug: make-your-ai-keep-your-rules
image: "/images/blog/make-your-ai-keep-your-rules.png"
image_alt: "Pale cut-out card reading \"Your AI didn't forget your rule\" and a red handwritten \"it saved it too small\", with four paper steps labeled Scope, Loopholes, Test and Backup joined by arrows, NextAiBreakout branding."
seo_title: "Stop Repeating Yourself to AI: A 4-Step Rule Check"
seo_description: "If your AI keeps breaking a rule you already gave it, the rule is probably saved too narrowly. Here's the 4-step check I run now, plus a copy-paste prompt."
keywords: "Grok Bot, AI rules, AI memory, AI keeps forgetting, prompt tips, AI for small business, AI for contractors"
schema: "faq,howto"
---

If you keep telling your AI the same thing and it keeps slipping, here's a check that makes the rule stick. You run it once per rule, when you give the rule.

I run my business with a small fleet of Grok Bots. They draft my replies, posts and paperwork, and I copy a lot of what they write. So I told my main bot, more times than I'd like to admit: anything I need to copy goes in a copy box. The grey box with the copy button. One tap, done.

Then I asked it how to answer a client question. The suggested answer came back as plain text, and I had to select it and delete the extra bits by hand.

My first thought was that it forgot. It didn't. The rule was saved. It had been sitting in the bot's memory the whole time.

## The rule wasn't lost. It was saved too small.

When I looked at the saved rule, it said copyable text goes in a copy box, and the example it gave was X reply drafts. That one example became the fence. A reply draft for X got a copy box. A suggested answer to a client didn't, because it wasn't an X reply draft.

The bot wasn't being lazy. It was following the rule as written. I'd given it a rule plus one example, and it treated the example as the whole job.

I think this is behind a lot of "my AI keeps ignoring me." The rule is there. It's just narrower than what you meant.

## The 4-step check I run now

Now, whenever I give my main bot a rule, a notification or a script, I have it run this check before it saves anything.

### 1. Scope

Name everything the rule covers, not one example. Every message type, every bot, every channel. "Anything I'll copy and paste: replies, emails, texts, client answers, posts, notes" beats "like X replies."

### 2. Loopholes

List the ways the rule could be read as "doesn't apply here." Things like "that was just a chat answer" or "that's a different bot." If you can say the excuse out loud, write the answer to it into the rule.

### 3. Test

Replay the last few times the rule should have kicked in. Would the new wording have caught each one? My client answer fails the old wording and is covered by the new one. That's the gap closed on paper, before the next real miss.

### 4. Backup

Don't keep it only in memory. Put it somewhere a second thing will check: a checker bot's rulebook, a script, or the scheduled jobs the rule touches. I have [a checker bot that reviews work before it reaches me](/tips/quality-checker-before-it-reaches-you/), and its rulebook is where my rules get a second home, so one bot's miss gets caught by another.

### Then: ask everything at once, and read it back

After the four steps, the bot asks me every open question in one message instead of drip-feeding them. Then it restates the final rule in one or two lines.

That restate is the part I'd keep if you only keep one. Two lines are short enough to read on a job site, and a gap jumps out fast when the rule is that short.

## Copy this into your AI

Paste this once. It works for Grok Bot or any AI that saves rules or memory.

```
Whenever I give you a new rule, preference, notification or script, run this check before you save it:

1. Scope: List everything it should cover: every type of message, every bot or tool, every channel. Don't save it with only one example.
2. Loopholes: List the ways it could be read as "this doesn't apply here," and close each one in the wording.
3. Test: Replay the last few times it should have applied. Say whether the new wording would have caught each one.
4. Backup: Tell me where else it should live besides your memory, like a checklist, a script or a scheduled job.

Then ask me all your open questions in one message. After I answer, restate the final rule in one or two lines so I can spot a gap before you save it.
```

## What changed for me

The copy box rule now covers anything I'm meant to copy, and it lists them: replies, posts, DMs, emails, prompts and suggested answers. It's also written into my checker bot's rulebook, not just one bot's memory. And I've asked my main bot to run this check on every new rule and read it back to me in a line or two before it saves it. Time will tell how well it holds, but the next miss should be easier to spot.

I post what I test with my Grok Bots on X at [@ryanpon](https://x.com/ryanpon).

## FAQ

### Why does my AI keep ignoring a rule I already gave it?

Often it isn't ignoring it. The rule was saved with a narrow example, and the AI treats that example as the limit. Read the saved rule and check whether it covers the case that failed.

### Do I need to run all four steps for every rule?

For anything you rely on, yes. If you only have a minute, do Scope and the read-back. Test and Backup matter most for rules tied to customers or anything public.

### Does this only work with Grok Bot?

No. Any AI that keeps rules, memory or custom instructions can run the same check. My example is from Grok Bot.

### What's a copy box?

It's the grey code box some AI chats show, with a copy button in the corner. One tap copies the text, so you don't have to select it by hand.
