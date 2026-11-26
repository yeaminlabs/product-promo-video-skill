# Lessons and fixes

Read when something in the workflow misbehaves.

## anime.js inside HyperFrames
- The adapter seeks every registered instance with ROOT time in ms. A scene starting at 40 s must offset its timeline; `hf-motion.js` reads the start from the scene root's nearest ancestor with `data-start` (the host's `data-composition-src` attribute is gone after mount).
- Only explicitly pushed instances are seeked (`window.__hfAnime.push(...)`); `autoplay: false` always.
- anime does not apply `from` values before a tween starts: hide entering elements in CSS (`opacity: 0`, `transform`) so frame 0 is clean.
- Splitting heading text inside a flex container collapses spaces and stacks words: wrap split words in one inline span and use fixed-width inline-block spacers (already in `hf-motion.js`).

## GSAP and layout
- Never tween `left/top`; use `x/y`. Use `fromTo` inside scenes. Overlapping tweens on one property trigger lint warnings; separate their time ranges.
- A static scene longer than ~3 s triggers `dead_stretch`: add a slow push, a drift, or a glow pulse.
- Text must be ≥ 28 px at 1080p; captions over light screenshots need a fully opaque pill or the contrast check fails.
- Removing elements with line-based filters can leave orphan CSS continuation lines (`css_parse_error`); remove whole rules.

## Audio
- HeyGen catalog search finds music by mood/BPM; extend a short track with `acrossfade` of two sections rather than looping the intro.
- `data-media-start` + long slot on a short file is cut to the media length: check `clip_media_fit` warnings.
- Place a whoosh ~0.4 s (short) or ~0.9 s (cinematic) before the cut; place hits one frame after the picture.
- Synthesised impact: low sine sweep with exponential decay + short high-passed noise burst, limited to −1 dB.

## Iteration with the person
- "Camera effect" may mean the viewfinder HUD (corner brackets, timecode), not zooms: ask or check before removing motion.
- When they say a screenshot "flashes" between scenes, look for a scene's opening establishing shot.
- Hooks work best when the on-screen word is the spoken word ("That's not all" on the Bengali "শুধু তাই নয়").
