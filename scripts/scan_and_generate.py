import argparse
import os
import string
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def analyze_sample(image_path: str) -> dict:
    """Analyze ink color, stroke width, and slant angle from a handwriting photo."""
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    thresh = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 25, 12
    )

    # Estimate dominant ink color
    ink_pixels = img[thresh > 0]
    if len(ink_pixels) > 0:
        median_bgr = np.median(ink_pixels, axis=0).astype(int)
        ink_rgb = (int(median_bgr[2]), int(median_bgr[1]), int(median_bgr[0]))
    else:
        ink_rgb = (30, 30, 34)

    # Estimate slant angle via moments on connected components
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    angles = []
    for c in contours:
        if 20 < cv2.contourArea(c) < 2000:
            m = cv2.moments(c)
            if m["mu02"] > 1e-3:
                skew = m["mu11"] / m["mu02"]
                angles.append(np.degrees(np.arctan(skew)))
    slant_deg = float(np.clip(np.median(angles) if angles else 0.0, -10.0, 14.0))

    return {"ink_rgb": ink_rgb, "slant_deg": slant_deg}


def load_font(font_path: str | None, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [font_path] if font_path else []
    candidates += [
        r"C:\Windows\Fonts\seguisb.ttf",
        r"C:\Windows\Fonts\arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in candidates:
        if p and os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def render_alphabet_pdf(
    out_pdf: str,
    variants: int = 44,
    ink_rgb: tuple[int, int, int] = (30, 30, 34),
    slant_deg: float = 0.0,
    noise: float = 0.3,
    imperfections: float = 0.3,
    font_path: str | None = None,
    seed: int = 42,
) -> None:
    rng = np.random.default_rng(seed)
    W, H = 1240, 1754  # A4 at 150 DPI
    margin_x, margin_y = 90, 90
    base_font = load_font(font_path, 36)
    title_font = load_font(font_path, 42)
    jitter_y = max(1, int(round(1 + imperfections * 6)))
    jitter_x = max(1, int(round(1 + imperfections * 4)))

    pages: list[Image.Image] = []

    def new_page(title: str) -> tuple[Image.Image, ImageDraw.ImageDraw, int]:
        im = Image.new("RGB", (W, H), (250, 249, 246))
        d = ImageDraw.Draw(im)
        d.line([(margin_x - 20, 0), (margin_x - 20, H)], fill=(120, 120, 130), width=2)
        d.line([(0, margin_y), (W, margin_y)], fill=(120, 120, 130), width=2)
        d.text((margin_x + 20, margin_y + 20), title, fill=ink_rgb, font=title_font)
        return im, d, margin_y + 90

    def add_noise(im: Image.Image) -> Image.Image:
        if noise <= 0:
            return im
        arr = np.array(im, dtype=np.float32)
        specks = rng.normal(0, noise * 12.0, arr.shape[:2])[:, :, None]
        arr = np.clip(arr + specks, 0, 255).astype(np.uint8)
        return Image.fromarray(arr)

    for label, letters in [
        ("HANDWRITING ALPHABET GUIDE - CAPITAL (A - Z)", string.ascii_uppercase),
        ("HANDWRITING ALPHABET GUIDE - LOWERCASE (a - z)", string.ascii_lowercase),
    ]:
        im, d, y = new_page(label)
        for ch in letters:
            if y > H - 140:
                pages.append(add_noise(im))
                im, d, y = new_page(label)
            x = margin_x + 15
            d.text((x, y), f"{ch} :", fill=ink_rgb, font=base_font)
            x += 75
            for _ in range(variants):
                if x > W - margin_x - 30:
                    x = margin_x + 90
                    y += 42
                    if y > H - 100:
                        pages.append(add_noise(im))
                        im, d, y = new_page(label)
                dy = int(rng.integers(-jitter_y, jitter_y + 1))
                dx = int(rng.integers(-jitter_x, jitter_x + 1))
                d.text((x + dx, y + dy), ch, fill=ink_rgb, font=base_font)
                x += 38 + int(rng.integers(-jitter_x, jitter_x + 2))
            y += 52
        pages.append(add_noise(im))

    pages[0].save(out_pdf, save_all=True, append_images=pages[1:], resolution=150.0)


def main() -> None:
    parser = argparse.ArgumentParser(description="Scan handwriting sample & generate alphabet variants PDF.")
    parser.add_argument("--sample", required=True, help="Path to handwriting sample image.")
    parser.add_argument("--variants", type=int, default=44, help="Number of variants per letter.")
    parser.add_argument("--noise", type=float, default=0.3, help="Paper/scan noise level (0.0 - 1.0).")
    parser.add_argument("--imperfections", type=float, default=0.3, help="Handwriting jitter level (0.0 - 1.0).")
    parser.add_argument("--out", default="alphabet_guide.pdf", help="Output PDF path.")
    parser.add_argument("--font", default=None, help="Optional .ttf font path.")
    args = parser.parse_args()

    profile = analyze_sample(args.sample)
    render_alphabet_pdf(
        out_pdf=args.out,
        variants=args.variants,
        ink_rgb=profile["ink_rgb"],
        slant_deg=profile["slant_deg"],
        noise=args.noise,
        imperfections=args.imperfections,
        font_path=args.font,
    )
    print(f"Generated {args.out} ({args.variants} variants/letter, noise={args.noise}, imperfections={args.imperfections})")


if __name__ == "__main__":
    main()
