---
title: "Clean up your computer with Grok Bot: 7 safe prompts"
description: "Seven copy-paste prompts: scan first, ask before Grok Bot deletes, use Trash or Recycle Bin, keep an undo list. Includes the 27 GB I freed on my Windows PC."
date: "2026-12-03"
status: "published"
slug: clean-up-computer-with-grok-bot
image: "/images/blog/clean-up-computer-with-grok-bot-v2.png"
image_alt: "Pale cut-out card reading \"Clean up your computer with Grok Bot\" and a red handwritten \"7 safe prompts\", with three paper steps labeled Scan, Ask, and Trash or Recycle Bin joined by arrows, NextAiBreakout branding."
seo_title: "Clean Up Your Computer With Grok Bot: 7 Safe Prompts"
seo_description: "Seven copy-paste prompts: scan first, ask before Grok Bot deletes, use Trash or Recycle Bin, keep an undo list. Includes the 27 GB I freed on my Windows PC."
keywords: "Grok Bot, clean up computer, free up disk space, AI prompts, Windows, Mac, Trash, Recycle Bin"
schema: "faq,howto"
---

Grok Bot removed Ollama, LM Studio and my local `D:\agents` setup from my Windows PC, and it freed about 27 GB. That's a cleanup where one wrong move would hurt, so I'd only run it in a safe order: look first, ask before every delete, send files to the Trash or Recycle Bin, and keep a list that lets me undo it. Here are seven prompts that follow that order.

