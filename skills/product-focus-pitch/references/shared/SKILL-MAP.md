# Which skill to use, for which job (any product)

The list below is the set this pack was built with. **On every machine or project, run `ls .claude/skills ~/.claude/skills ~/.codex/skills ~/.agents/skills` first and drop every row whose skill isn't there.**

Use only the skills below. **If a skill isn't in this table, it isn't installed:** don't pretend to use it, and don't invent its rules. Check with `ls .claude/skills ~/.claude/skills ~/.codex/skills ~/.agents/skills` when in doubt.

The pipeline in `PIPELINE.md` (HTML page → Playwright frames → ffmpeg) is the default. Skills help you **design and check** what goes on the page. They never replace the product's brand (from the brand brain) or the real-product rule.

## The map

| Need | Skill (location) | How to use it here | Don't |
|---|---|---|---|
| Series, hooks, scripts, cut lists, captions, hook tests, retention diagnosis, the quality gate | `product-focus-strategy` (this pack) | Run it before any format skill; it writes the script sheet the format skill builds from | Skip the founder's OK on the script sheet |
| Strategy, hooks, scripts, captions, posting plan, quality gate for any short video | `short-form-video-engine` | Its `templates/brand-brain.md` and `video-brief.md`, and its references: hooks, scripts, formats, sound, platforms, quality-gate. Run its quality gate on every reel | Let its generic advice override the founder's rules |
| Your own cartoon avatar from a photo, lip-synced presenter, animated explainer reel | `product-focus-avatar` (this pack) + `MOTION-EFFECTS.md` | Consent first; pose sheet → `avatar_cut.py` → a talking strip per pose → `talk_pose.py` → Rhubarb + `mouth_track.py` → `talking-avatar.js` | Make an avatar of someone who hasn't agreed |
| UGC: cartoon avatar, AI creator via a connected API, or you on camera | `product-focus-ugc` (this pack) | Ask the route, write 40 hooks, budget before any paid call | Fake testimonials; printing an API key |
| TikTok slideshow, Instagram carousel, photo post | `product-focus-slideshow` (this pack) | Runs the open-source open-slideshow tool at a pinned version; real screens fitted with `slide_card.sh`; look at `sheet-safe.jpg` every time | Post without a clear yes to that exact slideshow |
| Motion for one element (entrances, pops, a button press, a card landing) | `animate` | Decide purpose, property, curve, duration. Use the brand brain's motion tokens (a good default: 140/220/420 ms, `cubic-bezier(.2,.7,.2,1)`), transform/opacity only | Animate layout properties |
| Several elements moving together (lists landing one by one, a phone and its caption, the CTA group) | `choreograph` | Stagger, overlap and what stays still | Move everything at once |
| "Framer Motion / Motion" style springs and gestures ("free motion") | `animate` + `choreograph` + `gestures` | These cover the Motion (Framer Motion) library's way of thinking: springs, interruptible motion, drag. **There is no separate "free motion" or "framer motion" skill installed** | Claim a skill by that name |
| Premium polish, Emil Kowalski's craft ("Emil" skills) | `emil-design-eng` (philosophy) and `review-animations` (strict review against Emil's bar) | Review every animated page before rendering | Skip the review on a CTA or a tap |
| Apple-like fluid, physical motion, springs and materials | `apple-design` | Phone and sheet motion, momentum, depth | |
| Find where motion would help a still stretch | `find-animation-opportunities` (read-only) | Run it on the page when `distractatron.py` flags a still gap | |
| Critique existing motion; plans to fix it | `review-animations`, `improve-animations` | After the first render | |
| Jank or dropped frames in the page | `animation-performance` | Composite-only properties | |
| Name an effect | `animation-vocabulary` | | |
| Framing around **real** product captures (phone frame, browser window, cursor walkthrough, bento of real screens) | `stageshow` (`.claude/skills/stageshow`, see its `references/looks.md`) | Use its frames, masks, crops and cursor choreography **around real captures**, mapped to the brand's tokens | **Never use its faux UI as the product.** Every screen inside the frame must be a real capture or the app's own component (real-product rule) |
| Technical anatomy or spec sheet film | `dimensional-drawing` → `dimensional-drawing-motion` | Only for a physical or component anatomy piece | |
| Visual quality of a page or frame | `impeccable` (`critique`, `polish`, `audit`), `ui-review` | Critique the frame sheet like a designer | Let it restyle the brand |
| A different art direction for a marketing piece | `design-taste-frontend`, `oil-ui` | Explore, then map back to the brand's tokens | Import its system wholesale |
| Remotion (React video), when a video is built in Remotion instead of the HTML pipeline | `remotion-best-practices` (router), `remotion-create`, `remotion-markup`, `remotion-captions`, `remotion-multimedia`, `remotion-elements`, `remotion-render`, `remotion-studio`, `remotion-docs`, `remotion-interactivity`, `remotion-upgrade`, `remotion-license` | Only when the founder asks for Remotion or a new project starts in it. **Check `remotion-license` before any commercial render** | Mix Remotion and the HTML pipeline in one video |
| Browser automation for captures | `playwright-cli` (`~/.claude/skills/`) and the repo's own capture scripts | Capturing the real app | Sign in with real customer accounts (use a sample workspace or local dev) |
| Data visuals (market size, numbers on screen) | `dataviz` (a built-in skill) | Investor charts, with every number sourced | Invent figures |
| Brand identity | `brand-identity` | Only for deliberate brand work, never as a side effect of a video | |

