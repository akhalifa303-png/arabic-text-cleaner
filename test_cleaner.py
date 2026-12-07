from cleaner import clean_text, normalize_arabic, remove_diacritics


def test_remove_diacritics():
    assert remove_diacritics("\u0623\u064e\u0647\u0652\u0644\u064b\u0627") == "\u0623\u0647\u0644\u0627"


def test_normalize_arabic():
    assert normalize_arabic("\u0623\u0625\u0622\u0627 \u0649 \u0624\u0626 \u0629") == "\u0627\u0627\u0627\u0627 \u064A \u0621\u0621 \u0647"


def test_clean_text():
    raw = "  \u0623\u064e\u0647\u0652\u0644\u064b\u0627   \u0628\u0650\u0643\u064f\u0645\u0652\u0640!  "
    assert clean_text(raw) == "\u0627\u0647\u0644\u0627 \u0628\u0643\u0645!"
