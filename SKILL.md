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

## Workflow

1. **Ask for the handwriting sample**: Have the user upload a photo of their handwriting.
2. **Interactive Noise & Imperfections Sliders (Live Output)**:
   - Present an interactive UI (e.g. via `generative_ui` HTML widget) with:
     - **Noise slider** (`0.0` – `1.0`, controls paper grain, dust specks, and scan artifacts).
     - **Imperfections slider** (`0.0` – `1.0`, controls baseline bounce, letter jitter, and spacing variation).
     - **Live preview canvas** that updates in real time as the user moves the sliders.
3. **Generate Final PDF**:

```bash
pip install -r requirements.txt
python scripts/scan_and_generate.py --sample path/to/handwriting.jpg --variants 44 --noise 0.3 --imperfections 0.3 --out alphabet_guide.pdf
```

## Parameters

- `--sample`: Path to the user's uploaded handwriting photo.
- `--variants`: Number of natural variants to generate per letter (default: `44`).
- `--noise`: Paper/scan noise level from `0.0` to `1.0` (default: `0.3`).
- `--imperfections`: Handwriting jitter/imperfection level from `0.0` to `1.0` (default: `0.3`).
- `--out`: Output PDF path (default: `alphabet_guide.pdf`).
- `--font`: Optional `.ttf` font path override.
