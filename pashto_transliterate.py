"""Roman Pashto -> Pashto script transliteration.

A small, dependency-free converter. Roman Pashto spelling varies a lot
between writers, so this tool uses one documented scheme (see README)
plus a dictionary of common words whose script form cannot be derived
letter by letter. Output is a helpful approximation, not a substitute
for a native speaker's proofreading.
"""

import re

# Common words whose Pashto spelling is not predictable from the scheme.
WORDS = {
    "za": "زه", "ta": "ته", "da": "دا", "de": "دی", "di": "دي",
    "pashto": "پښتو", "kabul": "کابل", "afghanistan": "افغانستان",
    "salam": "سلام", "manana": "مننه", "kha": "ښه", "der": "ډېر",
    "kor": "کور", "kitab": "کتاب", "malgari": "ملګری", "malgare": "ملګري",
    "watan": "وطن", "mina": "مینه", "zra": "زړه", "stargi": "سترګې",
    "spogmai": "سپوږمۍ", "lmar": "لمر", "oba": "اوبه", "dodai": "ډوډۍ",
    "chai": "چای", "plara": "پلاره", "mor": "مور", "ror": "ورور",
    "khor": "خور", "zoy": "زوی", "loor": "لور", "khalak": "خلک",
    "khalq": "خلک", "shahar": "ښار", "kali": "کلی", "ghar": "غر",
    "seend": "سیند", "gul": "ګل", "guluna": "ګلونه", "shpa": "شپه",
    "wraz": "ورځ", "sahar": "سهار", "makham": "ماښام", "os": "اوس",
    "sabaa": "سبا", "paroon": "پرون", "wayam": "وایم", "wayi": "وايي",
    "kawam": "کوم", "kawi": "کوي", "zam": "ځم", "zi": "ځي",
    "raza": "راشه", "rasha": "راشه", "zama": "زما", "staa": "ستا",
    "daa": "دا", "hagha": "هغه", "dagha": "دغه", "sa": "څه",
    "cherta": "چېرته", "kala": "کله", "sanga": "څنګه", "wali": "ولې",
    "ho": "هو", "ye": "یې", "yem": "یم", "na": "نه", "ao": "او", "aw": "او", "pa": "په",
    "ke": "کې", "ta2": "ته", "la": "له", "tar": "تر", "pori": "پورې",
}

# Multi-letter tokens, checked before single letters (longest first).
DIGRAPHS = {
    "kh": "خ", "gh": "غ", "ch": "چ", "sh": "ش", "zh": "ژ",
    "ts": "څ", "dz": "ځ", "aa": "ا", "ai": "ای", "au": "او",
    "ei": "ې", "ay": "ای",
}

# Single letters. Capitals stand for Pashto-specific letters:
# T=ټ D=ډ R=ړ N=ڼ S=ښ Z=ږ C=څ J=ځ
LETTERS = {
    "b": "ب", "p": "پ", "t": "ت", "s": "س", "j": "ج", "d": "د",
    "r": "ر", "z": "ز", "f": "ف", "q": "ق", "k": "ک", "g": "ګ",
    "l": "ل", "m": "م", "n": "ن", "w": "و", "h": "ه", "y": "ی",
    "x": "ښ", "c": "څ",
    "T": "ټ", "D": "ډ", "R": "ړ", "N": "ڼ", "S": "ښ", "Z": "ږ",
    "C": "څ", "J": "ځ",
}

# Vowels: short a/i/u are usually unwritten inside a word in Pashto
# script; o and long vowels get a letter.
VOWELS_MEDIAL = {"a": "", "i": "", "u": "", "e": "ې", "o": "و"}
VOWELS_FINAL = {"a": "ه", "i": "ي", "u": "و", "e": "ې", "o": "و"}
VOWELS_INITIAL = {"a": "ا", "i": "اې", "u": "او", "e": "اې", "o": "او"}


def _convert_word(word: str) -> str:
    lower = word.lower()
    if lower in WORDS:
        return WORDS[lower]

    out = []
    i = 0
    n = len(word)
    while i < n:
        two = word[i:i + 2]
        if two.lower() in DIGRAPHS and two == two.lower():
            out.append(DIGRAPHS[two.lower()])
            i += 2
            continue
        ch = word[i]
        low = ch.lower()
        if low in "aiueo" and ch == low:
            if i == 0:
                out.append(VOWELS_INITIAL[low])
            elif i == n - 1:
                out.append(VOWELS_FINAL[low])
            else:
                out.append(VOWELS_MEDIAL[low])
        elif ch in LETTERS:
            out.append(LETTERS[ch])
        elif low in LETTERS:
            out.append(LETTERS[low])
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def transliterate(text: str) -> str:
    """Convert Roman Pashto text to Pashto script."""
    parts = re.split(r"(\W+)", text, flags=re.UNICODE)
    return "".join(
        _convert_word(p) if p and (p[0].isalpha()) else p for p in parts
    )


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print(transliterate(" ".join(sys.argv[1:])))
    else:
        for line in sys.stdin:
            print(transliterate(line.rstrip("\n")))
