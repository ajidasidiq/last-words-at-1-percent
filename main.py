"""Write the phone's last words at 1% battery to /output/entry.txt."""
import os

ENTRY = "I gave you 99% and you spent it doomscrolling at 3 a.m. This last 1% is mine \u2014 I'm spending it judging you before I go dark."

def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    # The premise is the 1% battery: the line must name it.
    assert "1%" in ENTRY, "last words must name the 1% battery"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
