---
name: product-promo-film
description: Build a voiced product promo or explainer film in HyperFrames from real product screenshots, with an anime.js motion layer, connected dot transitions on the beat, two-font headings, emoji/logo feature beats synced to speech, any-language voiceover (incl. Bengali via Gemini TTS) and privacy redaction. Use when asked to make, restyle or re-time a product launch/explainer video, or to match a reference ad's pacing for a product.
example-prompt: Make a 45-second promo for my product like this reference ad, red brand colour, Bengali voiceover, use my real dashboard screenshots and blur any customer names.
---

# Product promo film (HyperFrames)

Outcome: an editable HyperFrames project (root `index.html` + one scene per file in `compositions/`) that plays in the HyperFrames desktop app, passes `npx hyperframes check`, and is rendered only when the person asks.

Read the `hyperframes` skill first (render contract, work loop). This skill adds the decisions that made a promo look premium. Gotchas and fixes: [references/lessons.md](references/lessons.md).

## Workflow

1. **Context.** Find the product's real material before drawing anything: screenshots or a capture script in the product repo, the logo (make a light version for dark grounds), the README for true feature wording. If the person gave a reference video, break it down (shot times, cut rhythm, BPM, music sections) and copy its *structure*, never its music, footage or brand.
2. **Script first.** Write the voiceover as one line per scene in a table (time, on-screen, voice line, meaning) and show it before generating audio. Explainer tone unless asked for a story. No invented stats or customers.
3. **Scaffold.** `npx hyperframes init <dir> --skip-skills`; copy screenshots, logo, SFX into `assets/`. One scene per composition; root holds scene hosts, overlays and audio only.
4. **Motion layer.** Vendor anime.js v4 UMD into `assets/lib/`, copy [scripts/hf-motion.js](scripts/hf-motion.js) there, load both in `index.html` `<head>` after GSAP. In each scene call `hfMotion("<sceneId>", { split: [{ sel: "#title", at: 0 }], shockAt, from, extra(tl, A, root) })` before registering the GSAP timeline. It adds an LED-wall ripple, optional shockwave and letter cascade, and offsets anime.js to the scene's start (HyperFrames seeks anime with ROOT time).
5. **Voice.** HeyGen TTS has no Bengali; use Gemini TTS (`provider: "gemini"`, key requested with the secure key tool). Free tier: 3 requests/min, 10/day per model. Batch several lines per request ("leave a one-second pause between each line"), then cut with [scripts/split_voice.py](scripts/split_voice.py). Fall back to another Gemini TTS model when one model's daily quota is spent. Keep one model/voice for the whole film.
6. **Voice is the clock.** Place each line ~0.15 s after its scene starts; stretch a scene to fit its line (scale motion-heavy scene timings, move exits for holding scenes), shift everything after it, and move the SFX with their scenes. Then snap cuts to the music beat grid (`npx hyperframes beats`), shifting attached audio with each scene.
7. **Connected transitions.** Generate the overlay with [scripts/make_carry.py](scripts/make_carry.py): for every cut give the outgoing focal point and the incoming focal point. A dot on what the eye is watching swells to fill, then shrinks into where the eye must look next. Remove scenes' own entrance wipes that fight it. Soft whoosh into each cut; keep impacts quiet.
8. **Headings.** Two fonts only for headings: a geometric sans (e.g. Outfit 800, bundled) plus one script accent word in the brand colour (e.g. Dancing Script via `@font-face` from `assets/fonts/`). No trailing periods, no "·" separators, no kickers or subtitles unless needed. Product UI text stays as the product shows it.
9. **Feature beats.** When the voice lists features, show one card per feature at the moment it is spoken (read pause positions from the voice file), each with an emoji and, for named third-party apps, their official favicon. Finish on the summary phrase with the cards drawing together.
10. **Privacy.** Replace real customer/server names in rebuilt UI with neutral ones (`web-prod-01`); blur names, IPs, emails and file paths in screenshots with [scripts/redact.py](scripts/redact.py), keeping originals in `assets/shots/orig/`.
11. **Verify after every change.** `npx hyperframes check --json` (fix errors; weigh warnings), then `npx hyperframes snapshot --at <times> --no-end` around what changed and look at the contact sheet. Say that audio timing was placed from the waveform, not heard.
12. **Deliver.** Open `npx hyperframes open .` for the person to review; render (`npx hyperframes render -q delivery`) only when asked. Before editing after they used the app, run `npx hyperframes catch-up .` and re-read changed files.

## Constraints

- Never re-use a reference ad's music or footage; match tempo/structure with a licensed catalog track.
- Ask before paid generation (3D shots, extra TTS on a paid tier).
- Real product screens only for product claims; label illustrative values (example timestamps, pins).
- Keep edits in files the person may also edit in the app: prefer targeted replacements over rewrites, and expect `data-hf-id` attributes in tags when writing regexes.
