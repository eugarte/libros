#!/usr/bin/env python3
"""
Genera los documentos finales para Amazon KDP:
1. INTERIOR_KDP.pdf — manuscrito interior 8.5"x8.5" @ 300 DPI
2. COVER_KDP.pdf — portada para paperback KDP Print
3. COVER_KINDLE.jpg — portada para Kindle eBook (2560x1600)
"""

from PIL import Image, ImageDraw, ImageFont
import os

BASE_DIR = "/root/.openclaw/workspace/libros/la-ardillita-que-contaba-hasta-5"
PREVIEW_DIR = os.path.join(BASE_DIR, "kdp", "previews")
OUTPUT_DIR = os.path.join(BASE_DIR, "kdp")
IMG_DIR = os.path.join(BASE_DIR, "ilustraciones")

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# KDP Print specs — 8.5" x 8.5" book, 32 pages, cream paper 60#
# Spine: 32 pages × 0.0025" = 0.08"
# Bleed: 0.125" all around
PAGE_W_IN = 8.5
PAGE_H_IN = 8.5
BLEED_IN = 0.125
SPINE_IN = 0.08
DPI = 300

# Cover dimensions
COVER_W_IN = BLEED_IN + PAGE_W_IN + SPINE_IN + PAGE_W_IN + BLEED_IN  # ~17.33"
COVER_H_IN = BLEED_IN + PAGE_H_IN + BLEED_IN  # 8.75"
COVER_W_PX = int(COVER_W_IN * DPI)
COVER_H_PX = int(COVER_H_IN * DPI)

# Kindle cover recommended: 2560 x 1600 (max 2560x2560)
KINDLE_W = 2560
KINDLE_H = 1600


def build_interior_pdf():
    print("📄 Generando INTERIOR_KDP.pdf...")
    images = []
    for i in range(1, 33):
        path = os.path.join(PREVIEW_DIR, f"preview_{i:02d}.jpg")
        if not os.path.exists(path):
            print(f"   ⚠️  FALTA {path}")
            continue
        img = Image.open(path).convert("RGB")
        images.append(img)
        print(f"   ✅ Página {i} cargada")

    if not images:
        raise RuntimeError("No se encontraron previews")

    pdf_path = os.path.join(OUTPUT_DIR, "INTERIOR_KDP.pdf")
    # Pillow multipage PDF
    images[0].save(
        pdf_path,
        save_all=True,
        append_images=images[1:],
        resolution=DPI,
        title="La Ardillita que Contaba hasta 5",
        author="",
    )
    print(f"\n📄 INTERIOR_KDP.pdf guardado: {pdf_path}")
    size_mb = os.path.getsize(pdf_path) / (1024 * 1024)
    print(f"   Tamaño: {size_mb:.1f} MB | Páginas: {len(images)} | {PAGE_W_IN}\"x{PAGE_H_IN}\" @ {DPI} DPI")
    return pdf_path


