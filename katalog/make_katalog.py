from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))

W, H = A4
ACC = HexColor("#7A1F5C")
GREY = HexColor("#666666")
LIGHT = HexColor("#F4EEF2")
OUT = "/home/user/video-yaratish-so-rovi/katalog/katalog-2026-12-28.pdf"

c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle("Katalog (shablon) - 28.12.2026")

# Cover
c.setFillColor(ACC); c.rect(0, 0, W, H, fill=1, stroke=0)
c.setFillColor(white)
c.setFont("DVB", 34); c.drawCentredString(W/2, H*0.62, "KATALOG")
c.setFont("DV", 16); c.drawCentredString(W/2, H*0.62-30, "Dushanbadan boshlanadi: 28.12.2026")
c.setFont("DV", 11); c.drawCentredString(W/2, H*0.62-60, "(shablon: mahsulot ma'lumotlarini keyin to'ldirasiz)")
c.showPage()

# Product pages: 2 columns x 3 rows = 6 cards per page
products = [f"Mahsulot {i}" for i in range(1, 13)]
cols, rows = 2, 3
mx, my = 40, 60
gap = 18
cw = (W - 2*mx - gap) / cols
ch = (H - 2*my - 60 - gap*(rows-1)) / rows

def header(page):
    c.setFillColor(ACC); c.setFont("DVB", 14)
    c.drawString(mx, H-40, "Katalog - 28.12.2026 dan")
    c.setFillColor(GREY); c.setFont("DV", 9)
    c.drawRightString(W-mx, H-40, f"Sahifa {page}")
    c.setStrokeColor(ACC); c.line(mx, H-48, W-mx, H-48)

def footer():
    c.setFillColor(GREY); c.setFont("DV", 8)
    c.drawCentredString(W/2, 25, "Narxlar va mahsulot tavsiflari shablon uchun ko'rsatilgan. Haqiqiy ma'lumotni kiriting.")

page = 2
for start in range(0, len(products), cols*rows):
    header(page)
    for idx, name in enumerate(products[start:start+cols*rows]):
        r, col = divmod(idx, cols)
        x = mx + col*(cw+gap)
        y = H - 60 - (r+1)*ch - r*gap
        c.setFillColor(LIGHT); c.setStrokeColor(ACC)
        c.roundRect(x, y, cw, ch, 8, fill=1, stroke=1)
        # image placeholder
        c.setStrokeColor(GREY); c.setDash(3, 3)
        c.rect(x+12, y+ch-140, cw-24, 118, fill=0, stroke=1)
        c.setDash()
        c.setFillColor(GREY); c.setFont("DV", 9)
        c.drawCentredString(x+cw/2, y+ch-85, "[ mahsulot rasmi ]")
        # text
        c.setFillColor(HexColor("#222222")); c.setFont("DVB", 11)
        c.drawString(x+12, y+ch-158, f"{name}: nomi")
        c.setFont("DV", 9); c.setFillColor(GREY)
        c.drawString(x+12, y+ch-174, "Qisqa tavsif: shu yerga yozing")
        c.drawString(x+12, y+ch-188, "Hajmi / vazni: -")
        c.setFillColor(ACC); c.setFont("DVB", 12)
        c.drawString(x+12, y+ch-208, "Narxi: 000 000 so'm")
    footer()
    c.showPage()
    page += 1

c.save()
print(OUT)
