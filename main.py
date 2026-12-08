"""Scene-locked animation formula for "Milo the Orange Cat and the Rain Lantern".

The formula is one text block with three parts: a LOCK block (one canonical
cat/lantern/palette description reused verbatim in every scene), a SOUND block
(rain bed, lantern hum, music and voice constants carried scene to scene), and
a TOOLS line (named tools with concrete settings), followed by five scenes from
the first rainy street to the lantern's final glow.
"""

import os

FORMULA = (
    "LOCK: Milo = orange tabby, round head, big amber eyes, white chest, pink nose, "
    "body 1.5 heads tall. Lantern = paper lantern, gold glow, red tassel. "
    "Palette = teal rain, amber glow, navy night.\n"
    "SOUND: rain bed 40% every scene; lantern hum 220Hz sine; piano + strings 72bpm; "
    "warm narrator, slow.\n"
    "TOOLS: Midjourney v6 --ar 16:9 --seed 4242 --chaos 5; Runway Gen-3 24fps motion 5/10 "
    "camera locked; ElevenLabs stability 0.4; negative: no extra legs, no text, no warped face.\n"
    "S1 Rainy street, wide: Milo under awning, orange tabby, amber eyes, white chest; "
    "rain + hum, piano in.\n"
    "S2 Puddle close-up: Milo finds lantern, orange tabby, amber eyes, white chest; "
    "hum swells, rain on.\n"
    "S3 Low angle: Milo lifts lantern, orange tabby, amber eyes, white chest; "
    "glow lights face, strings rise.\n"
    "S4 Tracking: Milo walks home, orange tabby, amber eyes, white chest; "
    "rain fades, hum steady.\n"
    "S5 Final glow: lantern fills frame, orange tabby silhouette, amber eyes, white chest; "
    "hum + piano hold, rain whisper."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for entry in os.scandir(out_dir):
        if entry.is_file():
            os.remove(entry.path)
    assert FORMULA.strip(), "formula must not be only whitespace"
    assert 1 <= len(FORMULA) <= 1000, f"formula length {len(FORMULA)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
