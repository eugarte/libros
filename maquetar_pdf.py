#!/usr/bin/env python3
"""
Maquetador PDF para "La Ardillita que Contaba hasta 5"
Usa ReportLab para generar PDF interior 8.5"x8.5" @ 300 DPI listo para Amazon KDP
"""

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import inch
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import os

BASE_DIR = "/root/.openclaw/workspace/libros/la-ardillita-que-contaba-hasta-5"
IMG_DIR = os.path.join(BASE_DIR, "ilustraciones")
OUTPUT_DIR = os.path.join(BASE_DIR, "kdp")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Page size: 8.5" x 8.5"
PAGE_W = 8.5 * inch
PAGE_H = 8.5 * inch

# Pixel size for image processing
PIXEL_W = 2550
PIXEL_H = 2550

# Font
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SIZE = 52
LINE_SPACING = 70

texts = {
    1: "",  # Portada interior - solo título visual
    2: "En el bosque de las Mil Hojas,\ndonde el viento susurra y el sol se esconde,\nvive una ardillita que saltaba y jugaba...",
    3: "...pero cuando algo no iba bien,\nsentía fuego en su barriga y tormenta en su frente.",
    4: "— ¡No es justo! — gritaba Alma,\ny su voz sonaba como trueno en la arboleda.",
    5: "Su cola se encendía. Su pecho se apretaba.\nLas lágrimas quemaban, y el mundo se oscurecía.",
    6: "Pero un día, cuando el fuego era más grande,\nllegó la Abuela Nuez con su andar pausado.",
    7: "— Alma, pequeña, ven aquí — dijo suave.\n— Te enseñaré el secreto del viento quieto.",
    8: "— Cuando sientas que el fuego sube,\ncierra los ojos y cuenta conmigo...",
    9: "— Uno... susurra el viento.\n— Dos... se calma el pecho.\n— Tres... las lágrimas se detienen.",
    10: "— Cuatro... la cola se baja.\n— Cinco... abro los ojos, y el mundo vuelve a ser amigo.",
    11: "Alma abrió los ojos. El bosque olía a miel.\nSu corazón latía lento, como un tambor lejano.",
    12: "Alma quería ser fuerte como la abuela.\nPero al otro día, cuando el hoyo se hundió...",
    13: "...olvidó el secreto. El fuego volvió.\n— ¡CINCO! — gritó, pero contó enojada,\ny el enojo creció.",
    14: "Se tiró al suelo. Golpeó las hojas.\n— No sirve — lloró —. Soy una ardilla rota.",
    15: "Pero desde el árbol, la abuela la miraba.\n— Alma, pequeña, el viento no nace en un solo día.",
    16: "— Intenta otra vez — dijo la abuela bajando.\n— No necesitas ser perfecta. Solo necesitas empezar.",
    17: "Alma respiró. Uno... más lento esta vez.\nDos... sintió cómo el aire entraba frío y salía tibio.",
    18: "Al día siguiente, el hermanito tomó su bellota favorita.\nEl fuego despertó. Pero Alma cerró los ojos...",
    19: "— Uno... dos... tres... cuatro... cinco...\nY cuando abrió los ojos, dijo:\n— ¿Quieres partirla? —",
    20: "El hermanito asintió con ojos grandes.\nY comieron juntos, bajo el sol de la mañana.",
    21: "— Estoy orgullosa — dijo la abuela desde lejos.\n— El viento quieto vive dentro de ti ahora.",
    22: "Desde ese día, Alma sigue enfadándose.\n¡Es normal! Las ardillas tienen sentimientos grandes.",
    23: "Pero ahora, cuando el fuego sube, recuerda:\n— Uno, dos, tres, cuatro, cinco...",
    24: "Y cuando otros animalitos del bosque estallaban,\nAlma se acercaba y decía:\n— Ven, te enseñaré el viento.",
    25: "— Uno... susurraban juntos.\n— Dos... se calmaban.\n— Hasta cinco, y el bosque entero respiraba.",
    26: "Porque el enojo no es enemigo.\nEs solo una tormenta que pasa...",
    27: "...cuando sabes contar hasta cinco,\ny dejar que el viento te abrace otra vez.",
    28: "¿Y tú, pequeño lector?\n¿Sientes fuego a veces en tu barriga?",
    29: "Prueba conmigo, ahora:\n— UNO... DOS... TRES... CUATRO... CINCO...\n¿Sientes cómo el viento entra y la tormenta se va?",
    30: "Alma te manda un abrazo de ardilla.\nY un recuerdo para siempre:",
    31: "— Cuando el mundo se vuelva fuego,\ntú tienes el viento dentro.\nSolo cuenta... hasta cinco.",
    32: "",  # Contraportada
}

title_text = "La Ardillita\nque Contaba hasta 5"
subtitle_text = "Un libro sobre el enojo, la calma\ny la respiración"
copyright_text = "© 2026 — Todos los derechos reservados"


def render_page_image(img_path, text, page_num, is_title=False, is_copyright=False):
    """Render a page as RGB image with text overlay."""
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


def build_pdf():
    pdf_path = os.path.join(OUTPUT_DIR, "INTERIOR_KDP.pdf")
    c = canvas.Canvas(pdf_path, pagesize=(PAGE_W, PAGE_H))
    
    preview_dir = os.path.join(OUTPUT_DIR, "previews")
    os.makedirs(preview_dir, exist_ok=True)
    
    for i in range(1, 33):
        img_path = os.path.join(IMG_DIR, f"pagina_{i:02d}.png")
        
        if not os.path.exists(img_path):
            print(f"⚠️  Página {i}: imagen no encontrada, usando página en blanco")
            c.setFillColorRGB(0.96, 0.94, 0.90)
            c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
            c.showPage()
            continue
        
        text = texts.get(i, "")
        is_title = (i == 1)
        is_copyright = (i == 32)
        
        page_img = render_page_image(img_path, text, i, is_title, is_copyright)
        
        # Save temp PNG for ReportLab
        temp_path = f"/tmp/page_{i:02d}.png"
        page_img.save(temp_path, "PNG")
        
        # Draw to PDF
        img_reader = ImageReader(temp_path)
        c.drawImage(img_reader, 0, 0, width=PAGE_W, height=PAGE_H)
        c.showPage()
        
        # Save preview
        preview_path = os.path.join(preview_dir, f"preview_{i:02d}.jpg")
        page_img.save(preview_path, "JPEG", quality=85)
        
        print(f"✅ Página {i} maquetada")
    
    c.save()
    
    print(f"\n📄 PDF INTERIOR guardado: {pdf_path}")
    print(f"   Páginas: 32")
    print(f"   Tamaño: 8.5\" x 8.5\" (2550x2550 px @ 300 DPI)")
    print(f"   Previews JPG: {preview_dir}")
    
    # Cleanup temp
    for i in range(1, 33):
        tp = f"/tmp/page_{i:02d}.png"
        if os.path.exists(tp):
            os.remove(tp)
    
    return pdf_path


if __name__ == "__main__":
    print("=" * 50)
    print("MAQUETANDO PDF PARA AMAZON KDP")
    print("La Ardillita que Contaba hasta 5")
    print("=" * 50)
    print()
    build_pdf()
    print()
    print("=" * 50)
    print("✅ MAQUETACIÓN COMPLETA")
    print("=" * 50)
