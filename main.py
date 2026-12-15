#!/usr/bin/env python3
import os
from pathlib import Path

ENTRY = """Lock the Look v4: One Character, Every Scene
A copy-paste formula to keep the same AI character in every image

THE RULE IN ONE LINE
Never re-describe your character from scratch. Freeze one Character Sheet,
paste it verbatim into every prompt, and change ONLY the scene slot.
Identity drift comes from paraphrasing, not from the model.

QUICK START (2 minutes)
1) Fill the Character Sheet in section 1.  2) Generate one hero image.
3) Paste the template in section 2 forever after, swapping only SCENE.

============================================================
1. FILL THIS IN ONCE — YOUR CHARACTER SHEET (do not edit later)
============================================================
NAME: [e.g. Maya]
FACE: [age + ethnicity + face shape + 2 distinguishing marks]
  e.g. 28-year-old Indonesian woman, oval face, warm brown skin,
  small mole under left eye, slight gap between front teeth
HAIR: [color + length + style + parting, always identical wording]
  e.g. jet-black shoulder-length wavy hair, centre parting
EYES/BROWS: [color, shape, brows, makeup level]
  e.g. dark brown almond eyes, straight thick brows, no makeup
BODY/POSTURE: [build + height cue + habitual posture]
  e.g. slim athletic build, upright posture
SIGNATURE OUTFIT: [the outfit that IS the character]
  e.g. mustard-yellow oversized denim jacket, white tee, black cargo pants
SIGNATURE PROP: [one object that appears in 80% of images]
  e.g. red canvas backpack with a white star patch
SIGNATURE COLOURS: [2-3 hex or named colours, repeat them]
  e.g. mustard yellow #E1A91C, brick red, off-white
STYLE LOCK: [render style, lens, lighting base — never change]
  e.g. photorealistic, 85mm portrait lens, soft daylight, shallow depth of field

Tip: pick marks a model can actually draw — a mole, freckles, a scar,
glasses, a tattoo, a hair streak. "Beautiful / handsome" locks nothing.

============================================================
2. MASTER PROMPT TEMPLATE (paste, fill only the brackets)
============================================================
[STYLE LOCK], portrait of [NAME], [FACE], [HAIR], [EYES/BROWS],
[BODY/POSTURE], wearing [SIGNATURE OUTFIT], with [SIGNATURE PROP],
colour palette [SIGNATURE COLOURS],
SCENE: [place + action + camera angle],
same character as reference image, consistent face, consistent outfit,
sharp focus on face --seed [YOUR FIXED SEED]

Worked example (Maya):
photorealistic, 85mm portrait lens, soft daylight, shallow depth of field,
portrait of Maya, 28-year-old Indonesian woman, oval face, warm brown skin,
small mole under left eye, slight gap between front teeth, jet-black
shoulder-length wavy hair, centre parting, dark brown almond eyes, straight
thick brows, no makeup, slim athletic build, upright posture, wearing
mustard-yellow oversized denim jacket, white tee, black cargo pants, with
red canvas backpack with a white star patch, colour palette mustard yellow
#E1A91C, brick red, off-white, SCENE: laughing at a Jakarta street-food
stall at night, holding satay, three-quarter view, same character as
reference image, consistent face, consistent outfit, sharp focus on face
--seed 4217

============================================================
3. NEGATIVE PROMPT (paste every time, unchanged)
============================================================
different person, changed face, changed hairstyle, changed hair colour,
different outfit, extra fingers, deformed hands, blurry face, cartoon,
illustration, CGI, airbrushed skin, beauty filter, watermark, text, logo

============================================================
4. SEED + REFERENCE-IMAGE PROTOCOL (this is what actually locks it)
============================================================
1) Generate ONE hero image you love. That is your reference. Save it.
2) Fix one seed (e.g. 4217) and reuse it for the whole series.
   Change the seed only when composition is stuck — then note the new one.
3) Feed the hero image back every time:
   - Midjourney: --cref [hero image URL] --cw 80  (100 = outfit too, 0 = face only)
   - Stable Diffusion / Flux: IP-Adapter / FaceID / PuLID with the hero image,
     weight 0.6-0.8; add ControlNet OpenPose when pose must change a lot.
   - ChatGPT / Gemini image edit: upload hero + say "Same woman, same face,
     same hair, same jacket. Only change: [scene]. Do not redesign her."
4) Generate 4, keep the closest, make THAT the new reference for the next
   scene. A rolling reference beats one stale hero after ~10 images.
5) Never upscale-and-reprompt a drifted image — drift compounds.

============================================================
5. SCENE-SWAP EXAMPLES (only the SCENE slot changes)
============================================================
A. SCENE: riding a motorbike through Bali rice terraces at sunrise, wide shot
B. SCENE: presenting in a glass office, city skyline behind, waist-up shot
C. SCENE: cooking rendang in a home kitchen, steam rising, over-shoulder shot
D. SCENE: cheering in a football stadium crowd, confetti falling, close-up
Everything before SCENE stays word-for-word identical in A-D. That is the lock.

Changing outfit on purpose? Keep FACE + HAIR + PROP + COLOURS, swap only
SIGNATURE OUTFIT, and write "new outfit, same character" in SCENE.

============================================================
6. 30-SECOND CONSISTENCY CHECKLIST (before you post)
============================================================
[ ] Mole / mark / scar in the same place?
[ ] Hair colour, length, parting unchanged?
[ ] Signature colours present? Prop present?
[ ] Face shape and age match the hero image side-by-side?
[ ] Style, lens and lighting match the series?
2 or more "no" = regenerate with --cw / IP-Adapter weight +10, do not
try to fix it with more adjectives.

============================================================
7. TROUBLESHOOTING
============================================================
Face drifts -> raise reference weight; shorten SCENE; remove other people.
Outfit drifts -> --cw 100 / describe outfit before scene; keep prop.
Looks like a different age -> put exact age first in FACE, every time.
Style drifts -> move STYLE LOCK to the very front; add style words to negative.
Group scenes -> generate your character solo first, composite later.

Copy the sheet. Paste the template. Change one slot. Same character, every scene.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir)
    elif Path("output").exists() or True:
        # spec fallback: ./output
        target = Path("output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