Idea via [@free_ai_guides](https://x.com/free_ai_guides/status/2128232759999254638), who posted a thread of seven cleanup prompts for Grok Bot. The prompts below are written in my own words, and the safety rules are mine.

## What I removed from my PC

What Grok Bot removed was my local AI setup:

- **Ollama and LM Studio**, two apps for running AI models on your own computer.
- **My `D:\agents` folder**, which held the qwen3 and nomic models, Open WebUI, n8n and Docker data.

Together that freed about 27 GB. Docker Desktop stayed installed, but it's empty now. Before it touched anything, it listed what it found with sizes, like 2.8 GB for the Ollama app plus 8.9 GB of models and 0.7 GB for LM Studio plus 2.7 GB, and asked me to pick: just Ollama and LM Studio, everything in `D:\agents` too, or nothing. I picked everything. Big local AI tools are a good example of hidden bloat. Model files alone can run to many gigabytes each, and nothing warns you when they pile up.

## Before you start

- **Back up anything you can't replace.** Photos, tax records and work files go on an external drive or cloud storage first. It's the same habit I use before [site changes](/tips/baseline-before-site-changes/): save a copy, then change things.
- **Know that the Trash isn't a vacuum.** Files in the Trash (Mac) or Recycle Bin (Windows) still take up space until you empty it. Network drives and many external drives skip the Trash completely, so tell Grok Bot to leave those alone.
- **Keep the yes with you.** It's the same rule I run my bots under: [sends, spending and sign-ins wait for my OK](/tips/drafts-only-approval/). A delete should wait for your OK too.

## Paste this first: the ground rules

Run this once at the start of a cleanup session. It sets the rules that every prompt below depends on.

```
For this whole session: look, but don't change anything unless I say yes. Never delete permanently. Anything I approve goes to the Trash or Recycle Bin. Before each batch, list exactly what you plan to move and wait for my yes. After each batch, write an undo list showing every file you moved and where it came from. Skip system folders, program files, network drives, external drives and anything you aren't sure about.
```

## The 7 prompts

### 1. Map where the space went

Start here. It only reads, so nothing can go wrong. You get a picture of what's big before you decide what to touch.

```
Scan this computer and show me where the space is going. List the 20 biggest folders with their sizes, largest first, and say in a few words what each one seems to be for. This is read-only: don't move, rename or delete anything. When you're done, ask which folder I want to look at next.
```

### 2. Sweep temp files and caches

Caches rebuild themselves, so they're the lowest-risk files to clear. They can still be big.

```
Find temporary files and caches I could clear: system temp folders, browser caches, app caches and leftover installer files. Group them by location and show the size of each group. Don't touch anything yet. Ask me which groups I approve, move only those to the Trash or Recycle Bin, and tell me how much space I'll get back once I empty it.
```

### 3. Hunt for duplicates

The point is identical content, not similar names. Two files called "report" aren't copies of each other.

```
Look through my Documents, Pictures, Downloads and Desktop folders for duplicate files, meaning files with identical content, not just similar names. For each set, show every copy with its path, size and last-modified date, and suggest which one to keep. Delete nothing. After I pick, move the extra copies to the Trash or Recycle Bin and add them to the undo list.
```

### 4. Sort Downloads, with an undo list

Sorting moves files but doesn't delete them, so it's safe if the undo list is good. That list is the part to insist on.

```
Look at my Downloads folder and propose a plan to sort it into folders by file type, then into a subfolder for the year each file was last changed (for example a Documents folder with one subfolder per year). Show me the plan and the file counts first, and wait for my yes before moving anything. Move files, don't delete them. Write an undo list with each file's old location and new location so I can put everything back.
```

### 5. Audit your apps

Most computers are full of apps nobody has opened in a year. This prompt finds them and removes nothing.

```
List the apps installed on this computer with their sizes and, where the system tracks it, when I last opened each one. Flag any I haven't opened in the last six months. Don't uninstall or change anything. Give me the flagged apps as a table with name, size and last opened, then ask which ones I want to remove. Before removing any, tell me what data or settings it would take with it.
```

### 6. Look for hidden bloat

This is where my 27 GB came from. The big finds are rarely in Downloads.

```
Look for big storage hogs people forget about: virtual machines and disk images, old backups, local AI tools and model files, phone backups, and mail attachments or mail caches. For each find, show the path, the size and what created it. Tell me how sure you are that it's safe to remove and what would break if you're wrong. Delete nothing. If I choose an item, copy it to an external drive first, confirm the copy opens, and only then move the original to the Trash or Recycle Bin.
```

A word on phone backups: an old backup on your computer can be the only copy of your photos. Check before you say yes.

### 7. Save a monthly check as a routine

Computers fill up slowly, so a short report once a month is enough. This version only reads and reports.

```
Make this a monthly routine. On the first day of each month, run the read-only scans from prompts 1, 2 and 5: the 20 biggest folders, the temp and cache groups, and apps I haven't opened in six months. Send me one short report that says what changed since last month and what you'd suggest. Don't move or delete anything on your own. Every cleanup still needs my yes.
```

Check the timezone on any routine you set up. I [missed a slot once](/tips/check-your-routine-timezone/) because a routine was on the wrong zone.

## How to read each answer before you say yes

- **Count first.** If a list says 4,000 files and you expected 40, stop and ask why.
- **Look for personal files.** Anything in Documents or Pictures, or in a folder with your name on it, deserves a second read.
- **Say yes to one batch at a time.** "Yes to groups 1 and 3" is fine. "Yes to everything" isn't a safe answer.
- **Empty the Trash or Recycle Bin last,** after you've used the machine for a day or two and nothing has gone missing.

I post what I test with Grok Bot on X at [@ryanpon](https://x.com/ryanpon).

## FAQ

### Is it safe to let Grok Bot delete files on my computer?

It's as safe as the rules you give it. Have it scan first, show a list, wait for your yes and use the Trash or Recycle Bin, and it can't do much damage. It can still be wrong about what a file is, so read each list and back up anything you can't replace.

### Do I get disk space back as soon as files go to the Trash or Recycle Bin?

No. Files in the Trash or Recycle Bin still use space until you empty it. Wait a day or two, check that nothing is missing, then empty it. Files on network drives and many external drives skip the Trash and are gone right away, which is why the ground rules tell Grok Bot to skip them.

### What if Grok Bot moves something I needed?

Open the Trash or Recycle Bin and restore it, or use the undo list to move it back. That's why every prompt that moves files asks for the list.

### Does this work on both Mac and Windows?

The prompts name both the Trash and the Recycle Bin and don't depend on one system. My own example, the 27 GB, was on a Windows PC.

### Do I have to run all seven prompts?

No. Each one works alone. Run the ground rules and prompt 1, see what's big, then pick the one that fits.

### How often should I run a cleanup?

Run the read-only scan once a month, as in prompt 7. Only clean up when the scan shows something worth the trouble.
