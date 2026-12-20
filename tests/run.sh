#!/usr/bin/env bash
# Tests for the Product Focus Videos pack. Run from the repo root:  bash tests/run.sh
# Needs bash, python3 and git. Node is used only if it is installed (to syntax-check the JS tools).
set -u
cd "$(dirname "$0")/.."
ROOT="$PWD"
PASS=0; FAIL=0
ok()   { PASS=$((PASS+1)); printf '  ✓ %s\n' "$1"; }
bad()  { FAIL=$((FAIL+1)); printf '  ✗ %s\n' "$1"; }
check() { if eval "$2" >/dev/null 2>&1; then ok "$1"; else bad "$1"; fi; }

echo "1. Skills"
python3 - <<'PY' && ok "every skill: name matches its folder, description present and under 1024 characters" || bad "skill front matter"
import re, pathlib, sys
bad = []
for s in sorted(pathlib.Path("skills").iterdir()):
    t = (s / "SKILL.md").read_text()
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    if not m: bad.append(f"{s.name}: no front matter"); continue
    fm = dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)
    name = fm.get("name", "").strip(); desc = fm.get("description", "").strip()
    if name != s.name: bad.append(f"{s.name}: name {name!r}")
    if not desc or len(desc) > 1024: bad.append(f"{s.name}: description length {len(desc)}")
    # 20 Dec 2026: a plain (unquoted) YAML value can't hold ": " or " #", or start with a YAML sign. Two skills had ": " and broke on GitHub.
    for key, v in ((k.strip(), v.strip()) for k, v in fm.items()):
        if v[:1] not in "\"'" and (": " in v or v.endswith(":") or " #" in v or v[:1] in "[]{}&*!|>%@`,#?-"): bad.append(f"{s.name}: {key} is not valid YAML, reword or quote it")
for b in bad: print("    " + b)
sys.exit(1 if bad else 0)
PY
python3 - <<'PY' && ok "every skill ships the same references/shared and references/templates" || bad "shared copies differ"
import pathlib, sys, hashlib
def tree(d):
    return sorted((p.relative_to(d).as_posix(), hashlib.sha1(p.read_bytes()).hexdigest()) for p in d.rglob("*") if p.is_file())
skills = sorted(pathlib.Path("skills").iterdir())
for part in ("shared", "templates"):
    ref = tree(skills[0] / "references" / part)
    for s in skills[1:]:
        if tree(s / "references" / part) != ref:
            print(f"    {s.name}/references/{part} differs"); sys.exit(1)
PY
python3 - <<'PY' && ok "the router's format files match the format skills" || bad "router format files out of date"
import pathlib, sys
pairs = {"instagram-reel": "product-focus-reel", "linkedin-x": "product-focus-linkedin-x", "pitch": "product-focus-pitch",
         "product": "product-focus-product-video", "founder-edit": "product-focus-founder-edit", "strategy": "product-focus-strategy",
         "cast": "product-focus-cast", "avatar": "product-focus-avatar", "ugc": "product-focus-ugc", "slideshow": "product-focus-slideshow",
         "replicate": "product-focus-replicate", "research": "product-focus-research", "kit": "product-focus-kit"}
fdir = pathlib.Path("skills/product-focus-videos/references/formats")
errs = []
for f, s in pairs.items():
    body = pathlib.Path(f"skills/{s}/SKILL.md").read_text().split("---", 2)[2].lstrip("\n")
    if not (fdir / f"{f}.md").exists() or (fdir / f"{f}.md").read_text() != body: errs.append(f)
router = pathlib.Path("skills/product-focus-videos/SKILL.md").read_text()
for f in pairs:
    if f"references/formats/{f}.md" not in router: errs.append(f"route to {f}")
