# arabic-text-cleaner

A lightweight, zero-dependency Python utility for cleaning, normalizing, and preprocessing Arabic text.

## Features

- **Remove Diacritics & Tatweel:** Strips Arabic Tashkeel marks and elongation characters (`Tatweel`).
- **Character Normalization:** Standardizes Alef variants (`\u0622`, `\u0623`, `\u0625`, `\u0627`), Alef Maksura (`\u0649` -> `\u064A`), Hamza forms (`\u0624`, `\u0626` -> `\u0621`), and Teh Marbuta (`\u0629` -> `\u0647`).
- **Whitespace Cleanup:** Collapses repeated spaces/newlines and trims leading/trailing whitespace.

## Usage

```python
from cleaner import clean_text, normalize_arabic, remove_diacritics

raw_text = "  \u0623\u064e\u0647\u0652\u0644\u064b\u0627   \u0628\u0650\u0643\u064f\u0645\u0652\u0640!  "
cleaned = clean_text(raw_text)
print(cleaned)
