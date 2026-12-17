import os

ENTRY = """Velvet Espresso Simmer
Need: 18g coffee beans (9g lightly crushed, 9g whole), 1 vanilla pod (3g) split and scraped, 5g cocoa nibs, 7g dark brown sugar, 2g cinnamon stick, 3g dried orange peel (no pith), 0.5g sea salt, 500ml water.
1. Toast beans, cocoa, cinnamon and peel in a dry pan 90 seconds, shaking, until glossy and nutty, never smoking. Crushed beans scent first; whole beans release slowly.
2. Add water, sugar, salt and vanilla shell; simmer barely bubbling, never boil, 15 minutes.
3. Off heat, stir in vanilla seeds; cover 5 minutes to keep it creamy.
4. Pour into a heatproof bowl. Room scent only, never on skin. Add 100ml hot water hourly; remake after 4 hours.
Scent: espresso in vanilla cream, dark cocoa and warm spice with a clean orange lift, like dessert in a hotel lounge."""


def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