for e in errs: print("    " + e)
sys.exit(1 if errs else 0)
PY
python3 - <<'PY' && ok "every guide, template and tool the skills mention exists" || bad "a skill mentions a file that isn't there"
import pathlib, re, sys
base = pathlib.Path("skills/product-focus-videos/references")
names = {p.name for p in base.rglob("*") if p.is_file()} | {p.relative_to(base).as_posix() for p in base.rglob("*")}
missing = set()
# files that belong to other skills (named in SKILL-MAP.md) or to the repo root
OTHER_SKILLS = {"templates/brand-brain.md"}
ROOT_FILES = {p.name for p in pathlib.Path(".").glob("*.md")}
for md in pathlib.Path("skills").rglob("*.md"):
    for ref in re.findall(r"`((?:references/)?(?:shared|templates)/[A-Za-z0-9_./-]+)`", md.read_text()):
        r = ref.replace("references/", "", 1).rstrip("/")
        if r.endswith("...") or r in OTHER_SKILLS: continue
        if r not in names: missing.add(f"{md}: {ref}")
    for ref in re.findall(r"`([A-Z][A-Z-]+\.md)`", md.read_text()):
        if ref not in names and ref not in ROOT_FILES and not ref.startswith(("BRAND-BRAIN.md", "STYLE-LOCK.md", "START-HERE.md", "STARTER-PROMPT.md", "POST.md",
            "PLAYBOOK.md", "BREAKDOWNS.md", "REELS-LOG.md", "ASSETS.md", "DECISION-LOG.md", "OPEN-ITEMS.md", "ACCOUNTS.md", "VOICE.md", "CAST.md", "SKILL.md")):
            missing.add(f"{md}: {ref}")
for m in sorted(missing): print("    " + m)
sys.exit(1 if missing else 0)
PY

