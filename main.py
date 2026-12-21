import os

ENTRY = """Good Girl-inspired kitchen perfume (30.0g)
Use cosmetic-grade perfume oils/extracts only; perfumer's alcohol is just the carrier.
Weigh into a clean glass bottle (0.1g scale):
Perfumer's alcohol 24.0g
Almond 0.6g | Coffee 0.8g
Tuberose 0.9g | Jasmine sambac 0.9g
Tonka bean 1.0g | Cacao 0.7g | Vanilla 1.1g
Total 30.0g (20% scent).
Mix in order: 1) alcohol; 2) vanilla, tonka bean, cacao - swirl to blend; 3) tuberose, jasmine sambac; 4) coffee, almond last for the opening. Cap tightly; label date + ingredients.
Macerate/cure: upright in a cool, dark cupboard 3-4 weeks. Roll gently daily in week 1, then leave undisturbed; rest 48 hours after the last roll before use. Check each supplier's max skin-use rate: if lower than its share here, cut that ingredient and top up with alcohol.
Safety: flammable - keep from heat/flames and eyes. Patch-test one drop on inner elbow, wait 24 hours; do not use if redness, itching or burning, or on broken/irritated skin."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