## Reels from links, research and kits

| Need | Skill | How to use it here | Don't |
|---|---|---|---|
| Remake one reel from a link for your product | `product-focus-replicate` (this pack) | Fetch, transcribe, frame-by-frame breakdown, beat table, build with real screens | Reuse the creator's footage, words, audio or look |
| Study many reels and plan what to make | `product-focus-research` (this pack) | Outlier rule, breakdowns, a playbook in order | Publish anything from the study |
| A private kit per product, with its own command | `product-focus-kit` (this pack) | START-HERE, starter prompt, brain, cast, reels log, asset map | Put a kit in a public repo |
| Find viral reels in a niche, hook formulas, a swipe file | `ig-viral` | Ranking by how far a reel beat its account | Copy a creator's content |
| Hook options and a hook score | `ig-reel` | Score your hooks; aim for 60+ | Ship a hook only because it scored well; it must be true |
| Captions and hashtags; removing AI-sounding words | `ig-caption`, `ig-human` | Run every caption and script through them before delivery | |
| Read your own Instagram numbers | `ig-audit` | After 10 or more posted reels | |
| Weekly plan, stories, carousels, comments, DMs | `ig-plan`, `ig-story`, `ig-carousel`, `ig-comment`, `ig-reply`, `ig-dm` | Around the reels, when the founder asks | Post or send anything yourself |
| Outlier research from a signed-in browser, script cards | `viral-outliers` | The 5× rule, frame-by-frame, transcripts | Like, follow or comment |
| Transcript, on-screen text and beat sheet from a saved reel | `instagram-reel-to-script` | Its `video-eyes.py` for local frames and cuts | Its publishing step; never post |
| Build, drive and record an iOS app in the Simulator | `ios-simulator-skill` | Route A in `PRODUCT-TYPES.md` | Expect device-only features to run there |
| Which video approach to use, social posts, launch plans, store listings | `video`, `social`, `launch`, `aso`, `copywriting` | Ideas and copy around the videos | Let them replace the real-product rule |

## Where to get the skills that aren't in this pack

These are other people's skills. Install them from their own repos; this pack links to them and never copies them.

| Skills | Repo | Licence |
|---|---|---|
| `ig-viral`, `ig-reel`, `ig-caption`, `ig-human`, `ig-audit`, `ig-plan` and the other `ig-*` | [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | MIT |
| `viral-outliers` | [w-avw/instagram-viral-reels-research-claude-skill](https://github.com/w-avw/instagram-viral-reels-research-claude-skill) | MIT |
| `instagram-reel-to-script` | [social-media-skills/instagram-reel-to-script](https://github.com/social-media-skills/instagram-reel-to-script) | MIT |
| open-slideshow (the tool behind `product-focus-slideshow`) | [appeeky/open-slideshow](https://github.com/appeeky/open-slideshow) | MIT |
| `ios-simulator-skill` | [conorluddy/ios-simulator-skill](https://github.com/conorluddy/ios-simulator-skill) | MIT |
| `video`, `social`, `launch`, `aso`, `copywriting` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | MIT |
| `remotion-*` | [remotion-dev/skills](https://github.com/remotion-dev/skills) | See the repo; check `remotion-license` before a commercial render |

## Skills the founder named that are NOT installed

| Name the founder used | What it actually is | Status | What to do instead |
|---|---|---|---|
| "UI mockup video" | `ui-mockup-video` from the MIT-licensed repo `github.com/jerelvelarde/demo-skills` | **Not installed** (the 11 Dec audit reviewed it and didn't install it) | `stageshow` for the framing + `animate`/`choreograph` for the action → state change → result sequence, with **real captures inside**. Install it only if the founder asks; that's a download, so ask first |
| "SaaS product video demo" / launch video | `launch-video` from the same `demo-skills` repo | **Not installed** | `product-focus-product-video` (this pack) + `short-form-video-engine` + the Remotion skills |
| "free motion" | Most likely "Framer Motion" (the Motion library) | No skill by that name | `animate`, `choreograph`, `gestures` |
| "Emily Covers Slicky" | Emil Kowalski's skills | Installed as `emil-design-eng`, `review-animations` (and `animate`/`choreograph`/`gestures` follow the same school) | Use them |

## Retired

- **Cardboard** (the `.cardboard` editor, `cb` CLI): retired by the founder on 11 Dec 2026. Never use it for these videos, even where it is still installed.

## Not for video

Native iOS/Swift skills, product-code skills, `awwwards-*` (web references only; never copy a site), `token-mapping`, `migrate-design-system`, `build-design-system`.
