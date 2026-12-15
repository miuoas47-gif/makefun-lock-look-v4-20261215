# Lock the Look v4: One Character, Every Scene

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/miuoas47-gif/makefun-lock-look-v4-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/miuoas47-gif/makefun-lock-look-v4-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A reusable formula for keeping an AI-generated character recognizably the
same person from image to image, no matter how much the setting changes.

Instead of rewriting a prompt from scratch for every scene — and watching
the face, hair, and build drift a little further each time — you define the
character once and reuse that definition everywhere. The entry provides:

- A fill-in character sheet where you record the fixed identity details:
  face shape, hair, eyes, build, signature clothing, and distinguishing
  marks.
- A master prompt template that slots those locked details into any scene
  description, so only the setting, pose, and lighting change between
  generations.
- A negative prompt that steers the model away from the common ways a
  character morphs into someone else.
- A seed and reference-image protocol: how to pick, save, and reuse seeds
  and anchor images so later scenes start from the same identity.
- Worked scene-swap examples showing the same character carried across
  different locations and moods by changing only the scene block.
- A short consistency checklist to run through before accepting a result,
  so drift gets caught early instead of compounding.

Use it for storyboards, comic panels, character sheets, or any series
where the audience needs to recognize one character across many images.

## Run

```bash
python3 main.py
```

No arguments are needed. The script writes `entry.txt` into the directory
named by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to
`./output` when that variable is not set. It is deterministic and exits
with status 0.

## Bounty

This entry was made for the make.fun bounty:
https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976

New to make.fun? You can join with this referral link:
https://make.fun/r/6gvkzysc

## License

MIT. See the `LICENSE` file in this repository.
