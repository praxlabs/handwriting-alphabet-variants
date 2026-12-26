# Handwriting Alphabet Variants

An AI skill & CLI tool that scans a user-uploaded handwriting sample photo and generates a multi-page PDF with **N natural variants** (default `44`) of every **Capital (`A–Z`)** and **Lowercase (`a–z`)** letter.

## Features
- **Handwriting Sample Scanner**: Measures ink color, stroke thickness, slant angle, and cursive connectivity from an uploaded image.
- **Natural Variant Generator**: Applies per-character baseline bounce, slight slant/size jitter, and spacing variation so every variant of `A–Z` and `a–z` looks naturally handwritten.
- **AI Skill Ready**: Includes `SKILL.md` for direct use in agentic coding/assistant workflows.

## Quick Start

```bash
pip install -r requirements.txt
python scripts/scan_and_generate.py --sample sample.jpg --variants 44 --out alphabet_guide.pdf
```
