# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/competitions/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Kopler12/kopler-lock-the-character/rank.svg)](https://make.fun/competitions/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Kopler12/kopler-lock-the-character/reward.svg)](https://make.fun/competitions/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A reusable AI video formula for a short animated story that keeps one
original character recognizable in every shot: an anchor reference sheet
with a verbatim identity line, a slotted shot-prompt template with a
negative prompt, continuity locks (seed, character reference, LoRA/adapter,
frozen outfit/props/background, frame-chained transitions), one constant
voice profile with dialogue-first lip-sync, ambience/music/SFX levels, a
finish pipeline (inpaint, deflicker, frame interpolation, 2x upscale,
export settings), and a troubleshooting checklist with a pause-test reject
rule. The whole formula fits the competition's 1,000-character gate.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (UTF-8, under 1,000 characters).

Built for the make.fun competition
[Lock the Character, Lock the Look](https://make.fun/competitions/u-jackxyz72-lock-the-character-lock-the-look-5384e976).
