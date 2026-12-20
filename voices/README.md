# Voice samples

**37 voices: 20 open source and 17 from ElevenLabs.** The file name tells you which is which: **`local-` files are open source** (free, on your computer, fine for commercial use); every other voice is **ElevenLabs** (your own account, its terms).

**▶︎ [Play them all on one page](listen.html)** (clone the repo first, then open the file in your browser)**.** Clicking an MP3 in this folder on GitHub downloads it instead.

## ElevenLabs voices

Seventeen ElevenLabs voices the skills offer as a starting point. Click a file to listen. `all-six.mp3` plays the first six one after another, and `all-hook-voices.mp3` plays the other eleven, all reading the same reel hook, so you can compare them side by side.

| Name | Sample | Sounds like | Good for | voice_id |
|---|---|---|---|---|
| **ameya** | [ameya.mp3](ameya.mp3) | Female, Indian English, energetic | Reels and promos | `ykb88DAudn0qYahWNIXF` |
| **aryan** | [aryan.mp3](aryan.mp3) | Male, Indian English, clear teacher | Step-by-step explainers, Hinglish | `ElIc9v5XQ6ti2wNsviQz` |
| **deepak** | [deepak.mp3](deepak.mp3) | Male, Indian English, confident | Tech, AI and launch videos | `kl7otY2fICBwLVzeNEb6` |
| **mayur** | [mayur.mp3](mayur.mp3) | Male, Indian English, calm narrator | Calm narration, investor videos | `9IAi5SvX5bAamiDIdLdI` |
| **bella** | [bella.mp3](bella.mp3) | Female, American, bright and warm | Friendly product videos | `hpp4J3VqNfWAUOO0d1Us` |
| **sarah** | [sarah.mp3](sarah.mp3) | Female, American, mature and reassuring | Trustworthy product films | `EXAVITQu4vr4xnSDxMaL` |

## Hook voices (all read the same line: "I didn't edit a single frame of this video. I typed one line, and Claude made all of it.")

Pitch is the measured median of each sample: lower is deeper. A deep male reel voice sits around 110 to 130 Hz.

| Name | Sample | Sounds like | Good for | Pitch | voice_id |
|---|---|---|---|---|---|
| **bismil** | [bismil.mp3](bismil.mp3) | Male, Indian English, charismatic creator | Creator reels with personality (the intro reel) | 159 Hz | `RWvWdFMuZr98zFeIHh4p` |
| **brian** | [brian.mp3](brian.mp3) | Male, American, deep and warm | Deep narration, faceless reels | 117 Hz | `nPczCjzI2devNBz1zQrb` |
| **adam** | [adam.mp3](adam.mp3) | Male, American, deep and firm | Bold hooks (deepest default voice) | 112 Hz | `pNInz6obpgDQGcFmaJgB` |
| **ian** | [ian.mp3](ian.mp3) | Male, American, deep and punchy | Fast reel hooks | 121 Hz | `uC1r2TVqMMkHyjSAteKk` |
| **liam** | [liam.mp3](liam.mp3) | Male, American, young and energetic | Reels and Shorts | 125 Hz | `TX3LPaxmHKxFdv7VOQHJ` |
| **chris** | [chris.mp3](chris.mp3) | Male, American, natural, down-to-earth | Conversational explainers | 131 Hz | `iP95p4xoKVk53GoZ742B` |
| **eric** | [eric.mp3](eric.mp3) | Male, American, smooth | Calm product videos | 163 Hz | `cjVigY5qzO86Huf0OWal` |
| **nikhil** | [nikhil.mp3](nikhil.mp3) | Male, Indian English, warm baritone | Cinematic narration, trailers | 162 Hz | `LJzXgvcZP7awSIDkiJSn` |
| **akshay** | [akshay.mp3](akshay.mp3) | Male, Indian English, deep and calm | Relaxed reels, podcasts | 127 Hz | `LI5GStUqX2yyFznzb8TG` |
| **bunty** | [bunty.mp3](bunty.mp3) | Male, Indian English and Hindi, punchy | Hindi and Hinglish skits, reels | 152 Hz | `FZkK3TvQ0pjyDmT8fzIW` |
| **lokesh** | [lokesh.mp3](lokesh.mp3) | Male, Indian English, husky | Documentary narration | 205 Hz | `QcoyYxMZfX69P4DjVwLG` |


**How to use one:** say its name when Claude asks about the voice ("Use sarah"), or write it in a request ("…with the voice mayur"). The same list is in `skills/product-focus-videos/references/shared/voices.json`.

**Good to know:**

