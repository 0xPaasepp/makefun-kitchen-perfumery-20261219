import os

ENTRY = """Midnight Coffee-Vanilla, inspired by Black Opium's public notes — 30ml spray, ~25g, 19% strength
Weigh on a 0.1g kitchen scale into a glass beaker:
Top: pear accord 0.4g, pink pepper oil 0.2g
Heart: jasmine absolute 0.6g, orange blossom absolute 0.5g, coffee absolute 1.2g
Base: vanilla absolute 1.0g, patchouli oil 0.4g, cedarwood oil 0.5g
Carrier: perfumer's alcohol (96% ethanol) 20.0g
Method: warm thick absolutes in warm water so they pour. Add base, then heart, then top oils; stir 1 minute. Pour in alcohol slowly, stir, funnel into an amber 30ml spray bottle. Label name and date.
Macerate 14 days in a dark cupboard, shaking daily the first week; deeper by week 4. Spray 1-2 times on pulse points: coffee and vanilla lead, white flowers soften, pear and pink pepper sparkle.
Swap: no orange blossom? Use neroli oil 0.4g.
Safety: patch-test 1 spray on inner elbow, wait 24h; stop if itching or redness. Flammable — keep from flames, kids, pets. Never ingest; avoid eyes and broken skin."""


def main():
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 1000
    assert text.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
