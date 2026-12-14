#!/usr/bin/env python3
"""Lock the Character, Lock the Look — writes the entry formula to /output/entry.txt."""
import os
import sys

ENTRY = "DRIFT BUDGET: action/expression free (story); ONE identity change/shot\u2014base pose OR wardrobe OR lighting\u2014rest verbatim per passport. 1 ANCHOR PASSPORT: 'Miso,round face,teal bob,amber eyes,cream overalls,red scarf,3-head'. Rank silhouette>palette ratio 60%cream/30%teal/10%red>signature prop:scarf. Reference sheet front/side/back+3 faces; lock seed+reference/LoRA+wardrobe/props/background. 2 TEMPLATE: [character:passport]+[action/expression]+[camera lens/angle/move]+[lighting]+[style:flat 2D]+negative:extra limbs,morph,text. Log+match last frame\u2192first frame. 3 VOICE LOCK: 1 profile (pitch/pace/accent); reference line 'Miso,ready!' each time; phoneme check m/p/b pre-lip-sync; dialogue 0.2s post-cut to pre-cut; ambience/music/SFX on action. 4 QC pre-upscale: grayscale silhouette=Miso; face/prop crop vs reference; fail=regen. Upscale 2x, interpolate 24fps, deflicker, artifact fix. Export 1080x1920 H.264, -14 LUFS. FIX: drift>passport/seed; flicker>cut motion; lip>phonemes."


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
