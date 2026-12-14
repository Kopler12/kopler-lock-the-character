"""Write the Lock the Character, Lock the Look formula to /output/entry.txt."""

import os

ENTRY = """LOCK THE LOOK (swap [],keep order)
1 SHEET front/side/back+6 faces+3 poses+palette.ID verbatim every shot,never paraphrase:[Milo,9,round face,amber eyes,teal bob,red clip,mustard hoodie,navy shorts,4-head,flat2D]
2 SHOT [ID]+[action/expression]+[place/props]+[WS/MS/CU+move]+[light time/dir]+[style].Neg:extra fingers/limbs,outfit/hair/eye change,text,morph,flicker
3 LOCK same seed/model/aspect;sheet=char ref,LoRA/adapter.7-.9 if avail;next 1st frame=prev last;outfit/props/bg frozen unless changed on-screen;cut on action,match eyeline
4 SOUND 1 voice/clone(age/pitch/accent/pace),same settings;dialogue first,\u226412 words/shot,animate to it;lip-sync CU,cutaway if mouth drifts;ambience-30dB,music-18dB under speech,SFX on action
5 FINISH gen720p,inpaint hands/face,deflicker,interp24/30fps,upscale2x last;export1080x1920 H.264 12-16Mbps AAC320k -14LUFS
6 FIX drift\u2192ref\u2191motion\u2193;outfit\u2192restate ID+neg;flicker\u2192cfg/denoise\u2193;lips\u2192shorten/re-time.Reject if pause-test fails:known in 1s,frozen"""


# Catatan revisi: kalau pindah tool di tengah proyek, sheet dan ID tetap
# dibawa apa adanya; yang boleh berubah cuma slot aksi dan tempatnya saja.
def main() -> None:
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