def build_cover_pdf():
    print("\n🎨 Generando COVER_KDP.pdf...")
    
    cover = Image.new("RGB", (COVER_W_PX, COVER_H_PX), (245, 240, 230))
    draw = ImageDraw.Draw(cover)
    
    # Bleed lines for reference (subtle)
    bleed = int(BLEED_IN * DPI)
    spine_left = int((BLEED_IN + PAGE_W_IN) * DPI)
    spine_right = spine_left + int(SPINE_IN * DPI)
    
    # Back cover area
    back_x = bleed
    back_y = bleed
    back_w = int(PAGE_W_IN * DPI)
    back_h = int(PAGE_H_IN * DPI)
    
    # Front cover area
    front_x = spine_right
    front_y = bleed
    front_w = int(PAGE_W_IN * DPI)
    front_h = int(PAGE_H_IN * DPI)
    
    # Place front illustration (pagina 01 = portada)
    front_img_path = os.path.join(PREVIEW_DIR, "preview_01.jpg")
    if os.path.exists(front_img_path):
        front_img = Image.open(front_img_path).convert("RGB")
        front_img = front_img.resize((front_w, front_h), Image.LANCZOS)
        cover.paste(front_img, (front_x, front_y))
        print("   ✅ Portada (front) colocada")
    else:
        print("   ⚠️  No se encontró preview_01.jpg")
    
    # Place back illustration (pagina 32 = contraportada)
    back_img_path = os.path.join(PREVIEW_DIR, "preview_32.jpg")
    if os.path.exists(back_img_path):
        back_img = Image.open(back_img_path).convert("RGB")
        back_img = back_img.resize((back_w, back_h), Image.LANCZOS)
        cover.paste(back_img, (back_x, back_y))
        print("   ✅ Contraportada (back) colocada")
    else:
        print("   ⚠️  No se encontró preview_32.jpg")
    
    # Spine text
    try:
        spine_font = ImageFont.truetype(FONT_PATH, 28)
        spine_font_small = ImageFont.truetype(FONT_PATH, 20)
    except:
        spine_font = ImageFont.load_default()
        spine_font_small = ImageFont.load_default()
    
    spine_center_x = (spine_left + spine_right) // 2
    spine_center_y = COVER_H_PX // 2
    
    title_spine = "La Ardillita que Contaba hasta 5"
    # Rotate text 90 degrees for spine
    txt_img = Image.new("RGBA", (COVER_H_PX - bleed * 2, 100), (0, 0, 0, 0))
    tdraw = ImageDraw.Draw(txt_img)
    bbox = tdraw.textbbox((0, 0), title_spine, font=spine_font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tdraw.text(((txt_img.width - tw) // 2, (txt_img.height - th) // 2), title_spine, fill=(60, 30, 10), font=spine_font)
    
    rotated = txt_img.rotate(90, expand=True)
    # Center on spine
    rx = spine_center_x - rotated.width // 2
    ry = spine_center_y - rotated.height // 2
    cover.paste(rotated, (rx, ry), rotated)
    print("   ✅ Título en lomo colocado")
    
    # Trim lines (bleed guide — very subtle, KDP will trim here)
    # Not drawn to avoid print artifacts; just keeping logical bounds
    
    pdf_path = os.path.join(OUTPUT_DIR, "COVER_KDP.pdf")
    cover.save(pdf_path, "PDF", resolution=DPI, title="Cover - La Ardillita que Contaba hasta 5")
    print(f"\n🎨 COVER_KDP.pdf guardado: {pdf_path}")
    size_mb = os.path.getsize(pdf_path) / (1024 * 1024)
    print(f"   Tamaño: {size_mb:.1f} MB | {COVER_W_IN:.2f}\" x {COVER_H_IN}\" @ {DPI} DPI")
    print(f"   Spine: {SPINE_IN}\" ({int(SPINE_IN*DPI)} px) — 32 páginas, cream paper 60#")
    return pdf_path


def build_kindle_cover():
    print("\n📱 Generando COVER_KINDLE.jpg...")
    
    front_img_path = os.path.join(PREVIEW_DIR, "preview_01.jpg")
    if not os.path.exists(front_img_path):
        raise RuntimeError("No se encontró preview_01.jpg")
    
    front = Image.open(front_img_path).convert("RGB")
    
    # Resize to Kindle recommended: 2560 x 1600 (aspect ratio 1.6)
    # Our original is 1:1 (square), so we need to either:
    # a) Crop to 1.6:1 from center
    # b) Pad with background
    # Option b is safer for illustration integrity
    
    kindle = Image.new("RGB", (KINDLE_W, KINDLE_H), (245, 240, 230))
    
    # Scale image to fit height, then center crop or pad
    scale = KINDLE_H / front.height
    new_w = int(front.width * scale)
    new_h = KINDLE_H
    resized = front.resize((new_w, new_h), Image.LANCZOS)
    
    # If wider than target, center crop width
    if new_w > KINDLE_W:
        left = (new_w - KINDLE_W) // 2
        resized = resized.crop((left, 0, left + KINDLE_W, KINDLE_H))
        paste_x = 0
    else:
        paste_x = (KINDLE_W - new_w) // 2
    
    kindle.paste(resized, (paste_x, 0))
    
    # Add title overlay at bottom if there's space
    if new_w < KINDLE_W or paste_x > 0:
        try:
            title_font = ImageFont.truetype(FONT_PATH, 72)
            subtitle_font = ImageFont.truetype(FONT_PATH, 36)
        except:
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
        
        overlay = Image.new("RGBA", (KINDLE_W, KINDLE_H), (0, 0, 0, 0))
        odraw = ImageDraw.Draw(overlay)
        # Bottom banner
        banner_h = 280
        odraw.rectangle([0, KINDLE_H - banner_h, KINDLE_W, KINDLE_H], fill=(60, 30, 10, 180))
        
        y = KINDLE_H - banner_h + 40
        for line in ["La Ardillita", "que Contaba hasta 5"]:
            bbox = odraw.textbbox((0, 0), line, font=title_font)
            tw = bbox[2] - bbox[0]
            x = (KINDLE_W - tw) // 2
            odraw.text((x, y), line, fill=(255, 245, 220), font=title_font)
            y += 90
        
        subtitle = "Un libro sobre el enojo, la calma y la respiración"
        bbox = odraw.textbbox((0, 0), subtitle, font=subtitle_font)
        tw = bbox[2] - bbox[0]
        x = (KINDLE_W - tw) // 2
        odraw.text((x, y + 10), subtitle, fill=(255, 220, 180), font=subtitle_font)
        
        kindle = Image.alpha_composite(kindle.convert("RGBA"), overlay).convert("RGB")
    
    jpg_path = os.path.join(OUTPUT_DIR, "COVER_KINDLE.jpg")
    kindle.save(jpg_path, "JPEG", quality=95)
    print(f"\n📱 COVER_KINDLE.jpg guardado: {jpg_path}")
    size_mb = os.path.getsize(jpg_path) / (1024 * 1024)
    print(f"   Tamaño: {size_mb:.1f} MB | {KINDLE_W}x{KINDLE_H} px | Ratio 1.6:1 (recomendado Amazon)")
    return jpg_path


if __name__ == "__main__":
    print("=" * 55)
    print("  MAQUETACIÓN FINAL — Amazon KDP")
    print("  La Ardillita que Contaba hasta 5")
    print("=" * 55)
    print()
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    interior = build_interior_pdf()
    cover = build_cover_pdf()
    kindle = build_kindle_cover()
    
    print()
    print("=" * 55)
    print("  ✅ MAQUETACIÓN COMPLETA")
    print("=" * 55)
    print()
    print("📦 Archivos generados:")
    print(f"   1. {interior}")
    print(f"   2. {cover}")
    print(f"   3. {kindle}")
    print()
    print("🚀 Listo para subir a Amazon KDP:")
    print("   • Paperback: sube INTERIOR_KDP.pdf + COVER_KDP.pdf")
    print("   • Kindle eBook: convierte interior a ePub + COVER_KINDLE.jpg")
    print("   • Nota: spine de 0.08\" — verifica en KDP Cover Calculator")
    print()
