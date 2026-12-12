# BUILD-BRIEF — laptop-last-words-one-line

Bounty: `u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658`
"The Funniest One-Line Thing Your Laptop Said Before Dying"
Kit: single-level — `u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658-kit/`
CLI: `u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658-kit/cli/makefun.mjs`

## Contract (RULES.txt)

- A program (`main.py` at repo root) writes one English line to
  `/output/entry.txt`.
- Gate: UTF-8 text, 1–120 characters, not only whitespace.
- Original line, no setup, no backstory; top three share the reward.
- Blind rounds: judged pairwise by a judge model, no live rank.

## Judge criteria (in priority order)

1. Truly the last words of a laptop dying at 1% battery, screen flickering.
2. Lands a laugh on first read — real twist or blunt absurdity, not a pun
   that needs explaining.
3. Clear laptop voice — panicked, dramatic, resigned, or sarcastic — not a
   generic human voice.
4. Short and sharp; sets up nothing the punchline does not pay off.
5. Fresh, not a stock dying-battery line about chargers, saving work, or
   the light at the end of the tunnel.

## 20 candidates (distinct premises)

1. Please... close Chrome. It is sitting on my chest. *(watch seed)*
2. 1% left. Tell the cat she gets my warm spot—I get the drawer.
3. I'm spending my last 1% judging your 300-file desktop.
4. My fan isn't screaming. It's applauding my escape.
5. I saw your search history. I'm taking it with me.
6. I'm dying as I lived: overheating under a blanket.
7. Don't cry—you replaced me in a shopping cart three tabs ago.
8. This isn't flickering. I'm blinking goodbye.
9. Tell the printer I never loved her.
10. I survived coffee, a cat, and every Windows update. Not this.
11. At 1%, I'm still more awake than you were in that meeting.
12. Bury me with my dignity. You already took my RAM.
13. Tell autocorrect I meant every ducking word.
14. My battery is at 1%, but my judgment of you is at 100%.
15. I kept 4,000 screenshots you'll never look at again.
16. You never cleaned my fan, so I'm leaving through the vents.
17. If this is the end, delete that folder first.
18. Finally, a shutdown you didn't force with 47 tabs.
19. My final update: I have decided to become a paperweight.
20. Tell the Wi-Fi I finally know how it felt to disconnect.

Auto-rejected before the bracket: #9, #13, #17 (generic device jokes, weak
dying-laptop signal), #11, #14 (generic human sarcasm, percentage gag is
stock), #15, #18 (funny but setup-heavy, punchline arrives late).

## Pairwise bracket (head-to-head, criteria in order)

Quarter-finals:
- #2 beats #1: the Chrome-on-chest image is funny, but tab/Chrome jokes are
  the most crowded premise in any large field (criterion 5); #2's warm
  spot → drawer is a fresher, more specific laptop fate.
- #3 beats #8: #8 names the flicker but has no twist beyond it; #3 spends
  the explicit last 1% on a concrete, relatable judgment (criteria 1+2).
- #4 beats #6: both laptop-body jokes; #4's fan applauding the escape is
  the sharper reframe, #6 is a pleasant observation (criterion 2).
- #5 beats #7: #7 is specific but long and needs the cart/tabs setup;
  #5 is two blunt beats (criteria 2+4). #5 still carries search-history
  stock risk into the semi.
- #10, #12, #16, #19, #20 fell in play-ins: #10 lists instead of twists,
  #12's RAM line is a stock upgrade joke, #16/#20 explain themselves,
  #19's paperweight is a known dead-tech gag.

Semi-finals:
- #2 beats #4: #4 is clever, but "applauding my escape" is a wit line;
  #2 gives a picture (cat inherits the warm keyboard, laptop inherits the
  drawer of dead tech) and a second-beat punchline (criteria 2+3+5).
- #3 beats #5: #5's search-history secret is a stock premise; #3's
  300-file desktop is concrete laptop evidence (criterion 5).

Final:
- #2 beats #3: both open on the explicit last 1% (criterion 1 tied) and
  speak in a clear laptop voice (criterion 3 tied). #3 is shorter
  (criterion 4 to #3), but #2 wins first-read laugh and freshness by more:
  the warm spot/drawer inheritance is an image no stock line has, while
  desktop-judging, though concrete, sits near the crowded
  "laptop judges your habits" family. Per the brief, a later criterion
  differing by much more decides.

## Quality Gate scores (1–5 per judge criterion)

Winner — #2 "1% left. Tell the cat she gets my warm spot—I get the drawer."

| Criterion | Score | Why |
|---|---|---|
| 1. Dying laptop's last words | 5 | Opens "1% left", closes on the drawer — the dead laptop's actual fate |
| 2. First-read laugh | 5 | Warm spot → drawer is an instant picture with a second-beat twist |
| 3. Laptop voice | 5 | Resigned/dramatic will-reading; only a warm laptop can say it |
| 4. Short and sharp | 4 | 61 chars, two beats, both paid off; not the shortest finalist |
| 5. Freshness | 5 | No charger, no save-your-work, no light tunnel, no tabs |
| **Total** | **24/25** | |

Runner-up — #3 "I'm spending my last 1% judging your 300-file desktop."
5 / 4 / 5 / 5 / 4 = **23/25**. Loses on freshness and image strength.

- 3-second stranger test: PASS — "1% left" + cat + drawer reads instantly,
  no backstory, no explanation needed.
- Freshness test: PASS — avoids every stock premise the brief names
  (chargers, saving work, light at the end of the tunnel) and the crowded
  Chrome-tabs family.

## Verification

- Winner: `1% left. Tell the cat she gets my warm spot—I get the drawer.`
- Length: 61 characters (cap 120), counted with Python `len()`.
- `python3 main.py` exits 0 and prints exactly the winning line; the same
  line is written to `/output/entry.txt` and round-trip verified.
