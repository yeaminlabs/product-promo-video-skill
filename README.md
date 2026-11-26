# Product Promo Video Skill for Claude Code & AI Agents (HyperFrames)

**Turn product screenshots into a voiced, beat-synced promo or explainer video with an AI coding agent.** An open-source Agent Skill for Claude Code, Codex and other skill-aware agents that builds a premium SaaS launch film in [HyperFrames](https://hyperframes.heygen.com) (HTML → MP4): anime.js motion, connected transitions locked to the music beat, multilingual voiceover (Bengali included), emoji and logo feature beats synced to speech, and automatic privacy blurring.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](LICENSE)
![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Claude%20Code%20%7C%20Codex-black)
![HyperFrames](https://img.shields.io/badge/Renders%20with-HyperFrames-e8231a)
![anime.js](https://img.shields.io/badge/Motion-anime.js%20v4%20%2B%20GSAP-ff3b30)

> If this saves you a day of motion design, please ⭐ star the repo so other builders can find it.

---

## What it does

Ask your agent something like:

> *"Make a 45-second promo for my product like this reference ad, red brand colour, Bengali voiceover, use my real dashboard screenshots and blur any customer names."*

The skill guides the agent through a proven workflow and produces an **editable HyperFrames project** you can scrub, tweak and render to MP4:

| Feature | What you get |
|---|---|
| 🎬 **Real product UI** | Your screenshots and logo, not invented dashboards. Feature wording taken from your README. |
| ✨ **anime.js motion layer** | LED-wall ripples, shockwaves and letter-by-letter heading cascades in every scene, correctly time-offset for HyperFrames' seek model. |
| 🔴 **Connected transitions** | A dot on whatever the viewer is watching swells to fill the frame, then shrinks into the next scene's focal point. Smooth, mellow and eye-catching. |
| 🥁 **Beat-locked cuts** | Scene changes snapped to the music's BPM grid; SFX and voice move with their scenes. |
| 🗣️ **Multilingual voiceover** | Gemini TTS for languages other providers lack (e.g. **Bengali / বাংলা**), with rate-limit batching and an automatic line splitter. |
| ⏱️ **Voice-as-clock timing** | Scenes stretch to fit each spoken line, so picture and speech always match. |
| 🅰️ **Two-font headings** | A clean geometric sans plus one handwritten script accent in your brand colour; no AI-slop punctuation. |
| 📦 **Feature beats synced to speech** | Emoji and official app favicons pop in the moment each feature is spoken, then draw together on the summary line. |
| 🔒 **Privacy redaction** | Blurs server names, IPs, emails and file paths in screenshots; swaps real names for neutral ones in rebuilt UI. |
| ✅ **Checks every step** | Runs `hyperframes check` and frame snapshots after each change; renders only when you ask. |

## Install

The skill lives in [`skills/product-promo-film`](skills/product-promo-film).

**Claude Code**
```bash
git clone https://github.com/yeaminlabs/product-promo-video-skill.git
cp -R product-promo-video-skill/skills/product-promo-film ~/.claude/skills/
```

**Codex / other agents using `~/.agents/skills`**
```bash
cp -R product-promo-video-skill/skills/product-promo-film ~/.agents/skills/
```

Then start a new agent session and ask for a product promo video.

### Requirements
- Node.js 18+ and [`ffmpeg`](https://ffmpeg.org) on your PATH
- [HyperFrames CLI](https://hyperframes.heygen.com) (`npx hyperframes`); the official `hyperframes` skill is recommended alongside this one
- [anime.js v4](https://animejs.com) (vendored into your project by the workflow)
- Optional: a Gemini API key for non-English voiceover; a HeyGen sign-in for the music catalog

## How it works

1. **Context**: finds your real screenshots, logo and README wording; breaks down a reference video's structure (never copying its music or footage).
2. **Script first**: writes the voiceover as a scene-by-scene table for your approval.
3. **Scaffold**: one HyperFrames scene per file.
4. **Motion**: adds [`hf-motion.js`](skills/product-promo-film/scripts/hf-motion.js) for the anime.js layer.
5. **Voice**: records with batching, splits with [`split_voice.py`](skills/product-promo-film/scripts/split_voice.py).
6. **Timing**: lets the voice set scene lengths, then snaps cuts to the beat.
7. **Transitions**: generates connected cuts with [`make_carry.py`](skills/product-promo-film/scripts/make_carry.py).
8. **Polish**: two-font headings, speech-synced feature beats, redaction with [`redact.py`](skills/product-promo-film/scripts/redact.py).
9. **Verify and deliver**: checks, snapshots, opens the project for review, renders on request.

Known pitfalls and fixes are in [`references/lessons.md`](skills/product-promo-film/references/lessons.md).

## Included scripts

| Script | Purpose |
|---|---|
| `hf-motion.js` | Shared anime.js layer: LED-wall ripple, shockwave, letter cascade, scene time offset |
| `make_carry.py` | Generates the connected dot-to-fill-to-dot transition overlay from a list of cuts |
| `split_voice.py` | Cuts one grouped TTS take back into separate lines at the pauses |
| `redact.py` | Blurs private regions in screenshots with ffmpeg |

## FAQ

**Can I use this to make a SaaS launch video, product demo, app teaser or explainer?** Yes; that is what it's for. It works for any product with screenshots.

**Does it support languages other than English?** Yes. It was built and tested with a Bengali voiceover; any language your TTS provider supports works.

**Will it copy a competitor's ad?** No. It copies a reference's pacing and structure only, and uses licensed music.

**Do I need to know motion design?** No. The agent follows the workflow; you review in the HyperFrames app and ask for changes in plain language.

## Contributing

Issues and pull requests are welcome: new transition styles, more TTS providers, vertical (9:16) presets.

## License

[MIT](LICENSE). anime.js, GSAP, HyperFrames, Claude, and all product names and logos belong to their respective owners.

---

<sub>Keywords: AI video generator, product promo video, explainer video, SaaS launch video, Claude Code skill, agent skills, Codex skill, HyperFrames, HTML to MP4, anime.js, GSAP, motion graphics, kinetic typography, beat sync, text to speech, Bengali TTS, Gemini TTS, programmatic video, video automation.</sub>
