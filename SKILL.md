---
name: handwriting-alphabet-variants
description: >-
  Scans a user-uploaded handwriting sample photo (measuring ink color, stroke
  thickness, slant angle, and cursive connectivity) and generates a multi-page
  handwritten alphabet guide PDF with N natural variants (default 44) of every
  capital (A-Z) and lowercase (a-z) letter.
---

# Handwriting Alphabet Variants Skill

Use this skill whenever a user uploads a handwriting sample and wants to generate an alphabet practice/reference guide with multiple natural variants of each capital (`A-Z`) and lowercase (`a-z`) letter.

## Usage

```bash
pip install -r requirements.txt
python scripts/scan_and_generate.py --sample path/to/handwriting.jpg --variants 44 --out alphabet_guide.pdf
```

## Parameters

- `--sample`: Path to the user's uploaded handwriting photo.
- `--variants`: Number of natural variants to generate per letter (default: `44`).
- `--out`: Output PDF path (default: `alphabet_guide.pdf`).
- `--font`: Optional `.ttf` font path override.
