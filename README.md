# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Luis-00004/lock-character-20261214/rank.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Luis-00004/lock-character-20261214/reward.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Bounty: https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976

## Entry

> DRIFT BUDGET: action/expression free (story); ONE identity change/shot—base pose OR wardrobe OR lighting—rest verbatim per passport. 1 ANCHOR PASSPORT: 'Miso,round face,teal bob,amber eyes,cream overalls,red scarf,3-head'. Rank silhouette>palette ratio 60%cream/30%teal/10%red>signature prop:scarf. Reference sheet front/side/back+3 faces; lock seed+reference/LoRA+wardrobe/props/background. 2 TEMPLATE: [character:passport]+[action/expression]+[camera lens/angle/move]+[lighting]+[style:flat 2D]+negative:extra limbs,morph,text. Log+match last frame→first frame. 3 VOICE LOCK: 1 profile (pitch/pace/accent); reference line 'Miso,ready!' each time; phoneme check m/p/b pre-lip-sync; dialogue 0.2s post-cut to pre-cut; ambience/music/SFX on action. 4 QC pre-upscale: grayscale silhouette=Miso; face/prop crop vs reference; fail=regen. Upscale 2x, interpolate 24fps, deflicker, artifact fix. Export 1080x1920 H.264, -14 LUFS. FIX: drift>passport/seed; flicker>cut motion; lip>phonemes.

The angle: a drift budget — action and expression stay free (that is the
story), while identity is ranked (silhouette, palette ratio, signature prop)
and each shot may change only one identity variable (base pose, wardrobe, or
lighting), with everything else copied verbatim from the shot passport and
checked by grayscale silhouette and face/prop crops before upscale.

## Run

```sh
python3 main.py
```

Writes the formula (UTF-8, no trailing newline) to `/output/entry.txt`,
creating the output directory if needed. For local testing, pass a path or
set `OUTPUT_PATH`:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

No dependencies beyond the Python 3 standard library.