- The samples were made with [ElevenLabs](https://elevenlabs.io) (`eleven_v4`): voices by ElevenLabs. They follow ElevenLabs' terms, not this repo's MIT licence. To make new lines in these voices, you need your own ElevenLabs account: the free plan works, and Claude can use it through the ElevenLabs connector or an `ELEVENLABS_API_KEY`.
- `sarah`, `bella`, `brian`, `adam`, `liam`, `chris` and `eric` are ElevenLabs default voices, so every account has them. The others are from the ElevenLabs Voice Library. If your account doesn't show one, search its name in the Voice Library and add it, or ask Claude to use the closest voice you have.
- You don't have to use these. Name any voice you like, use your own recorded voice, or pick one of the free local voices below and spend no credits.
- **Posting rules:** ElevenLabs' free plan is for non-commercial use and asks for attribution. Use a paid plan before you post a video voiced with any of these for a business.

## Open-source voices (free)

Twenty original voices that run on your own computer with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M): no account, no credits, fine for commercial use. `all-local-voices.mp3` plays them all, reading the same hook line. Setup and recipes: [`../local-voices/README.md`](../local-voices/README.md).

| Name | Sample | Sounds like | Good for | Pitch |
|---|---|---|---|---|
| **granite** | [local-granite.mp3](local-granite.mp3) | Deep, firm male hook voice (American) | Bold reel hooks (deepest) | 110 Hz |
| **harbor** | [local-harbor.mp3](local-harbor.mp3) | Deep, warm male narrator (American) | Deep narration, faceless reels, launch videos | 118 Hz |
| **flint** | [local-flint.mp3](local-flint.mp3) | Punchy male hook voice (American) | Fast, punchy reel hooks | 123 Hz |
| **sprint** | [local-sprint.mp3](local-sprint.mp3) | Young, energetic male (American) | Reels and Shorts with energy | 124 Hz |
| **porter** | [local-porter.mp3](local-porter.mp3) | Natural, conversational male (American) | Conversational explainers | 129 Hz |
| **sable** | [local-sable.mp3](local-sable.mp3) | Smooth, calm male (American) | Calm product videos | 163 Hz |
| **marigold** | [local-marigold.mp3](local-marigold.mp3) | Bright, warm female (American) | Friendly product videos | 193 Hz |
| **juniper** | [local-juniper.mp3](local-juniper.mp3) | Mature, reassuring female (American) | Trustworthy product films, investor videos | 172 Hz |
| **zinnia** | [local-zinnia.mp3](local-zinnia.mp3) | Energetic female (American) | Upbeat reels and promos | 184 Hz |
| **tarang** | [local-tarang.mp3](local-tarang.mp3) | Indian English male narrator (English text, Indian timbre) | Indian English narration | 126 Hz |
| **tarang-hi** | [local-tarang-hi.mp3](local-tarang-hi.mp3) | Hindi / Hinglish male narrator (Hindi G2P, write Hindi in Devanagari) | Hindi and Hinglish lines | 123 Hz |
| **saanjh** | [local-saanjh.mp3](local-saanjh.mp3) | Indian English / Hinglish female (bright, friendly) | Indian English and Hinglish reels | 198 Hz |
| **rang** | [local-rang.mp3](local-rang.mp3) | Charismatic creator, male (Indian English) | Creator reels with personality | 154 Hz |
| **toofan** | [local-toofan.mp3](local-toofan.mp3) | Punchy male (Indian English and Hindi) | Punchy reels, Hindi and Hinglish skits | 154 Hz |
| **megh** | [local-megh.mp3](local-megh.mp3) | Warm baritone, male (Indian English) | Cinematic narration, trailers | 157 Hz |
| **dhuan** | [local-dhuan.mp3](local-dhuan.mp3) | Husky documentary male (Indian English) | Documentary narration | 178 Hz |
| **nadi** | [local-nadi.mp3](local-nadi.mp3) | Calm narrator, male (Indian English) | Calm narration, investor videos | 158 Hz |
| **sutra** | [local-sutra.mp3](local-sutra.mp3) | Clear teacher, male (Indian English) | Step-by-step explainers | 157 Hz |
| **shikhar** | [local-shikhar.mp3](local-shikhar.mp3) | Confident tech voice, male (Indian English) | Tech, AI and launch videos | 167 Hz |
| **kesar** | [local-kesar.mp3](local-kesar.mp3) | Energetic female (Indian English) | Reels and energetic promos | 232 Hz |

The `local-*.mp3` samples and `all-local-voices.mp3` were made with these voices and are under the Apache 2.0 licence of `local-voices/`, not ElevenLabs' terms.

Want your own voice instead? See [`../local-voices/clone/README.md`](../local-voices/clone/README.md).
