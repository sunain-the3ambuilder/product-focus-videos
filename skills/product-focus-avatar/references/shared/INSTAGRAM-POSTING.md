# Posting a reel on Instagram (any product)

Claude never posts a reel. (A slideshow is the one exception, and only after a clear yes: `product-focus-slideshow`.) It hands the founder a finished file and a `POST.md` with everything needed to post it in two minutes. This file says what goes in `POST.md` and what to check first.

## Before the first post: the accounts

Ask once and save the answers in the product kit (`brain/ACCOUNTS.md`):

1. **Which accounts post?** The product's account, a second brand account, the founder's own account. Note each handle and who it's for.
2. **Creator or Business account?** Business accounts can only use Instagram's royalty-free sound library, not trending songs. If a format needs a trending song, the account must be a Creator account (Settings → Account type and tools).
3. **Collabs.** A Collab post shows on two accounts at once. Post from the account that fits the voice (the founder's avatar posts from the founder's account) and invite the other as a collaborator.
4. **Who answers DMs?** A "Comment WORD" CTA only works if someone (or a DM tool) sends the link to every comment.
5. **Posting rhythm.** Ask how often they can really post. Never promise "a new reel every day" in a reel unless they said they will.

## What goes in `POST.md`

```
# [Reel title]
File: [name].mp4 (length, 1080x1920, loudness)
Post on: [account], Collab with [account]. Slot: [day, time, time zone]
Cover: frame [n] or cover.jpg (the hook readable in the grid crop)
Sound: [voice only, don't add a song] or [add this song in the audio picker: name, artist]
Caption:
  [line 1: the hook, under 125 characters so it survives "... more"]
  [2-3 short lines: what the product does, true today]
  [one CTA: Comment WORD and I'll send you the link]
  [3-5 hashtags]
First comment: [optional]
After posting: reply to every WORD comment with the link; check Insights at 48 hours.
Before an ad or paid post: [anything to clear first, e.g. the voice licence]
```

## Rules for the post

- **Named songs are added in Instagram's audio picker when posting,** never baked into the file. A song baked into the file can get the reel muted or blocked. Keep your own composed music and sound effects in the file.
- **Voice-only references stay voice-only.** If the reel copies a voice-only format, write "voice only, don't add a song".
- **One CTA.** Comment a keyword, follow, or the link in bio. Not two.
- **Two versions of the same reel** (for example a mascot version and an avatar version) go out a few days apart, from different accounts, so they don't compete.
- **Hashtags:** 3–5 that describe the topic. No hashtag walls.
- **Run the caption through `ig-human` (or `ig-caption`) if installed,** to remove AI-sounding words. See `SKILL-MAP.md`.
- **Voice licences.** ElevenLabs' free plan is for non-commercial use. Tell the founder to upgrade before a reel runs as an ad or a paid post.

## After posting

At 48 hours, record in the kit's `reels/REELS-LOG.md`: views, average watch time, skip rate (if shown), shares, saves, follows, and comments with the keyword. Compare with the account's median. A reel at 3× or more of the median is a winner: make another in the same format with a new situation. Use `ig-audit` (if installed) when there are 10 or more posted reels to read.
