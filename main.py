import os
ENTRY = "Santa's backup reindeer is Sir Prances-When-Available, who only flies if the sleigh has heated seats and nobody says 'quick detour.'"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
print(ENTRY)
# v2: final after draft review against the brief (single line <=160 chars naming Santa's backup reindeer, joke in one breath, original name, economy); 132 characters, within the 160-character gate.
