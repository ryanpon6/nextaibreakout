---
title: "Give your website a smoke detector: plain checks that only wake AI when something breaks"
description: "A small business can have its website checked on a schedule without paying AI to watch it. A plain script stays quiet while things are fine, an AI agent only gets called on a failure, and content changes wait for your OK."
date: "2026-11-29"
status: "published"
slug: website-smoke-detector-ai-monitor
image: "/images/blog/website-smoke-detector-ai-monitor-v2.png"
image_alt: "Pale cut-out card reading \"Give your website a smoke detector\" and a red handwritten \"Plain checks stay quiet\", with three paper steps labeled Plain scripts watch, AI digs when it breaks, and You keep the final call, NextAiBreakout branding."
seo_title: "Website Monitoring With AI Agents for Small Business"
seo_description: "How to set up a quiet website monitor: a plain script checks your site, wakes an AI agent only on a failure, and leaves every content change for you to approve."
keywords: "website monitoring, AI agents, small business, self-healing software, Google Search Console, prototype first"
---

You can have your business website checked every 15 minutes without paying an AI to stare at it. A plain script does the checking, stays silent while everything is fine, and only calls in an AI agent when something actually breaks. Changes to your content still wait for you.

It works like a smoke detector. It costs you nothing while the house is fine, and it only makes noise when there's smoke.

## Where the idea came from

Matt Palmer ([@mattyp](https://x.com/mattyp)) posted [his notes from a weekend of building software with AI agents](https://x.com/mattyp/status/2127121135586382159). Three of them stood out for anyone running a small business, coder or not.

First, he recommends prototyping 5 to 10 ideas and iterating on your favourites, with a person steering the choices. Second, this line: "Give an agent observability, and it can self-heal your software, iterate, and deploy your infrastructure." Observability just means the agent can see what's happening: which page is down, which link is dead, what an error says. Third, a point near the end: "One thing an agent still can't do: understand what people care about."

I set up the first two for my own websites after reading it. The third one showed up on its own the same night.

## What a quiet monitor is

It's three parts, and only one of them uses AI.

- **The script.** A plain program, no AI inside. It checks a list of things and exits quietly if they all pass. Running it costs you nothing in AI usage.
- **The agent.** An AI agent that only gets woken up when the script reports a failure. It reads the evidence, works out the likely cause, and prepares the fix.
- **You.** Content changes, and anything that touches one of your accounts, wait for your yes. A separate checker reviews the fix first.

## What it caught on night one

The first full run came back with one failure. Google Search Console, Google's free tool that shows how it reads your site, was reporting an error on one of the site's registered sitemaps. A sitemap is the list of pages you hand to Google. The monitor didn't invent the problem. It read Search Console's own flag and surfaced it.

The agent traced the cause. At some point the homepage itself had been submitted as a sitemap by mistake. The real sitemap was fine. Deleting the bad entry was one click, but it was a change to my Google account, so it waited for my OK. After I said yes, it was removed and rechecked.

The second catch is the better lesson. A check on how-to guide pages on another site I run pointed at a guide with a note about product links but no actual product links. It looked like a mismatch, and at first I took it as a real catch. On a second look it wasn't a bug. The page says on purpose that it doesn't link a product, because the right products weren't sold where that site links to. The review step caught that before anything on the live page changed.

That's Matt's point about what people care about, in practice. The tools found the oddity fast. Deciding whether it mattered took a person.

## How to set one up

You don't need to write the code yourself. Hand these steps to an AI agent and have it build the script once.

1. **Decide what "broken" means for your site.** A good starter list: every key page loads, the sitemap still lists your pages, links aren't dead, images load, the latest deploy succeeded, and Search Console shows no new errors.
2. **Have the agent write a plain script for that list.** No AI inside it. It should print nothing and exit cleanly when everything passes.
3. **Give it read-only access.** The monitor only needs to look. Its Search Console access can be view-only, so it can't change anything even if something goes wrong.
4. **Put it on a schedule.** Fast checks like "is the page up" can run every 15 minutes. Slower ones, like a full link crawl or Search Console, can run once a day.
5. **On a failure, save the evidence.** The script writes an alert file: what failed, the URL, the error, and a one-line likely cause. It shouldn't repeat the same alert every 15 minutes, so have it wait a few hours before flagging the same failure again.
6. **Wake the agent with that alert.** The agent re-runs the check to rule out a blip, finds the cause, and prepares the fix as a complete replacement file you can drop in.
7. **Review, then approve.** A checker reviews the fix against your rules. You decide whether it goes live. If an alert turns out to be expected, mark it as known so it stops nagging you.

## Use the same idea for content

The other half of Matt's notes applies to what you publish. Don't ask AI for one finished page and then fight with it. Ask for 5 to 10 cheap versions first: a headline, a hook and a one-line point each. Have a checker shortlist the best two or three. Then you pick one, and only that one gets written in full.

This article started that way. It began as seven rough angles, three made the shortlist, and the smoke detector won.

## The short version

Let plain scripts do the boring watching. Let AI do the digging when something breaks. Keep the final call for yourself, because knowing what your customers care about is still your job.

Source: [Matt Palmer's weekend notes on building with agents](https://x.com/mattyp/status/2127121135586382159).
