import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pashto_transliterate import transliterate


def test_common_words():
    assert transliterate("za pashto wayam") == "زه پښتو وایم"
    assert transliterate("salam, sanga ye?") == "سلام, څنګه یې?"
    assert transliterate("kabul der kha de") == "کابل ډېر ښه دی"
    assert transliterate("manana") == "مننه"


def test_digraphs():
    assert transliterate("khwar") == "خور"
    assert transliterate("shpa") == "شپه"


def test_special_capitals():
    assert transliterate("Tapa") == "ټپه"


def test_punctuation_kept():
    assert transliterate("kor.") == "کور."


if __name__ == "__main__":
    test_common_words()
    test_digraphs()
    test_special_capitals()
    test_punctuation_kept()
    print("all tests passed")
