from fontTools.ttLib import TTFont

OUTPUT_FILE = "AdwaitaLINESeed-Regular.ttf"
NEW_ASCENT = 965
NEW_DESCENT = 285
LINE_GAP = 0

print(f">>> Fixing metrics: {OUTPUT_FILE}")

tt = TTFont(OUTPUT_FILE)

tt["OS/2"].sTypoAscender = NEW_ASCENT
tt["OS/2"].sTypoDescender = -NEW_DESCENT
tt["OS/2"].sTypoLineGap = LINE_GAP
tt["OS/2"].usWinAscent = NEW_ASCENT
tt["OS/2"].usWinDescent = NEW_DESCENT
tt["OS/2"].fsSelection |= 1 << 7

tt["hhea"].ascent = NEW_ASCENT
tt["hhea"].descent = -NEW_DESCENT
tt["hhea"].lineGap = LINE_GAP

tt["post"].isFixedPitch = 1
tt["OS/2"].panose.bProportion = 9

# GPOS（カーニング）テーブルを削除
if "GPOS" in tt:
    del tt["GPOS"]
    print("  GPOS table removed")

# kern テーブルを削除
if "kern" in tt:
    del tt["kern"]
    print("  kern table removed")

tt.save(OUTPUT_FILE)

verify = TTFont(OUTPUT_FILE)
print("\n=== VERIFIED METRICS ===")
print(f"  OS/2 sTypoAscender  = {verify['OS/2'].sTypoAscender}")
print(f"  OS/2 sTypoDescender = {verify['OS/2'].sTypoDescender}")
print(f"  OS/2 sTypoLineGap   = {verify['OS/2'].sTypoLineGap}")
print(f"  OS/2 usWinAscent    = {verify['OS/2'].usWinAscent}")
print(f"  OS/2 usWinDescent   = {verify['OS/2'].usWinDescent}")
print(f"  post isFixedPitch   = {verify['post'].isFixedPitch}")
print(f"  panose bProportion  = {verify['OS/2'].panose.bProportion}")
print(f"\nSuccessfully fixed: {OUTPUT_FILE}")
