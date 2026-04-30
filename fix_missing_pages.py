#!/usr/bin/env python3
"""Genera las páginas 31 y 32 faltantes para La Ardillita que Contaba hasta 5"""

from PIL import Image, ImageDraw, ImageFont
import os

BASE_DIR = "/root/.openclaw/workspace/libros/la-ardillita-que-contaba-hasta-5"
IMG_DIR = os.path.join(BASE_DIR, "ilustraciones")
PREVIEW_DIR = os.path.join(BASE_DIR, "kdp", "previews")

PIXEL_W = 2550
PIXEL_H = 2550
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SIZE = 52
LINE_SPACING = 70

title_text = "La Ardillita\nque Contaba hasta 5"
subtitle_text = "Un libro sobre el enojo, la calma\ny la respiración"
copyright_text = "© 2026 — Todos los derechos reservados"


def render_page(img_path, text, page_num, is_title=False, is_copyright=False):
    img = Image.open(img_path).convert("RGBA")
    img = img.resize((PIXEL_W, PIXEL_H), Image.LANCZOS)
    draw = ImageDraw.Draw(img)
    
    if is_title:
        try:
            title_font = ImageFont.truetype(FONT_PATH, 90)
            subtitle_font = ImageFont.truetype(FONT_PATH, 42)
        except:
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
        
        box_h = 500
        overlay = Image.new("RGBA", (PIXEL_W, PIXEL_H), (0, 0, 0, 0))
        box_draw = ImageDraw.Draw(overlay)
        box_draw.rectangle([0, PIXEL_H - box_h, PIXEL_W, PIXEL_H], fill=(60, 30, 10, 180))
        img = Image.alpha_composite(img, overlay)
        draw = ImageDraw.Draw(img)
        
        y = PIXEL_H - box_h + 60
        for line in title_text.split("\n"):
            bbox = draw.textbbox((0, 0), line, font=title_font)
            tw = bbox[2] - bbox[0]
            x = (PIXEL_W - tw) // 2
            draw.text((x, y), line, fill=(255, 245, 220), font=title_font)
            y += 110
        
        for line in subtitle_text.split("\n"):
            bbox = draw.textbbox((0, 0), line, font=subtitle_font)
            tw = bbox[2] - bbox[0]
            x = (PIXEL_W - tw) // 2
            draw.text((x, y + 20), line, fill=(255, 220, 180), font=subtitle_font)
            y += 60
            
    elif is_copyright:
        try:
            cp_font = ImageFont.truetype(FONT_PATH, 36)
        except:
            cp_font = ImageFont.load_default()
        
        overlay = Image.new("RGBA", (PIXEL_W, PIXEL_H), (0, 0, 0, 0))
        box_draw = ImageDraw.Draw(overlay)
        box_draw.rounded_rectangle([200, PIXEL_H - 350, PIXEL_W - 200, PIXEL_H - 80], radius=20, fill=(245, 240, 230, 200))
        img = Image.alpha_composite(img, overlay)
        draw = ImageDraw.Draw(img)
        
        y = PIXEL_H - 320
        for line in copyright_text.split("\n"):
            bbox = draw.textbbox((0, 0), line, font=cp_font)
            tw = bbox[2] - bbox[0]
            x = (PIXEL_W - tw) // 2
            draw.text((x, y), line, fill=(80, 50, 30), font=cp_font)
            y += 50
            
    elif text:
        try:
            font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
        except:
            font = ImageFont.load_default()
        
        lines = text.split("\n")
        max_w = 0
        total_h = 0
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            w = bbox[2] - bbox[0]
            h = bbox[3] - bbox[1]
            max_w = max(max_w, w)
            total_h += h + 15
        
        pad_x = 80
        pad_y = 40
        box_w = min(max_w + pad_x * 2, PIXEL_W - 200)
        box_h = total_h + pad_y * 2
        
        if len(lines) > 3:
            box_y = (PIXEL_H - box_h) // 2
        else:
            box_y = PIXEL_H - box_h - 120
        
        box_x = (PIXEL_W - box_w) // 2
        
        overlay = Image.new("RGBA", (PIXEL_W, PIXEL_H), (0, 0, 0, 0))
        box_draw = ImageDraw.Draw(overlay)
        box_draw.rounded_rectangle(
            [box_x, box_y, box_x + box_w, box_y + box_h],
            radius=30,
            fill=(255, 250, 240, 200)
        )
        img = Image.alpha_composite(img, overlay)
        draw = ImageDraw.Draw(img)
        
        y = box_y + pad_y
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            w = bbox[2] - bbox[0]
            x = (PIXEL_W - w) // 2
            draw.text((x+2, y+2), line, fill=(80, 50, 20), font=font)
            draw.text((x, y), line, fill=(60, 30, 10), font=font)
            y += LINE_SPACING
    
    return img.convert("RGB")


texts = {
    31: "Alma te manda un abrazo de ardilla.\nY un recuerdo para siempre:",
    32: "",
}

for i in [31, 32]:
    img_path = os.path.join(IMG_DIR, f"pagina_{i:02d}.png")
    if not os.path.exists(img_path):
        print(f"⚠️  No existe {img_path}")
        continue
    
    text = texts.get(i, "")
    is_title = (i == 1)
    is_copyright = (i == 32)
    
    page_img = render_page(img_path, text, i, is_title, is_copyright)
    preview_path = os.path.join(PREVIEW_DIR, f"preview_{i:02d}.jpg")
    page_img.save(preview_path, "JPEG", quality=85)
    print(f"✅ Página {i} generada: {preview_path}")

print("\n✅ Páginas 31 y 32 completadas.")