echo "2. Tools"
T=skills/product-focus-videos/references/shared/tools
for f in "$T"/*.py; do check "python compiles: $(basename "$f")" "python3 -m py_compile '$f'"; done
for f in "$T"/*.sh install.sh tests/run.sh; do check "bash syntax: $(basename "$f")" "bash -n '$f'"; done
if command -v node >/dev/null; then for f in "$T"/*.js "$T"/*.mjs; do check "node syntax: $(basename "$f")" "node --check '$f'"; done; fi
check "voices.json is valid JSON" "python3 -c 'import json;json.load(open(\"$T/../voices.json\"))'"
rm -rf "$T/__pycache__"
for f in local-voices/*.py local-voices/clone/*.py; do check "python compiles: local-voices/$(basename "$f")" "python3 -m py_compile '$f'"; done
rm -rf local-voices/__pycache__ local-voices/clone/__pycache__
check "every local voice recipe is valid and has a sample" "python3 -c '
import json,glob,os
for f in glob.glob(\"local-voices/voices/*.json\"):
    r=json.load(open(f)); assert r[\"mix\"] and r[\"lang_code\"] and r[\"speed\"], f
    assert os.path.exists(\"voices/local-\"+r[\"name\"]+\".mp3\"), r[\"name\"]
'"
check "voices.json lists exactly the local voices" "[ \"\$(python3 -c 'import json;print(\" \".join(sorted(json.load(open(\"$T/../voices.json\"))[\"local\"][\"voices\"])))')\" = \"\$(ls local-voices/voices | sed 's/.json\$//' | sort | tr '\n' ' ' | sed 's/ \$//')\" ]"
check "voices/listen.html plays every voice in voices.json" "python3 -c '
import json
d=json.load(open(\"$T/../voices.json\")); h=open(\"voices/listen.html\").read()
for n in d[\"voices\"]: assert \"\\\"\"+n+\".mp3\\\"\" in h, n
for n in d[\"local\"][\"voices\"]: assert \"\\\"local-\"+n+\".mp3\\\"\" in h, n
'"
check "say_clone.py refuses to run without --voice-owner" "! python3 local-voices/clone/say_clone.py x y z.wav"
check "no cloned voice or recording is included" "[ -z \"\$(find local-voices -name '*.mp3' -o -name '*.wav' -o -name '*.m4a')\" ]"
check "say.py --list works without the model" "python3 local-voices/say.py --list | grep -q granite"
check "local-voices keeps its Apache licence and Kokoro notice" "grep -q 'Apache License' local-voices/LICENSE && grep -q 'Kokoro-82M' local-voices/NOTICE && grep -q 'Apache' LICENSE"

check "the slideshow skill pins its tool's version everywhere" "grep -q 'open-slideshow@0.2.0' skills/product-focus-slideshow/SKILL.md && ! grep -rhoE '@appeeky/open-slideshow(@[a-z0-9.]+)?' skills README.md START-PROMPT.md | grep -qv '@0.2.0\$'"
check "the slideshow skill posts only after a clear yes" "grep -q 'Run it \*\*without\*\* .--yes' skills/product-focus-slideshow/SKILL.md && grep -q 'Only after a clear yes' skills/product-focus-slideshow/SKILL.md"
check "slide_card.sh refuses a bad colour" "! bash '$T/slide_card.sh' README.md x.png notacolour"
if command -v ffmpeg >/dev/null; then
  TMP="$(mktemp -d)"
  ffmpeg -v error -y -f lavfi -i color=c=red:s=1600x200 -frames:v 1 "$TMP/wide.png" 2>/dev/null
  check "slide_card.sh fits a wide screen to 5:3 without cutting it" "bash '$T/slide_card.sh' '$TMP/wide.png' '$TMP/card.png' F8F1E4 && [ \"\$(ffprobe -v error -show_entries stream=width,height -of csv=p=0 '$TMP/card.png')\" = 1500,900 ]"
  ffmpeg -v error -y -f lavfi -i color=c=red:s=270x480:d=4 -f lavfi -i sine=d=4 -shortest "$TMP/still.mp4" 2>/dev/null
  check "check.sh fails a still, quiet video" "[ -f '$TMP/still.mp4' ] && ! bash '$T/check.sh' '$TMP/still.mp4' 1"
  rm -rf "$TMP"
fi

echo "3. Installer"
TMP="$(mktemp -d)"
check "installer lists exactly the skills in skills/" "diff <(grep -o '^SKILLS=(.*)' install.sh | tr -d '()' | sed 's/SKILLS=//' | tr ' ' '\n' | sort) <(ls skills | sort)"
check "installs into a project folder" "bash install.sh --project '$TMP' --yes --start none"
check "all skills installed for Claude Code" "[ \$(ls '$TMP/.claude/skills' | wc -l) -eq \$(ls skills | wc -l) ]"
check "all skills installed for Agent Skills tools" "[ \$(ls '$TMP/.agents/skills' | wc -l) -eq \$(ls skills | wc -l) ]"
check "uninstall removes them" "bash install.sh --project '$TMP' --uninstall --yes && [ -z \"\$(ls '$TMP/.claude/skills' 2>/dev/null)\" ]"
rm -rf "$TMP"

echo "4. Docs"
for s in $(ls skills); do
  check "README names /$s" "grep -q '/$s' README.md"
  check "START-PROMPT.md or README has a prompt for $s" "grep -q '$s' START-PROMPT.md || grep -q '$s' README.md"
  check "all-in-one file includes $s" "grep -q 'name: $s' PRODUCT-FOCUS-VIDEOS-ALL-IN-ONE.md"
done
check "README has the one-line install" "grep -q 'contents/install.sh' README.md"
check "README explains websites and mobile apps" "grep -qi 'website or web app' README.md && grep -qi 'mobile app' README.md"
check "LICENSE keeps the likeness and voice exclusions" "grep -q \"author's likeness\" LICENSE && grep -q 'ElevenLabs' LICENSE"

echo "5. Scenarios (each edge case is handled somewhere)"
while IFS=$'\t' read -r name file phrase; do
  case "$name" in ''|\#*) continue ;; esac
  check "$name" "grep -qF -- \"$phrase\" 'skills/product-focus-videos/references/$file'"
done < tests/scenarios.tsv

echo "6. Privacy"
check "no .env or key files" "[ -z \"\$(git ls-files 2>/dev/null | grep -E '(^|/)\\.env|credentials\\.json|\\.pem\$')\" ]"
check "no API keys in tracked text" "! git grep -qE 'sk_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY' -- . ':!tests/run.sh'"
check "no file over 50 MB" "[ -z \"\$(find . -path ./.git -prune -o -type f -size +50M -print)\" ]"

echo
echo "$PASS passed, $FAIL failed"
[ "$FAIL" -eq 0 ]
