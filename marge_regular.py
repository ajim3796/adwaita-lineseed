import fontforge

# --- 設定 ---
OUTLINE_FONT_FILE = "ZENKAKUOUTLINE.TTF"
LATIN_FILE = "AdwaitaMonoNerdFont-Regular.ttf"
JAPANESE_FILE = "LINESeedJP_TTF_Rg.ttf"
OUTPUT_FILE = "AdwaitaLINESeed-Regular.ttf"
FAMILY_NAME = "Adwaita LINE Seed"
STYLE = "Regular"
TARGET_EM = 1000
HALF_WIDTH = 600
FULL_WIDTH = 1200

NEW_ASCENT = 800
NEW_DESCENT = 200

print(f">>> Building {FAMILY_NAME} (EM={TARGET_EM} / Latin:Japanese = 1:2)")

font = fontforge.font()
font.em = TARGET_EM
font.ascent = NEW_ASCENT
font.descent = NEW_DESCENT

print("Step 1: Merging Zenkaku...")
src_zk = fontforge.open(OUTLINE_FONT_FILE)
src_zk.em = TARGET_EM
src_zk.selection.all()
for glyph in list(src_zk.selection.byGlyphs):
    glyph.left_side_bearing = int(glyph.left_side_bearing) + 100
    glyph.width = FULL_WIDTH
font.mergeFonts(src_zk)

print("Step 2: Merging Latin...")
src_en = fontforge.open(LATIN_FILE)
src_en.selection.all()
for glyph in list(src_en.selection.byGlyphs):
    glyph.width = HALF_WIDTH
font.mergeFonts(src_en)

print("Step 3: Merging Japanese (LINE Seed)...")
src_jp = fontforge.open(JAPANESE_FILE)
src_jp.selection.all()
for glyph in list(src_jp.selection.byGlyphs):
    glyph.left_side_bearing = int(glyph.left_side_bearing) + 100
    glyph.width = FULL_WIDTH
font.mergeFonts(src_jp)

print("Step 4: Finalizing Metadata...")
font.familyname = FAMILY_NAME
font.fullname = f"{FAMILY_NAME} {STYLE}"
font.fontname = f"AdwaitaLINESeed-{STYLE}"
font.weight = STYLE

font.generate(OUTPUT_FILE)
print(f"\nStep 4: FontForge generation done: {OUTPUT_FILE}")
print(f"EM={TARGET_EM}, Latin={HALF_WIDTH}, JP={FULL_WIDTH}")
print(">>> Next: run fix_metrics.py with fonttools")
