# Local voices

Twelve free voices that run on your own computer. No account, no API key, no credits, and you can use
them in commercial videos. They are built on [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
(Apache 2.0). Each voice is an original blend of Kokoro's own voicepacks, tuned for one job in a product
video: a deep hook, a warm narrator, a bright product voice, an Indian English narrator and so on.

**Listen first:** [`voices/all-local-voices.mp3`](../voices/all-local-voices.mp3) plays all twelve reading
the same reel hook, in alphabetical order (flint, granite, harbor, juniper,
marigold, porter, saanjh, sable, sprint, tarang, tarang-hi, zinnia).

## The voices

Pitch is the measured median while reading the hook line. Lower is deeper; a deep male reel voice sits
around 110 to 130 Hz.

| Voice | Sounds like | Good for | Sample | Pitch (Hz) | Recipe (Kokoro voicepacks) |
|---|---|---|---|---|---|
| **granite** | Deep, firm male hook voice (American) | Bold reel hooks; the deepest voice | [listen](../voices/local-granite.mp3) | 110 | `0.35 am_onyx + 0.4 am_michael + 0.25 am_fenrir`, speed 1.0 |
| **harbor** | Deep, warm male narrator (American) | Deep narration, faceless reels, launch videos | [listen](../voices/local-harbor.mp3) | 118 | `0.6 am_michael + 0.25 am_adam + 0.15 am_echo`, speed 0.95 |
| **flint** | Punchy male hook voice (American) | Fast, punchy reel hooks | [listen](../voices/local-flint.mp3) | 123 | `0.5 am_fenrir + 0.3 am_puck + 0.15 am_michael + 0.05 am_onyx`, speed 1.08 |
| **sprint** | Young, energetic male (American) | Reels and Shorts with energy | [listen](../voices/local-sprint.mp3) | 124 | `0.6 am_liam + 0.25 am_fenrir + 0.15 am_puck`, speed 1.1 |
| **porter** | Natural, conversational male (American) | Conversational explainers, walkthroughs | [listen](../voices/local-porter.mp3) | 129 | `0.45 am_adam + 0.35 am_fenrir + 0.2 am_liam`, speed 1.0 |
| **sable** | Smooth, calm male (American) | Calm product videos, onboarding | [listen](../voices/local-sable.mp3) | 163 | `0.8 am_eric + 0.2 am_fenrir`, speed 0.95, +1.4 semitones |
| **marigold** | Bright, warm female (American) | Friendly product videos | [listen](../voices/local-marigold.mp3) | 193 | `0.5 af_heart + 0.3 af_bella + 0.2 af_aoede`, speed 1.03 |
| **juniper** | Mature, reassuring female (American) | Trustworthy product films, investor videos | [listen](../voices/local-juniper.mp3) | 172 | `0.5 af_sarah + 0.3 af_kore + 0.2 af_heart`, speed 0.95 |
| **zinnia** | Energetic female (American) | Upbeat reels and promos | [listen](../voices/local-zinnia.mp3) | 184 | `0.45 af_bella + 0.35 af_nova + 0.2 af_heart`, speed 1.12 |
| **tarang** | Indian English male narrator (English text, Indian timbre) | Indian English narration and explainers | [listen](../voices/local-tarang.mp3) | 126 | `0.6 hm_omega + 0.4 hm_psi`, speed 0.95 |
| **tarang-hi** | Hindi / Hinglish male narrator (Hindi G2P, write Hindi in Devanagari) | Hindi and Hinglish lines | [listen](../voices/local-tarang-hi.mp3) | 123 | `0.6 hm_omega + 0.4 hm_psi`, speed 0.95 |
| **saanjh** | Indian English / Hinglish female (bright, friendly) | Indian English and Hinglish reels | [listen](../voices/local-saanjh.mp3) | 198 | `0.6 hf_alpha + 0.4 hf_beta`, speed 1.0 |

`tarang` reads English text. `tarang-hi` and `saanjh` use Kokoro's Hindi reader: write Hindi in Devanagari;
English words in Latin script in the same line are read in English, so Hinglish works.

## Set up (once)

You need Python 3.10 to 3.12, and ffmpeg for `.mp3` output (`.wav` works without it).

```bash
cd local-voices
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python say.py --list
```

The install is about 1 GB (mostly PyTorch). The first line you make downloads Kokoro-82M (about 330 MB)
from Hugging Face. After that everything runs offline, on the CPU or GPU. A six-second line takes a few
seconds on a laptop CPU. Kokoro uses espeak-ng for words it doesn't know; it comes with the pip install.

## Make a line

```bash
.venv/bin/python say.py "I typed one line, and Claude made all of it." granite hook.mp3
.venv/bin/python say.py "A slower take." harbor take2.wav --speed 0.9
.venv/bin/python say.py --save-pt granite granite.pt   # the blended voicepack, for other Kokoro tools
```

In the skills, say "use a free local voice", or name one ("use granite"). Claude runs `say.py` for every
line, so no voice credits are spent.

## Make your own voice

Copy a recipe in `voices/`, give it a new name, change the voicepacks and weights (they are normalised to
sum to 1), the `speed`, or `pitch_semitones` for a small pitch nudge. Kokoro's voicepacks are listed on its
[model page](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md): `am_` American male, `af_`
American female, `bm_`/`bf_` British, `hm_`/`hf_` Hindi. The ids in the recipes are Kokoro's own
voicepack names, unrelated to any other voice service.

## Licence

This folder is under the **Apache License 2.0** (see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE)),
like Kokoro-82M itself. The rest of the repository is MIT. The voices are original blends: they are not
clones of any person or of any commercial voice, and no third-party recordings were used to make them.
The samples in `voices/local-*.mp3` and `voices/all-local-voices.mp3` were made with these voices and are
covered by the same Apache 2.0 licence.
