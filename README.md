# Pashto Transliterate — پښتو لیک‌بدلون

Convert **Roman Pashto** (Pashto written in English letters, like
`za pashto wayam`) into **Pashto script** (`زه پښتو وایم`).

Many Pashto speakers type in Roman letters on phones because a Pashto
keyboard is not always available. This small, dependency-free Python
tool converts that text back into proper Pashto script, so it can be
read, searched, and archived.

## Usage

```bash
python3 pashto_transliterate.py za pashto wayam
# زه پښتو وایم

echo "salam malgari, sanga ye?" | python3 pashto_transliterate.py
# سلام ملګری, څنګه یې?
```

As a library:

```python
from pashto_transliterate import transliterate
print(transliterate("kabul der kha de"))  # کابل ډېر ښه دی
```

There is also a web demo in `index.html` — open it in a browser, or
visit the GitHub Pages site for this repository.

## Spelling scheme

Roman Pashto has no single standard, so this tool documents one:

| Roman | Script | | Roman | Script |
|---|---|---|---|---|
| kh | خ | | T | ټ |
| gh | غ | | D | ډ |
| ch | چ | | R | ړ |
| sh | ش | | N | ڼ |
| zh | ژ | | S / x | ښ |
| ts / c | څ | | Z | ږ |
| dz / J | ځ | | aa | ا |

Short vowels `a`, `i`, `u` inside a word are usually unwritten in
Pashto script and are dropped; `o` becomes و and final `e` becomes ې.
A built-in dictionary covers common words whose spelling cannot be
derived letter by letter (for example `pashto` → پښتو, `kabul` → کابل).

## Honest limits

This is an approximation. Roman spelling varies between writers, and
some words will come out wrong. The dictionary is the main way to fix
them — contributions of common words with correct spellings are very
welcome (see CONTRIBUTING.md).

## Roadmap

- Grow the common-word dictionary to 1,000+ words
- Optional diacritics (zabar/zer) output
- Reverse conversion: Pashto script → Roman
- A JavaScript package with the same rules

## License

MIT. Maintained by Mohammad Ghalib Sultani (Kabul, Afghanistan).
