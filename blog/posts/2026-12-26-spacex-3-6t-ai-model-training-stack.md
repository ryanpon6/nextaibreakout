---
title: "SpaceX Trains a 3.6T AI Model in ~20 Days on 220k GB300s"
description: "Elon Musk says SpaceX trains a 3.6T model in ~20 days on 220k GB300s using a C/C++ stack and Starlink networking, down from over 6 months on JAX."
date: "2026-12-26"
status: "published"
slug: "spacex-3-6t-ai-model-training-stack"
kind: "news"
story_key: "spacex-3-6t-ai-model-20-days"
image: "/images/news/2026-12-26-spacex-3-6t-ai-model-training-stack.png"
image_alt: "Summary card: SpaceX trains a 3.6T AI model in ~20 days on 220k GB300s with a C/C++ stack and Starlink networking"
sources: "https://x.com/elonmusk/status/2136508265571721228, https://x.com/elonmusk/status/2136565993875100110, https://x.com/elonmusk/status/2136553813024854368"
seo_title: "SpaceX Trains 3.6T AI Model in ~20 Days on 220k GB300s"
keywords: "['SpaceX', 'Grok', 'AI training', 'GB300', 'Starlink', 'C/C++', 'xAI']"
---

SpaceX now trains a 3.6T AI model in ~20 days on 220k GB300s, down from over 6 months on JAX.

Elon Musk shared the training numbers on X, pointing to a custom C/C++ stack and Starlink networking software as the main drivers behind the speedup.

## From JAX to a C/C++ stack

Musk compared the current setup against the older JAX training stack, which he said could not scale beyond ~45k GPUs.

> To be clear, I mean it now takes SpaceX only ~20 days to train a 3.6T looped (k=2) model with a ~130T token horizon on 220k GB300s. The efficiency of our first principles C/C++ stack is paying off. ~ [Elon Musk (@elonmusk) on X, Dec 25, 2026](https://x.com/elonmusk/status/2136508265571721228)

> With the clunky old JAX stack, which could not scale beyond ~45k GPUs and had many other issues, it would have taken over 6 months! ~ [Elon Musk (@elonmusk) on X, Dec 25, 2026](https://x.com/elonmusk/status/2136508265571721228)

## Where the next gains come from

Musk said the current run still uses BF16 as its smallest unit and that moving to NVFP4 quantization where possible would speed up NVLink and Ethernet throughput. He also credited the Starlink software team for the cluster networking layer.

> Special acknowledgement to the Starlink software team. Their expertise in optimizing large network communication between satellites was invaluable to solve flappy links and reduce packet overhead. This run would not be possible without using Starlink software for the training networking layer. Very big deal. ~ [Elon Musk (@elonmusk) on X, Dec 25, 2026](https://x.com/elonmusk/status/2136553813024854368)

On power draw, Musk added that average GPU rack power utilization sits well above 50% and peaks at ~90% of Nvidia's MaxP rating.

> Average GPU rack power utilization is well above 50% and peaks at ~90% of Nvidia’s MaxP rating. I watch the power fluctuations in real-time on my computer, along with the loss curve progress. ~ [Elon Musk (@elonmusk) on X, Dec 25, 2026](https://x.com/elonmusk/status/2136565993875100110)

## Why this matters for Grok Bot users

Faster training runs mean shorter gaps between model updates behind Grok and Grok Bot. If SpaceX can train a 3.6T model with a ~130T token horizon in ~20 days instead of over 6 months, new checkpoints and fixes can ship much faster.

## What I haven't checked

I have not independently verified the cluster size, token count, or power readings. Everything above comes directly from Elon Musk's posts on X, and there is no public benchmark or release timeline tied to this run yet.

## Sources

- [Elon Musk (@elonmusk) on X](https://x.com/elonmusk/status/2136508265571721228), Dec 25, 2026
- [Elon Musk (@elonmusk) on X](https://x.com/elonmusk/status/2136565993875100110), Dec 25, 2026
- [Elon Musk (@elonmusk) on X](https://x.com/elonmusk/status/2136553813024854368), Dec 25, 2026
- [X's news summary of the story](https://x.com/i/trending/2136371335219585334)

## Related Grok Bot tips

- [Talk to one lead bot](/tips/talk-to-one-lead-bot/)
- [Watch usage, then pause routines](/tips/watch-usage-pause-routines/)
