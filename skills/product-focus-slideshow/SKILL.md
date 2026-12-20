---
name: product-focus-slideshow
description: Make a TikTok photo slideshow or an Instagram carousel for any product, and the same slides as a 9:16 video for Reels and Shorts. It writes the hook and the slides in your voice, puts your real product screens on them, renders them on your computer with the free, open-source open-slideshow tool, checks that the words fit and stay clear of TikTok's buttons, and saves the pictures and caption ready to post. It can also post or schedule through your own Appeeky or Postiz account, only after you say yes to that exact slideshow. Use when asked for a slideshow, carousel, photo post, swipe post, slides for TikTok or Instagram, a week of slideshows, or to turn a script, reel or blog post into slides, for any product.
---

# Slideshows and carousels (any product)

Read `references/shared/RULES.md`, `WORKFLOW.md`, `SHORT-FORM-CRAFT.md` and `INSTAGRAM-POSTING.md` first, and the product's brand brain.

**What does what:** you write the words and choose the pictures. [open-slideshow](https://github.com/appeeky/open-slideshow) (by Appeeky, MIT) draws the slides on the user's computer and checks them. It calls no AI model and needs no account. This pack runs it and doesn't copy it.

## Ask first (always, before any output)

One message, a suggested answer for each, skipping what the brain already answers:

1. **What is it about, and for whom?** One topic per slideshow. Offer three hooks if they have no idea yet.
2. **Where does it go:** TikTok, Instagram, or both? Also as a video for Reels and Shorts?
3. **Who posts it:** the founder's own account or the product's? This decides the voice: "I" or "we".
4. **Which real screens** can go on the slides?
5. **The last slide:** what should people do (search the name, follow, comment a word)?
6. **How do you want to post it:** a folder you post from your phone (suggested), or through your Appeeky or Postiz account?

## Set up (once)

It needs Node 20 or newer. The first run downloads the tool and its packages from npm (about 110 MB), so **ask before the first run**. Keep the version pinned, so a later release can't change the slides:

```bash
export OPEN_SLIDESHOW_DIR="$PWD/slideshows" && mkdir -p "$OPEN_SLIDESHOW_DIR"
npx -y @appeeky/open-slideshow@0.2.0 init --name "PRODUCT"
npx -y @appeeky/open-slideshow@0.2.0 themes
```

Below, `oss` stands for `npx -y @appeeky/open-slideshow@0.2.0`. Set `OPEN_SLIDESHOW_DIR` again in every new terminal. No Node? Say so, and offer to install it, or write the slides as text for now.

`themes` draws one picture with all 10 looks. Show it and let the user pick once. Then write the brand's facts into `slideshows/open-slideshow.yaml` under `brand:` (`one_liner`, `audience`, `tone`, `claims_never`, `words_to_avoid`, `cta`), from the brand brain only.

## Write the slides

**5 to 8 slides. One idea each. Under about 25 words a slide.**

1. **Cover: the hook.** Under 10 words, and specific. Say something a person would say ("I make product videos by typing"), not a headline about the product.
2. **Middle slides: pay it off.** If the cover promises 3 things, there are 3. The title is the point; the body is how or why.
3. **The product comes near the end,** where it answers the problem, not on the cover.
4. **Last slide: one action.**

**Shapes that work:** tips, mistakes and fixes, a story, before and after, a ranking that counts down, a checklist, myth and fact, how-to, a fair comparison. Run `oss templates` to see them drawn. A story or a before-and-after needs the user's real details; ask, never invent.

**Things to test, not promises.** People who grow apps with slideshows often say three things: post as a person, not as the app; keep the app to the last slides; and post often, because most slideshows get few views and a small number carry the account. Try them and read your own numbers. Never promise views, and never quote someone else's numbers as a fact.

Save it as a file, for example `slideshows/first.yaml`:

```yaml
id: typing-product-videos        # lowercase, digits and dashes
theme: pastel-pop                # the look they picked
colors: {bg: "#F8F1E4", fg: "#141414", accent: "#FFB547", muted: "#3D382F"}   # the brand's own colours
size: "4:5"                      # fits TikTok and Instagram
full_cover: false                # false when the cover picture is a screen, not a photo
slides:
  - {kind: cover, title: "I make product videos by *typing*", image: REF}
  - {kind: tip, title: "Say what you *want*", body: "Open Claude in your product's folder.", image: REF}
  - {kind: screenshot, title: "Pick a voice", image: REF}
  - {kind: text, title: "Free and *open source*", body: "Search Product Focus Videos on GitHub."}
caption: "Which would you make first?"
hashtags: [buildinpublic, productvideo]
accounts: [instagram, tiktok]
```

- **Kinds:** `cover`, `tip` (numbers itself), `list` (`items:`), `quote` (`author:`), `bridge`, `screenshot` (inside a phone), `app` (needs an icon), `text`.
- **`*stars*`** give 1–3 words the accent colour.
- **Colours** from the brand brain work on the page looks (`magazine-cream`, `editorial-ink`, `clean-note`, `pastel-pop`, `navy-study`, `terracotta-warm`). On the photo looks only the accent changes.
- **Caption:** one or two lines that add something, not a summary. 3–5 hashtags, in `hashtags` only.

## Pictures

- **Product screens are real captures** (`PRODUCT-TYPES.md`), re-checked against what is live today. A phone screen goes on a `screenshot` slide.
- **Fit wide screens to the card first.** The tool crops a picture card to about 5:3 (3:2 on the cover) and cuts words off the sides, and its check doesn't notice:

  ```bash
  bash references/shared/tools/slide_card.sh capture.png card.png F8F1E4 tip          # or: cover
  bash references/shared/tools/slide_card.sh capture.png card.png F8F1E4 tip 800:480:120:60   # crop w:h:x:y first
  ```
- **Bring each one in** with `oss image import card.png`. It prints the name to use as `image:`.
- **Photos:** `oss image search "desk lamp at night"` finds free ones. Use only `cc0`, `pdm` or `by-*` licences, and credit the author in the caption for `by-*`. Record a licence (`oss license REF own`) only when the user told you it's theirs. No faces that seem to recommend the product, no children, no other brands' logos.

## Make it and look at it

```bash
oss new slideshows/first.yaml
oss render typing-product-videos
```

Later changes go in `slideshows/decks/<id>/deck.yaml`; then render again.

**Open `renders/sheet-safe.jpg` yourself, every time.** The red areas are TikTok's buttons and caption. The written check passing is not enough. Go slide by slide:

- the hook reads at thumbnail size;
- no word is cut off, inside the pictures too;
- no important word sits under red;
- each picture fits its slide, and no slide is half empty;
- every claim is true today, and the banned words in `RULES.md` are gone.

Fix, render, look again. Then show the user `renders/sheet.jpg` and ask for changes. `oss preview <id>` makes a page where they can swipe it like a phone.

**Also as a video:** `oss video <id> --seconds 3` writes `renders/video.mp4` (9:16). It has **no sound**. Either the user adds a sound in the app when posting, or you add a voice and composed music (`SOUND.md`, `tools/mix.sh`) and run `check.sh`. Slides hold still longer than a reel should, so for a real reel use `product-focus-reel`.

## Give it to them, or post it

**A folder (the default).** `oss publish <id> --to export --yes` saves the pictures, `caption.txt` and any photo credits in `slideshows/exports/<id>/`. If you exported before and now have fewer slides, export to a new folder (`--out`), because old pictures stay in the old one. Posting from the phone lets them add a trending sound, which can only be picked in the app. On a Mac, `--to photos` puts them in a Photos album instead; ask first.

**Posting for them.** This is the one skill in the pack that can post, and only like this:

1. The user asked for it, and has their own [Appeeky](https://appeeky.com) or [Postiz](https://postiz.com) account with TikTok or Instagram connected. These are other companies' services: the pictures and caption are sent to them, and they may charge. Say so once.
2. The key is already in the environment (`APPEEKY_API_KEY`, or `POSTIZ_API_KEY`). **Never ask for a key in chat, print it or write it to a file.** If it's missing, tell the user how to set it in their own terminal.
3. Run it **without** `--yes`. That posts nothing and shows what would happen:
   `oss publish <id> --to appeeky --when 2026-12-21T18:30:00+05:30`
4. Show the sheet, the caption, the account and the time with its time zone, and ask: "Post this?"
5. Only after a clear yes **to this slideshow**, run the same command with `--yes`. "Looks good" about the slides is not a yes to posting. One yes covers one slideshow. For a week's plan, list every slideshow with its account and time, and get a yes to that list.
6. Report what was sent and when it goes out. If it fails, say so and don't try another route.

For the user's own product on TikTok, suggest `tiktok: {disclosure: own_brand}`. `tiktok: {inbox_draft: true}` sends it to their TikTok inbox, so they can add a sound and post it themselves. Never use `--again` (posts a second copy) or `--scheduled` (posts every waiting slideshow) unless the user asked for exactly that.

## After posting

- Posted from the folder? Set `status: published` in its `deck.yaml` once they say it's up. Version 0.2.0 doesn't do this after an export, and refuses the numbers until it's set.
- A day or more later, ask for the numbers: `oss results record <id> --platform tiktok --views N --likes N --saves N`. `oss insights` compares the slideshows once there are a few.
- Change one thing at a time: the same slides with a new cover tells you about the hook.
- Log it in the brain: the topic, the hook, where it went, the numbers.
- Once the user approves a look, save the theme, colours and slide order in `video-brain/STYLE-LOCK.md`.
