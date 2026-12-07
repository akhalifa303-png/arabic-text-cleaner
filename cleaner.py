import re


def remove_diacritics(text: str) -> str:
    """Remove Arabic diacritics (Tashkeel) and Tatweel."""
    arabic_diacritics = re.compile(r"[\u064B-\u065F\u0670\u0640]")
    return re.sub(arabic_diacritics, "", text)


def normalize_arabic(text: str) -> str:
    """Standardize Arabic letters (Alef, Teh Marbuta, Alef Maksura, Hamza)."""
    # Alef variants -> Alef (ا)
    text = re.sub(r"[\u0622\u0623\u0625\u0627]", "\u0627", text)
    # Alef Maksura (ى) -> Yeh (ي)
    text = re.sub(r"\u0649", "\u064A", text)
    # Waw with Hamza (ؤ) and Yeh with Hamza (ئ) -> Hamza (ء)
    text = re.sub(r"[\u0624\u0626]", "\u0621", text)
    # Teh Marbuta (ة) -> Reh/Heh (ه)
    text = re.sub(r"\u0629", "\u0647", text)
    return text


def clean_text(text: str, remove_tashkeel: bool = True, normalize: bool = True) -> str:
    """Clean and preprocess Arabic text."""
    if remove_tashkeel:
        text = remove_diacritics(text)
    if normalize:
        text = normalize_arabic(text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


if __name__ == "__main__":
    sample = "  \u0623\u064e\u0647\u0652\u0644\u064b\u0627 \u0648\u064e\u0633\u064e\u0647\u0652\u0644\u064b\u0627 \u0628\u0650\u0643\u064f\u0645\u0652 \u0641\u0650\u064a \u0645\u064e\u0643\u0652\u062a\u064e\u0628\u064e\u0629\u0650 \u0627\u0644\u0646\u0651\u064f\u0635\u064f\u0648\u0635\u0650!  "
    print("Original:", sample)
    print("Cleaned :", clean_text(sample))
