import os

TEXT = """Kitchen Perfumery: inspired by La Vie Est Belle — an original blend from its public notes, not the proprietary formula. Makes 100g.
Need: note fragrance oils, perfumer's alcohol, jug, kitchen scale, dark spray bottle.
Top: blackcurrant 1g, pear 2g. Heart: iris 2g, jasmine 2g, orange blossom 1g. Base: praline 3g, vanilla 3g, patchouli 2g, tonka bean 1g. Perfumer's alcohol 80g.
1) Jug on scale, tare to 0. 2) Add base oils, then heart, then top, taring after each. 3) Pour alcohol in slowly; stir 1 minute. 4) Funnel into the dark bottle; cap tight. 5) Macerate 14 days cool and dark, shake gently daily — sharp alcohol softens as sweet praline-vanilla settles under the fruity top. 6) Rest 2 days, then spray.
Patch test first: spray inner wrist, wait 24 hours, don't use if skin reacts."""

assert 1 <= len(TEXT) <= 800, len(TEXT)

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
print(len(TEXT))
